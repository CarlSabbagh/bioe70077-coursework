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

It reports the five metrics section 9 of docs/experimental_design.md declares:
top-10 overlap, top-100 overlap, the number of distinct Bemis-Murcko scaffolds
among the top 100, internal diversity as the mean pairwise Tanimoto distance on
ECFP4 within the top 100, and the unique-generation rate by quarter of the
budget. Overlaps are summarised over run pairs and the rest over runs, each
with a standard deviation.

It reads results/raw/ and results/run_index.csv, writes
results/behavioural_overlap[_<condition>][_<task>].csv and the matching
behavioural_per_run file, and runs no
experiment. It changes nothing under results/raw/.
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

    def boolean(column):
        if column.dtype == object:
            return column.astype(str).str.strip().str.lower().isin({"true", "1", "yes"})
        return column.astype(bool)

    # The unique-generation rate is measured over the whole generated sequence, before
    # the valid and unique filters are applied, because the falling rate is the quantity
    # of interest and filtering would remove exactly what it measures.
    quarters = []
    if "unique" in frame.columns:
        flags = boolean(frame["unique"]).tolist()
        size = max(1, len(flags) // 4)
        for q in range(4):
            chunk = flags[q * size:(q + 1) * size] if q < 3 else flags[3 * size:]
            quarters.append(sum(chunk) / len(chunk) if chunk else float("nan"))

    for flag in ("valid", "unique"):
        if flag in frame.columns:
            frame = frame[boolean(frame[flag])]
    return (frame[smiles_column].astype(str).tolist(),
            frame[endpoint].tolist(),
            quarters)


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


def internal_diversity(molecules):
    """Mean pairwise Tanimoto distance on ECFP4 within one run's top molecules.

    Distance is 1 minus the Tanimoto similarity, so a higher value means a more
    chemically varied set. Computed on the same molecules the overlap uses.
    """
    need("rdkit")
    from rdkit import Chem, DataStructs

    try:
        from rdkit.Chem import rdFingerprintGenerator
        generator = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
        fingerprint = generator.GetFingerprint
    except (ImportError, AttributeError):  # older RDKit
        from rdkit.Chem import AllChem
        def fingerprint(mol):
            return AllChem.GetMorganFingerprintAsBitVect(mol, 2, nBits=2048)

    prints = []
    for smile in sorted(molecules):
        mol = Chem.MolFromSmiles(smile)
        if mol is not None:
            prints.append(fingerprint(mol))
    if len(prints) < 2:
        return float("nan")
    total, pairs = 0.0, 0
    for i in range(len(prints) - 1):
        similarities = DataStructs.BulkTanimotoSimilarity(prints[i], prints[i + 1:])
        total += sum(1.0 - value for value in similarities)
        pairs += len(similarities)
    return total / pairs


def jaccard(a, b):
    union = a | b
    return len(a & b) / len(union) if union else float("nan")


def summarise(label, values, unit="pairs"):
    values = [v for v in values if v == v]  # drop NaN
    if not values:
        return f"  {label:<34}  no {unit}"
    mean = sum(values) / len(values)
    if len(values) > 1:
        spread = (sum((v - mean) ** 2 for v in values) / (len(values) - 1)) ** 0.5
        return (f"  {label:<34}{mean:>8.3f}  sd {spread:.3f}  "
                f"n = {len(values)} {unit}")
    return f"  {label:<34}{mean:>8.3f}  n = 1 {unit[:-1]}"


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

    sets, top10, per_run = {}, {}, []
    for row in runs:
        try:
            smiles, scores, quarters = scored_molecules(
                row["run_id"], int(row["budget"]))
        except (OSError, ValueError, KeyError) as problem:
            print(f"  skipped {row['run_id']}: {problem}")
            continue
        molecules, scaffolds = top_sets(smiles, scores, args.top_n)
        ten, _ = top_sets(smiles, scores, 10)
        diversity = internal_diversity(molecules)
        sets[row["run_id"]] = (row["algorithm"], molecules, scaffolds)
        top10[row["run_id"]] = (row["algorithm"], ten)
        per_run.append({
            "run_id": row["run_id"], "algorithm": row["algorithm"],
            "seed": row["seed"], "valid_unique": len(smiles),
            "top_molecules": len(molecules), "scaffolds": len(scaffolds),
            "internal_diversity": f"{diversity:.6f}",
            **{f"unique_rate_q{i + 1}": f"{q:.6f}"
               for i, q in enumerate(quarters)},
        })
        print(f"  {row['run_id']:<46}{len(smiles):>7} valid unique, "
              f"{len(molecules):>4} top molecules, {len(scaffolds):>4} scaffolds, "
              f"diversity {diversity:.3f}")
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
        ten_overlap = jaccard(top10[left][1], top10[right][1])
        groups.setdefault(("molecules", kind), []).append(molecule_overlap)
        groups.setdefault(("scaffolds", kind), []).append(scaffold_overlap)
        groups.setdefault(("top 10 molecules", kind), []).append(ten_overlap)
        rows.append({
            "run_a": left, "run_b": right, "comparison": kind,
            "shared_top10": len(top10[left][1] & top10[right][1]),
            "top10_jaccard": f"{ten_overlap:.6f}",
            "shared_molecules": len(mol_a & mol_b),
            "molecule_jaccard": f"{molecule_overlap:.6f}",
            "shared_scaffolds": len(scaf_a & scaf_b),
            "scaffold_jaccard": f"{scaffold_overlap:.6f}",
        })

    for level in ("top 10 molecules", "molecules", "scaffolds"):
        size = 10 if level == "top 10 molecules" else args.top_n
        name = "molecules" if level == "top 10 molecules" else level
        print(f"\nJaccard overlap of the top {size}, by {name}:")
        for kind in sorted({k for lvl, k in groups if lvl == level}):
            print(summarise(kind, groups[(level, kind)]))

    print(f"\nPer run, over the top {args.top_n}, by algorithm:")
    for arm in sorted({r["algorithm"] for r in per_run}):
        mine = [r for r in per_run if r["algorithm"] == arm]
        print(summarise(f"{arm}: distinct scaffolds",
                        [float(r["scaffolds"]) for r in mine], "runs"))
        print(summarise(f"{arm}: internal diversity",
                        [float(r["internal_diversity"]) for r in mine], "runs"))

    print("\nUnique-generation rate by quarter of the budget, "
          "over the whole sequence:")
    for arm in sorted({r["algorithm"] for r in per_run}):
        mine = [r for r in per_run if r["algorithm"] == arm]
        for q in range(1, 5):
            key = f"unique_rate_q{q}"
            if key in mine[0]:
                print(summarise(f"{arm}: quarter {q}",
                                [float(r[key]) for r in mine], "runs"))

    print("\nRead the between-arm line against the two within-arm lines. Lower "
          "between\nthan within means the arms found different chemistry at the "
          "same score.\nThis is an observation about these runs. It is not a "
          "significance test.")

    # One file per condition AND per task, so that a second run of this script never
    # overwrites the first. On 17 December the condition was added to the name after a
    # tuned run silently overwrote the default files; the task was not, so on 21 December
    # a JNK3 run would have overwritten the Albuterol files in exactly the same way. The
    # Albuterol files keep their original names, so nothing already committed churns.
    def named(stem):
        parts = [stem]
        if args.condition != "default":
            parts.append(args.condition)
        if args.task.lower() != "albuterol":
            parts.append(args.task.lower())
        return OUT.with_name("_".join(parts) + ".csv")

    out = named("behavioural_overlap")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    per_run_out = named("behavioural_per_run")
    with per_run_out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(per_run[0]))
        writer.writeheader()
        writer.writerows(per_run)
    print(f"\nEvery pair written to {out.relative_to(ROOT)}")
    print(f"Every run written to {per_run_out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
