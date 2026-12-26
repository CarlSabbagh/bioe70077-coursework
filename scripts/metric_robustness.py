#!/usr/bin/env python3
"""Does the headline difference survive a budget-insensitive summary?

Written by Claude (Anthropic) at my request. See AI_USE.md.

WHY THIS EXISTS. Limitations item 5 declares that Top-10 AUC at a fixed budget
rewards reaching a high score fast, not only reaching it. That declared property is
load-bearing: the behavioural layer's account of the tuned REINFORCE lead is that
hill-climbing replay at a large step size converges early and then stops exploring,
which is exactly the behaviour a budget-integrated metric rewards. The paper states
that and does not test it. Criterion 4's top band asks for analysis that TESTS
alternative explanations rather than considering them. This tests it.

THE TEST. Recompute a second summary that is insensitive to when a run got there,
and ask whether the difference between the arms survives:

    Top-10 AUC         the area under the curve of the top-10 mean, divided by
                       the budget. Rewards reaching a high score EARLY.
    final top-10 mean  the mean score of the ten best molecules the run produced
                       within the same budget. Rewards only the END STATE.

A run that climbs fast and stops scores well on the first and no better than its
final position on the second. If the tuned lead is partly an artefact of the metric,
it shrinks here. If it holds, the behavioural account is stronger, not weaker.

WHAT THIS IS NOT. The final top-10 mean is NOT the published metric and NEVER
replaces it. ACEGEN's Table 1 reports Top-10 AUC and every headline number in this
paper stays that. This is a declared robustness check on one objective of the
reporting convention, reported as such.

HOW THE SECOND SUMMARY IS DEFINED, so the definition is in one place and checkable:
the first `budget` rows of the run's own scores.csv, filtered to rows where the
`valid` and `unique` columns are true, the ten largest values of the endpoint column
named by the run's own MolScore config, averaged. Same file, same budget, same
filtering convention as the molecules the published metric is computed over.

    python scripts/metric_robustness.py --task albuterol
    python scripts/metric_robustness.py --task jnk3

Writes results/metric_robustness_<task>.csv, one row per run. Reads only
results/raw/, so no run is executed and no logged value is changed.
"""

import argparse
import csv
import glob
import json
import sys
from pathlib import Path

try:
    import numpy as np
    import pandas as pd
except ModuleNotFoundError as missing:
    sys.exit(f"{missing.name} is not installed. python -m pip install {missing.name}")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_figures as mf  # noqa: E402  one loader, one set of task names

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "results" / "raw"
RESAMPLES = mf.RESAMPLES
BOOTSTRAP_SEED = mf.BOOTSTRAP_SEED
TOP_N = 10

# The headline comparison only. The ablations have one arm each, so a between-arm
# difference cannot be formed for them.
CONDITIONS = [("default", "Shipped settings"), ("tuned", "Matched tuning")]


def final_top_mean(run_id, budget):
    """Mean of the TOP_N best valid unique scores within the first `budget` rows."""
    run_dir = RAW / run_id
    matches = glob.glob(str(run_dir / "acegen_*" / "scores.csv"))
    if len(matches) != 1:
        sys.exit(f"{run_id}: expected one acegen_*/scores.csv, found {len(matches)}")
    scores = pd.read_csv(matches[0], index_col=0)
    config = glob.glob(str(Path(matches[0]).parent / "*_config.json"))
    if len(config) != 1:
        sys.exit(f"{run_id}: expected one *_config.json beside scores.csv")
    endpoint = json.load(open(config[0]))["scoring"]["method"]
    if endpoint not in scores.columns:
        sys.exit(f"{run_id}: scores.csv has no column {endpoint!r}")
    window = scores.head(budget)
    # The valid and unique columns are booleans, not the strings "true"/"false".
    # Comparing them against a string silently selects nothing, which cost an hour
    # on 2026-12-25 and is why this assertion is here rather than a comment.
    for column in ("valid", "unique"):
        if window[column].dtype != bool:
            sys.exit(f"{run_id}: column {column!r} is {window[column].dtype}, not bool")
    kept = window[window["valid"] & window["unique"]]
    if len(kept) < TOP_N:
        sys.exit(f"{run_id}: only {len(kept)} valid unique molecules, need {TOP_N}")
    return float(kept[endpoint].nlargest(TOP_N).mean()), len(kept), len(window)


def boot_mean(values, rng):
    values = np.asarray(values, dtype=float)
    draws = rng.integers(0, len(values), size=(RESAMPLES, len(values)))
    means = values[draws].mean(axis=1)
    return float(np.mean(values)), np.percentile(means, 2.5), np.percentile(means, 97.5)


def boot_difference(a, b, rng):
    """a minus b, resampling each arm's seeds independently."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    da = rng.integers(0, len(a), size=(RESAMPLES, len(a)))
    db = rng.integers(0, len(b), size=(RESAMPLES, len(b)))
    sampled = a[da].mean(axis=1) - b[db].mean(axis=1)
    return (float(a.mean() - b.mean()),
            np.percentile(sampled, 2.5), np.percentile(sampled, 97.5))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="albuterol", choices=list(mf.TASK_LABEL))
    args = parser.parse_args()
    mf.TASK = args.task
    mf.PUBLISHED = mf.PUBLISHED_BY_TASK[args.task]

    wanted = {c for c, _ in CONDITIONS}
    runs = [r for r in mf.load() if r["condition"] in wanted]
    if not runs:
        sys.exit(f"no completed {args.task} runs in the headline conditions")

    rows, cells = [], {}
    print(f"{mf.TASK_LABEL[args.task]}, {len(runs)} runs, top {TOP_N} of the valid "
          f"unique molecules within each run's own budget.\n")
    print(f"  {'run_id':<40}{'logged AUC':>11}{'final top-10':>14}{'kept':>8}")
    for run in sorted(runs, key=lambda r: (r["condition"], r["algorithm"], r["seed"])):
        budget = int(run["budget"])
        value, kept, seen = final_top_mean(run["run_id"], budget)
        logged = float(run["metric_value"])
        rows.append({
            "run_id": run["run_id"], "condition": run["condition"],
            "algorithm": run["algorithm"], "seed": run["seed"], "budget": budget,
            "top_10_auc_logged": f"{logged:.6f}",
            "final_top_10_mean": f"{value:.6f}",
            "valid_unique_in_budget": kept, "rows_in_budget": seen,
        })
        cells.setdefault((run["condition"], run["algorithm"]), []).append(value)
        print(f"  {run['run_id']:<40}{logged:>11.4f}{value:>14.4f}{kept:>8}")

    path = ROOT / "results" / f"metric_robustness_{args.task}.csv"
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    rng = np.random.default_rng(BOOTSTRAP_SEED)
    print(f"\nFinal top-{TOP_N} mean per cell, 95% stratified bootstrap over seeds, "
          f"{RESAMPLES} resamples, seed {BOOTSTRAP_SEED}.")
    print(f"  {'condition':<22}{'arm':<11}{'n':>3}{'mean':>9}{'low':>9}{'high':>9}")
    for condition, label in CONDITIONS:
        for arm in ("reinforce", "a2c"):
            if (condition, arm) not in cells:
                continue
            mean, low, high = boot_mean(cells[(condition, arm)], rng)
            print(f"  {label:<22}{mf.ARM_LABEL[arm]:<11}"
                  f"{len(cells[(condition, arm)]):>3}{mean:>9.4f}{low:>9.4f}{high:>9.4f}")

    print("\nA2C minus REINFORCE, under each summary. The Top-10 AUC row is read from\n"
          "scripts/make_figures.py and is the number already in the paper.")
    print(f"  {'condition':<22}{'summary':<20}{'difference':>11}{'low':>9}{'high':>9}")
    for condition, label in CONDITIONS:
        if (condition, "a2c") not in cells or (condition, "reinforce") not in cells:
            continue
        point, low, high = boot_difference(
            cells[(condition, "a2c")], cells[(condition, "reinforce")], rng)
        print(f"  {label:<22}{'final top-10 mean':<20}{point:>+11.4f}{low:>+9.4f}"
              f"{high:>+9.4f}")

    print(f"\nWritten to {path.relative_to(ROOT)}.")
    print("The Top-10 AUC values above are the logged ones, unchanged. This second\n"
          "summary is a declared robustness check and replaces no reported number.")


if __name__ == "__main__":
    main()
