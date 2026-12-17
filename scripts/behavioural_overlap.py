#!/usr/bin/env python3
"""At matched score, do the two algorithms find the same molecules?

Written by Claude (Anthropic) at my request. See AI_USE.md.

The headline metric says how high a run scored. It does not say what the run
found. Two algorithms can reach the same Top-10 AUC by converging on the same
chemistry or on different chemistry, and the published results already hint at
the second: ACEGEN's Table 2 reports REINFORCE as more diverse than A2C over
the 23 MolOpt tasks while scoring 0.60 lower in total.

This script answers the question for our runs, at the matched-score condition.
For every logged run it reads the molecules that run generated, keeps the valid
and unique ones within the budget, as the metric does, and takes the highest
scoring N. It then measures, for every pair of runs:

    Jaccard(A, B) = |A and B| / |A or B|

over those molecule sets, and over their Bemis-Murcko scaffolds, which ignores
side-chain decoration and asks whether the two runs found the same chemical
series rather than the same exact molecules.

The comparison that matters is not one number but three: how much two seeds of
the SAME algorithm agree, for each algorithm, against how much a seed of one
agrees with a seed of the other. Seed-to-seed agreement is the reference. If
between-arm agreement is no lower than within-arm agreement, the two algorithms
are exploring the same space and the score is the whole story. If it is clearly
lower, they are not, and two runs with the same score are not the same result.

    $ACEGEN_DIR/.venv/bin/python scripts/behavioural_overlap.py
    $ACEGEN_DIR/.venv/bin/python scripts/behavioural_overlap.py --condition tuned

It reads results/raw/ and results/run_index.csv, writes
results/behavioural_overlap.csv, and runs no experiment. It changes nothing
under results/raw/.
"""

import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "results" / "run_index.csv"
RAW = ROOT / "results" / "raw"
OUT = ROOT / "results" / "behavioural_overlap.csv"
TOP_N = 100


def need(module):
    try:
        return __import__(module)
    except ModuleNotFoundError:
        sys.exit(f"{module} is not installed in this environment.")


def logged_runs(condition, task):
    """Completed runs of one condition, from the index, by algorithm."""
    if not INDEX.exists():
        sys.exit(f"no run index at {INDEX}")
    runs = []
    with INDEX.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] != "complete":
                continue
            if row["condition"] != condition:
                continue
            if task.lower() not in row["task"].lower():
                continue
            runs.append(row)
    runs.sort(key=lambda r: (r["algorithm"], int(r["seed"])))
    return runs


def scored_molecules(run_id, budget):
    """The valid, unique molecules of one run within its budget, with scores.

    Returns (smiles, scores) as two lists in generation order. Raises with a
    readable message rather than a traceback when the file is not as expected,
    because the layout comes from MolScore and not from this repository.
    """
    pd = need("pandas")
    run_dir = RAW / run_id
    matches = sorted(run_dir.glob("acegen_*/scores.csv"))
    if not matches:
        raise FileNotFoundError(f"{run_id}: no acegen_*/scores.csv under {run_dir}")
    frame = pd.read_csv(matches[0], index_col=0)

    configs = sorted(matches[0].parent.glob("*_config.json"))
    if not configs:
        raise FileNotFoundError(f"{run_id}: no *_config.json beside scores.csv")
    endpoint = json.loads(configs[0].read_text())["scoring"]["method"]
    if endpoint not in frame.columns:
        raise ValueError(
            f"{run_id}: scores.csv has no column '{endpoint}'. "
            f"Columns present: {', '.join(map(str, frame.columns))}"
        )

    smiles_column = next(
        (c for c in frame.columns if str(c).strip().lower() == "smiles"),
        next((c for c in frame.columns if frame[c].dtype == object), None),
    )
    if smiles_column is None:
        raise ValueError(f"{run_id}: scores.csv has no column of molecules")

    frame = frame.head(budget)
    for flag in ("valid", "unique"):
        if flag in frame.columns:
            column = frame[flag]
            if column.dtype == object:
                column = column.astype(str).str.strip().str.lower().isin(
                    {"true", "1", "yes"}
                )
            frame = frame[column.astype(bool)]
    return frame[smiles_column].astype(str).tolist(), frame[endpoint].tolist()


def top_sets(smiles, scores, top_n):
    """The top_n highest scoring molecules, and their Murcko scaffolds."""
    need("rdkit")
    from rdkit import Chem, RDLogger
    from rdkit.Chem.Scaffolds import MurckoScaffold

    RDLogger.DisableLog("rdApp.*")
    ranked = [s for _, s in sorted(zip(scores, smiles), key=lambda p: -p[0])][:top_n]
    molecules, scaffolds = set(), set()
    for smile in ranked:
        molecule = Chem.MolFromSmiles(smile)
        if molecule is None:
            continue
        molecules.add(Chem.MolToSmiles(molecule))
        scaffolds.add(MurckoScaffold.MurckoScaffoldSmiles(mol=molecule))
    return molecules, scaffolds


def jaccard(a, b):
    union = a | b
    return len(a & b) / len(union) if union else float("nan")


def summarise(label, values):
    if not values:
        return f"  {label:<34}  no pairs"
    mean = sum(values) / len(values)
    if len(values) > 1:
        spread = (sum((v - mean) ** 2 for v in values) / (len(values) - 1)) ** 0.5
        return f"  {label:<34}{mean:>8.3f}  sd {spread:.3f}  n = {len(values)} pairs"
    return f"  {label:<34}{mean:>8.3f}  n = 1 pair"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--condition", default="default")
    parser.add_argument("--task", default="albuterol")
    parser.add_argument("--top-n", type=int, default=TOP_N)
    args = parser.parse_args()

    runs = logged_runs(args.condition, args.task)
    if len(runs) < 2:
        sys.exit(f"fewer than two completed {args.condition} runs in the index")

    print(f"Condition {args.condition}, task matching '{args.task}', "
          f"top {args.top_n} molecules per run.\n")

    sets = {}
    for row in runs:
        try:
            smiles, scores = scored_molecules(row["run_id"], int(row["budget"]))
        except (OSError, ValueError, KeyError) as problem:
            print(f"  skipped {row['run_id']}: {problem}")
            continue
        molecules, scaffolds = top_sets(smiles, scores, args.top_n)
        sets[row["run_id"]] = (row["algorithm"], molecules, scaffolds)
        print(f"  {row['run_id']:<46}{len(smiles):>7} valid unique, "
              f"{len(molecules):>4} top molecules, {len(scaffolds):>4} scaffolds")
    if len(sets) < 2:
        sys.exit("\nfewer than two runs could be read; nothing to compare")

    groups = {}
    rows = []
    for left, right in itertools.combinations(sorted(sets), 2):
        arm_a, mol_a, scaf_a = sets[left]
        arm_b, mol_b, scaf_b = sets[right]
        kind = (f"within {arm_a}" if arm_a == arm_b
                else "between " + " and ".join(sorted({arm_a, arm_b})))
        molecule_overlap = jaccard(mol_a, mol_b)
        scaffold_overlap = jaccard(scaf_a, scaf_b)
        groups.setdefault(("molecules", kind), []).append(molecule_overlap)
        groups.setdefault(("scaffolds", kind), []).append(scaffold_overlap)
        rows.append({
            "run_a": left, "run_b": right, "comparison": kind,
            "shared_molecules": len(mol_a & mol_b),
            "molecule_jaccard": f"{molecule_overlap:.6f}",
            "shared_scaffolds": len(scaf_a & scaf_b),
            "scaffold_jaccard": f"{scaffold_overlap:.6f}",
        })

    for level in ("molecules", "scaffolds"):
        print(f"\nJaccard overlap of the top {args.top_n}, by {level}:")
        for kind in sorted({k for lvl, k in groups if lvl == level}):
            print(summarise(kind, groups[(level, kind)]))

    print("\nRead the between-arm line against the two within-arm lines. Lower "
          "between\nthan within means the arms found different chemistry at the "
          "same score.\nThis is an observation about these runs. It is not a "
          "significance test.")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nEvery pair written to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
