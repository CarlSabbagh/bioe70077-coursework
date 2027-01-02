#!/usr/bin/env python3
"""Learning curves: Top-10 AUC against the molecules generated so far.

Written by Claude (Anthropic) at my request. See AI_USE.md.

The paper reports four numbers per condition and never shows the training. This
draws it, for every reported run, from molecules already under results/raw/. No
new compute.

TWO STEPS, because only the first needs ACEGEN's environment.

  1. EXTRACT, in ACEGEN's venv, which has moleval:

         python scripts/make_learning_curves.py --task albuterol --extract
         python scripts/make_learning_curves.py --task jnk3 --extract

     Writes results/learning_curve_<task>.csv, one row per run and budget, and
     that file is committed. Takes a few minutes per task.

  2. PLOT, anywhere, from the committed CSV:

         python scripts/make_learning_curves.py --task albuterol

     Writes figures/fig7_learning[_<task>].pdf.

THE METRIC IS NOT REIMPLEMENTED HERE. Every value on every curve comes from
moleval's own ScoreMetrics.top_auc, called exactly as src/mine/run_experiment.py
calls it, with the budget cut down to the point being plotted. A curve's last
point is therefore the number already in results/run_index.csv, and --extract
checks that for every run and refuses to write the file if any run disagrees by
more than 1e-9. Three hand-written reimplementations of this metric were tried on
2026-12-25 and all three returned a different number (0.655526, 0.652825 and
0.646712 against a logged 0.64254), which is why the check exists and why the
extraction cannot be done outside ACEGEN's environment.

WHAT THE CURVE MEANS. The point at budget k is the Top-10 AUC the run would have
scored had the budget been k: the mean score of its ten best molecules so far,
integrated over the molecules generated and divided by k. It rises when a run
finds better molecules and falls when it stops finding them, so a run that
reaches a high score early sits above one that reaches the same score late. That
is the property Limitations item 5 declares the metric has, drawn rather than
asserted.

The bootstrap band is over seeds, with a generator of its own, so nothing here can
move an interval in the paper. See the header of scripts/make_seed_figures.py.
"""

import argparse
import csv
import sys
from pathlib import Path

try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ModuleNotFoundError as missing:
    sys.exit(f"{missing.name} is not installed. python -m pip install matplotlib")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_figures as mf  # noqa: E402  one loader, one style

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "results" / "raw"
FIGURES = ROOT / "figures"
RESAMPLES = mf.RESAMPLES
BOOTSTRAP_SEED = mf.BOOTSTRAP_SEED
GRID_POINTS = 20          # budgets per run, evenly spaced; the last is the full budget
TOLERANCE = 1e-9          # how far a curve's last point may sit from the logged value

# The conditions drawn, and how to label them. The headline comparison only: the
# ablations have one arm each, so a two-arm learning curve cannot be drawn for them.
CONDITIONS = [("default", "Shipped settings"), ("tuned", "Matched tuning")]


def cache_path(task):
    return ROOT / "results" / f"learning_curve_{task}.csv"


# --------------------------------------------------------------------------
# Step 1: extract, in ACEGEN's environment
# --------------------------------------------------------------------------

def extract(task, runs):
    """Call moleval's own top_auc at a grid of budgets, for every reported run."""
    try:
        import pandas as pd
        import yaml
        from moleval.metrics.score_metrics import ScoreMetrics
    except ModuleNotFoundError as missing:
        sys.exit(
            f"{missing.name} is not installed in this environment.\n"
            f"--extract needs moleval, which comes with ACEGEN. Run it with ACEGEN's\n"
            f"interpreter, the one src/mine/run_experiment.py uses."
        )

    rows, mismatches = [], []
    for n, run in enumerate(runs, 1):
        run_id = run["run_id"]
        budget = int(run["budget"]) if run.get("budget") else None
        run_dir = RAW / run_id
        try:
            (scores_file,) = run_dir.glob("acegen_*/scores.csv")
        except ValueError:
            sys.exit(f"{run_id}: expected exactly one acegen_*/scores.csv under {run_dir}")
        scores = pd.read_csv(scores_file, index_col=0)
        (task_file,) = scores_file.parent.glob("*_config.json")
        endpoint = yaml.safe_load(task_file.read_text())["scoring"]["method"]
        if budget is None:
            budget = len(scores)

        print(f"[{n}/{len(runs)}] {run_id}: {len(scores)} scored molecules", flush=True)
        for i in range(1, GRID_POINTS + 1):
            k = max(1, round(budget * i / GRID_POINTS))
            metrics = ScoreMetrics(scores=scores.head(k), budget=k)
            (value,) = metrics.top_auc(
                scores=metrics.scores, budget=k, top_n=[10], endpoint=endpoint
            ).values()
            rows.append({
                "run_id": run_id,
                "condition": run["condition"],
                "algorithm": run["algorithm"],
                "seed": run["seed"],
                "budget": k,
                "top_10_auc": f"{float(value):.6f}",
            })
        logged = float(run["metric_value"])
        final = float(rows[-1]["top_10_auc"])
        if abs(final - logged) > TOLERANCE:
            mismatches.append((run_id, logged, final))

    if mismatches:
        print("\nTHE CURVE DOES NOT END AT THE LOGGED VALUE. Nothing was written.")
        for run_id, logged, final in mismatches:
            print(f"  {run_id}: run_index.csv {logged:.6f}, curve ends {final:.6f}")
        sys.exit(
            "Every reported number must come from the logged run. Fix the extraction\n"
            "before plotting anything, and do not hand-compute the metric to make it fit."
        )

    path = cache_path(task)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n{len(runs)} runs, {len(rows)} rows -> {path.relative_to(ROOT)}")
    print(f"Every curve ends within {TOLERANCE} of its run_index.csv value. Commit the "
          f"file, then plot without --extract.")


# --------------------------------------------------------------------------
# Step 2: plot, anywhere
# --------------------------------------------------------------------------

def load_cache(task):
    path = cache_path(task)
    if not path.exists():
        sys.exit(
            f"{path.relative_to(ROOT)} does not exist.\n"
            f"Run this with --extract first, in ACEGEN's environment."
        )
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def curves(rows):
    """{(condition, algorithm): (budgets, matrix of one row per seed)}."""
    cells = {}
    for row in rows:
        key = (row["condition"], row["algorithm"])
        cells.setdefault(key, {}).setdefault(row["run_id"], []).append(
            (int(row["budget"]), float(row["top_10_auc"]))
        )
    out = {}
    for key, runs in cells.items():
        series = []
        budgets = None
        for run_id in sorted(runs):
            points = sorted(runs[run_id])
            here = [b for b, _ in points]
            if budgets is None:
                budgets = here
            elif here != budgets:
                sys.exit(f"{run_id} was extracted on a different grid of budgets")
            series.append([v for _, v in points])
        out[key] = (np.array(budgets), np.array(series))
    return out


def draw(cells, path):
    present = [(c, label) for c, label in CONDITIONS
               if (c, "reinforce") in cells and (c, "a2c") in cells]
    if not present:
        sys.exit("neither headline condition has both arms in the cache")
    # The legend and the axis label sat in a band below the panels that took a
    # third of the figure's height, and a figure in this paper is as tall as its
    # aspect ratio makes it at one column width. Both now sit in the whitespace
    # under the curves, which costs the paper a quarter of a page less.
    fig, axes = plt.subplots(1, len(present), figsize=(3.5, 1.95), sharey=True)
    fig.subplots_adjust(bottom=0.20, top=0.86, wspace=0.08)
    axes = np.atleast_1d(axes)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    printed = []
    for ax, (condition, label) in zip(axes, present):
        for arm in ("reinforce", "a2c"):
            budgets, series = cells[(condition, arm)]
            mean = series.mean(axis=0)
            draws = rng.integers(0, len(series), size=(RESAMPLES, len(series)))
            sampled = series[draws].mean(axis=1)
            low = np.percentile(sampled, 2.5, axis=0)
            high = np.percentile(sampled, 97.5, axis=0)
            ax.fill_between(budgets / 1000, low, high, color=mf.ARM_COLOUR[arm],
                            alpha=0.16, linewidth=0)
            ax.plot(budgets / 1000, mean, color=mf.ARM_COLOUR[arm], linewidth=1.3,
                    marker=mf.ARM_MARKER[arm], markersize=2.6, markevery=4,
                    label=mf.ARM_LABEL[arm])
            printed.append((label, mf.ARM_LABEL[arm], len(series), mean[0], mean[-1],
                            low[-1], high[-1]))
        # Lab 8 section 2.1, verbatim: "Dashed lines show the baselines." The
        # baseline of this study is ACEGEN's published mean for the arm, which the
        # curve has to be read against, so each arm's published value is drawn as a
        # dashed line in that arm's colour. PUBLISHED_BY_TASK is the only source of
        # these values in this repository and main() sets it from --task, so no
        # number is typed here. The lines carry no legend entry: two more entries
        # would push the legend over a single column width, and the note below the
        # curves names them instead.
        for arm in ("reinforce", "a2c"):
            published, _ = mf.PUBLISHED[arm]
            ax.axhline(published, color=mf.ARM_COLOUR[arm], linewidth=0.9,
                       linestyle=(0, (4, 2)), zorder=1)
        ax.set_title(label)
        ax.margins(x=0.03)
    # The whole range of the score, as Lab 8's fourth rule for a learning curve asks:
    # the reader judges the size of a difference from the axis, and an axis cut to the
    # data makes a small gap look large. Top-10 AUC is bounded in [0, 1], so 0 to 1 is
    # the whole range. Same convention as scripts/make_seed_figures.py.
    axes[0].set_ylim(-0.03, 1.03)
    axes[0].set_ylabel(f"{mf.METRIC} (dimensionless)")  # units on every axis, as fig1 and fig3 carry them
    # One label under both panels: per-panel labels overlap at a single column width.
    # The axis label takes the axis-label size of the style, not the figure
    # default, which is larger than every other string in the figure and
    # breaks the three-size ladder the other figures keep.
    fig.supxlabel("Molecules generated (thousands)", y=0.01,
                  fontsize=plt.rcParams["axes.labelsize"])
    axes[0].text(0.03, 0.02, "dashed: published mean [1]", transform=axes[0].transAxes,
                 ha="left", va="bottom", color=mf.META_GREY, fontsize=7)
    handles, names = axes[0].get_legend_handles_labels()
    axes[-1].legend(handles, names, loc="lower right", ncol=1, handlelength=1.4,
                    borderpad=0.1, labelspacing=0.25, handletextpad=0.4)
    fig.savefig(path)
    plt.close(fig)
    print(f"\n{path.name}: Top-10 AUC against the molecules generated so far")
    print(f"  {'condition':<20}{'arm':<11}{'n':>3}{'first':>9}{'final':>9}"
          f"{'low':>9}{'high':>9}")
    for label, arm, n, first, final, low, high in printed:
        print(f"  {label:<20}{arm:<11}{n:>3}{first:>9.4f}{final:>9.4f}"
              f"{low:>9.4f}{high:>9.4f}")
    print("\nThe final column is the condition's headline number. Check it against "
          "scripts/make_figures.py before the figure goes in the paper.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="albuterol", choices=list(mf.TASK_LABEL))
    parser.add_argument("--extract", action="store_true",
                        help="recompute the curves from results/raw/ (needs moleval)")
    args = parser.parse_args()

    mf.TASK = args.task
    mf.PUBLISHED = mf.PUBLISHED_BY_TASK[args.task]

    if args.extract:
        wanted = {c for c, _ in CONDITIONS}
        runs = [r for r in mf.load() if r["condition"] in wanted]
        if not runs:
            sys.exit(f"no completed {args.task} runs in the headline conditions")
        print(f"{len(runs)} runs, {GRID_POINTS} budgets each, "
              f"{mf.TASK_LABEL[args.task]}.")
        extract(args.task, runs)
        return

    mf.style()
    FIGURES.mkdir(exist_ok=True)
    tag = "" if args.task == "albuterol" else f"_{args.task}"
    cells = curves(load_cache(args.task))
    draw(cells, FIGURES / f"fig7_learning{tag}.pdf")
    print("Open it and check it before it goes in the paper.")


if __name__ == "__main__":
    main()
