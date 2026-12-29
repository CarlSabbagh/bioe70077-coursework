#!/usr/bin/env python3
"""Per-cell summary statistics for every reported condition, from the run index.

Lab 8 of this module asks its results table for, per method, "the number of seeds, the mean
with its 95% interval, the interquartile mean (IQM ...) with its interval, and the worst and
best seed". Tables 1 to 3 of the paper carry the count, the mean, the standard deviation and
the interval, but not the median, the worst seed or the best seed. This table adds those
three, for every reported cell of both objectives, rather than widening the headline tables
in a paper at its page limit.

The IQM is deliberately absent and the reason belongs with it. Over five values the
interquartile mean averages the middle three and discards two, and the figure it would add
is a third summary of the same five numbers. Section 8.4 states the related decision for
aggregating across objectives, which is a different quantity.

Reads `results/run_index.csv` only, as every reported number in this study does.

IT DELIBERATELY DOES NOT PRINT THE MEAN OR ITS INTERVAL. Those come from
`scripts/make_figures.py` and from nowhere else, which is a standing rule of this
repository. A first version of this script recomputed them and produced endpoints that
differed from the paper's in the third and fourth decimal, because that script draws every
cell from one advancing generator and this one would draw them in a different order. Two
documents of the same study disagreeing about one interval is the defect that was found and
fixed in `make_figures.py` on 21 December, and recreating it here would be worse than the
gap this table fills. Only the standard deviation is repeated, because it involves no
random draw, and it is here so that a reader can match each row to its row of Tables 1 to 3.

Completed runs only, which is what the cells of Tables 1 to 3 contain; the count of runs
excluded from each cell is printed beside it, so a cell that lost a run says so.

Usage:  python3 scripts/make_cell_summary.py > /tmp/cells.md
"""

import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "results" / "run_index.csv"

TASKS = [("MolOpt:Albuterol_similarity", "Albuterol_similarity"), ("MolOpt:JNK3", "JNK3")]
CONDITIONS = [
    ("default", "Shipped settings"),
    ("tuned", "Matched tuning"),
    ("ablation_noreplay", "Shipped, replay removed"),
    ("ablation_noreplay_tuned", "Tuned, replay removed"),
    ("diag_prefetch", "Prefetching restored"),
]
ARMS = [("reinforce", "REINFORCE"), ("a2c", "A2C")]


def main() -> int:
    if not INDEX.is_file():
        raise SystemExit(f"missing index: {INDEX}")
    rows = list(csv.DictReader(INDEX.open()))

    print("| Objective | Condition | Arm | n | SD | Median | Worst seed | Best seed | "
          "Excluded |")
    print("|---|---|---|---|---|---|---|---|---|")
    for task_key, task_label in TASKS:
        for cond_key, cond_label in CONDITIONS:
            for arm_key, arm_label in ARMS:
                sel = [r for r in rows if r["task"] == task_key
                       and r["condition"] == cond_key and r["algorithm"] == arm_key]
                if not sel:
                    continue
                done = [r for r in sel if r["status"] == "complete"]
                excluded = len(sel) - len(done)
                values = np.array([float(r["metric_value"]) for r in done])
                if len(values) < 2:
                    continue
                seeds = [int(r["seed"]) for r in done]
                worst = seeds[int(np.argmin(values))]
                best = seeds[int(np.argmax(values))]
                print(f"| {task_label} | {cond_label} | {arm_label} | {len(values)} | "
                      f"{values.std(ddof=1):.4f} | {np.median(values):.4f} | "
                      f"{worst} ({values.min():.4f}) | {best} ({values.max():.4f}) | "
                      f"{excluded} |")

    print()
    print("Completed runs only. The mean and its 95 per cent interval for each row are in "
          "Tables 1 to 3 of the paper and are not repeated here, for the reason given at the "
          "head of `scripts/make_cell_summary.py`. `Excluded` counts runs of that cell with "
          "any other status; a zero throughout means no reported cell lost a run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
