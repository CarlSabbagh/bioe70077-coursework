#!/usr/bin/env python3
"""Seed-level figures: every seed, probability of improvement, performance profile.

Written by Claude (Anthropic) at my request. See AI_USE.md.

scripts/make_figures.py reports each condition as a mean with an interval. Three
things that mean cannot show are drawn here, from the same run index and the same
filtering, because this script imports make_figures and calls its loader rather
than reading the index again. There is one definition of "a completed run of this
task with a metric value" in this repository and it lives in that function.

    python scripts/make_seed_figures.py
    python scripts/make_seed_figures.py --task jnk3

Figures, one set per task, all vector (CLAUDE.md requires PDF or SVG):

  fig4_seeds[_<task>].pdf        every seed's Top-10 AUC, beside its condition mean
  fig5_improvement[_<task>].pdf  probability that A2C beats REINFORCE, per condition
  fig6_profile[_<task>].pdf      fraction of runs scoring above a threshold

Figure 5 is the probability of improvement of Agarwal et al. 2021, the same paper
the design cites for the intervals: P(A2C > REINFORCE) estimated over all 25 seed
pairs of a condition, ties counted as a half, with a stratified bootstrap interval
over seeds. Figure 6 is that paper's performance profile, the fraction of runs of
an arm whose score exceeds each threshold, with a pointwise bootstrap interval.

WHY THIS IS A SEPARATE SCRIPT AND NOT MORE OF make_figures.py. That script draws
every cell and every difference from ONE advancing pseudorandom generator, so
adding anything to it moves the endpoints of every interval below the addition and
forces a requote of the paper. Every bootstrap here takes a generator of its own,
seeded from the same constant, so nothing in this file can move a number already
in the paper, and adding a figure here later cannot either.

The script computes no metric. It reads the Top-10 AUC that src/mine/run_experiment.py
computed with MolScore's own function and logged, so no second definition of the
metric exists anywhere in this repository.
"""

import argparse
import sys
from pathlib import Path

try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ModuleNotFoundError as missing:
    sys.exit(
        f"{missing.name} is not installed in this environment.\n"
        f"Install it with:  python -m pip install matplotlib"
    )

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_figures as mf  # noqa: E402  one loader, one metric, one style

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "figures"
RESAMPLES = mf.RESAMPLES
BOOTSTRAP_SEED = mf.BOOTSTRAP_SEED

# Conditions drawn, in this order, and how to label them. A condition absent from
# the index for the selected task is skipped with a printed note rather than drawn
# empty, because an empty slot in a figure reads as a zero.
CONDITIONS = [
    ("default", "Shipped settings"),
    ("tuned", "Matched tuning"),
    ("ablation_noreplay", "Replay off, shipped"),
    ("ablation_noreplay_tuned", "Replay off, tuned"),
    ("diag_prefetch", "Prefetching restored"),
]


def by_condition(runs):
    """{(condition, algorithm): [(seed, score), ...]}, seeds in numerical order."""
    cells = {}
    for row in runs:
        key = (row["condition"], row["algorithm"])
        cells.setdefault(key, []).append(
            (int(row["seed"]), float(row["metric_value"]))
        )
    for key in cells:
        cells[key].sort()
    return cells


def boot_mean(values, rng):
    """95% interval on the mean, resampling the seeds with replacement."""
    values = np.asarray(values, dtype=float)
    draws = rng.integers(0, len(values), size=(RESAMPLES, len(values)))
    means = values[draws].mean(axis=1)
    return np.percentile(means, 2.5), np.percentile(means, 97.5)


def probability_of_improvement(x, y):
    """P(X > Y) over all pairs, a tie counted as a half. Agarwal et al. 2021."""
    x = np.asarray(x, dtype=float)[:, None]
    y = np.asarray(y, dtype=float)[None, :]
    return float((x > y).mean() + 0.5 * (x == y).mean())


# --------------------------------------------------------------------------
# Figure 4: every seed
# --------------------------------------------------------------------------

def draw_seeds(cells, path, conditions=None):
    """Each run as a point, with its condition mean and interval behind it.

    conditions restricts the rows to those condition keys, in CONDITIONS order, for
    a figure whose one sentence is about those cells alone. The rows kept are
    visited in the same order as in the unrestricted figure and the generator is
    fresh at every call, so a kept row's interval is identical in both figures.
    """
    rows = [(c, label, arm) for c, label in CONDITIONS for arm in ("reinforce", "a2c")
            if (c, arm) in cells and (conditions is None or c in conditions)]
    if not rows:
        return None
    # Height by row count, as draw_improvement already sets it: a fixed height
    # spreads four rows over the space six need and costs the paper a page.
    fig, ax = plt.subplots(figsize=(3.5, 0.62 + 0.26 * len(rows)))
    # Two generators on purpose. The bootstrap stream must not be disturbed by the
    # cosmetic jitter, so that the means and intervals printed here are the same
    # numbers scripts/make_figures.py prints and the paper quotes.
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    jitter_rng = np.random.default_rng(BOOTSTRAP_SEED + 1)
    ticks, labels, printed = [], [], []
    for position, (condition, label, arm) in enumerate(rows):
        scores = [s for _, s in cells[(condition, arm)]]
        low, high = boot_mean(scores, rng)
        mean = float(np.mean(scores))
        colour = mf.ARM_COLOUR[arm]
        ax.plot([low, high], [position, position], color=colour, linewidth=1.2,
                solid_capstyle="butt", zorder=2)
        ax.plot([mean], [position], marker=mf.ARM_MARKER[arm], markersize=5,
                color=colour, zorder=4)
        # Lab 8 section 2.2 draws the median as well as the mean, because its own
        # interpretation question is how far the low seeds pull one from the other.
        # A median needs no random draw, so the bootstrap stream is untouched.
        median = float(np.median(scores))
        ax.plot([median, median], [position - 0.22, position + 0.22], color=colour,
                linewidth=1.6, solid_capstyle="butt", zorder=5)
        jitter = jitter_rng.uniform(-0.16, 0.16, size=len(scores))
        ax.plot(scores, position + jitter, linestyle="none", marker="o",
                markersize=3, markerfacecolor="none", markeredgecolor=colour,
                markeredgewidth=0.7, alpha=0.75, zorder=3)
        ticks.append(position)
        labels.append(f"{label}, {mf.ARM_LABEL[arm]}")
        printed.append((label, mf.ARM_LABEL[arm], len(scores), mean, median, low, high,
                        min(scores), max(scores)))
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlabel(f"{mf.METRIC} (dimensionless, 0 to 1)")
    # The title must be true of the rows drawn: a restricted figure holds only the
    # conditions the paper's equivalence test compares, not every reported run.
    whole = conditions is None
    ax.set_title(f"{'Every reported run' if whole else 'The two compared conditions'}, "
                 f"{mf.TASK_LABEL[mf.TASK]}")
    ax.margins(x=0.06, y=0.08)
    ax.text(0.99, 0.02, "higher = better", transform=ax.transAxes, ha="right",
            va="bottom", color=mf.META_GREY, fontsize=7)
    fig.savefig(path)
    plt.close(fig)
    print(f"\n{path.name}: every seed, with the condition mean and its interval")
    print(f"  {'condition':<22}{'arm':<11}{'n':>3}{'mean':>9}{'median':>9}{'low':>9}"
          f"{'high':>9}{'min':>9}{'max':>9}")
    for label, arm, n, mean, median, low, high, lo, hi in printed:
        print(f"  {label:<22}{arm:<11}{n:>3}{mean:>9.4f}{median:>9.4f}{low:>9.4f}{high:>9.4f}"
              f"{lo:>9.4f}{hi:>9.4f}")
    return path


# --------------------------------------------------------------------------
# Figure 5: probability of improvement
# --------------------------------------------------------------------------

def draw_improvement(cells, path):
    """P(A2C > REINFORCE) per condition, with a bootstrap interval over seeds."""
    rows = [(c, label) for c, label in CONDITIONS
            if (c, "reinforce") in cells and (c, "a2c") in cells]
    if not rows:
        print("\nfig5 skipped: no condition of this task has both arms")
        return None
    # One row is about 0.42 in; a fixed height leaves a two-row panel mostly empty.
    fig, ax = plt.subplots(figsize=(3.5, 0.95 + 0.42 * len(rows)))
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    ticks, labels, printed = [], [], []
    for position, (condition, label) in enumerate(rows):
        a2c = np.array([s for _, s in cells[(condition, "a2c")]], dtype=float)
        rein = np.array([s for _, s in cells[(condition, "reinforce")]], dtype=float)
        point = probability_of_improvement(a2c, rein)
        draws_a = rng.integers(0, len(a2c), size=(RESAMPLES, len(a2c)))
        draws_r = rng.integers(0, len(rein), size=(RESAMPLES, len(rein)))
        sampled = np.empty(RESAMPLES)
        for i in range(RESAMPLES):
            sampled[i] = probability_of_improvement(a2c[draws_a[i]], rein[draws_r[i]])
        low, high = np.percentile(sampled, 2.5), np.percentile(sampled, 97.5)
        ax.plot([low, high], [position, position], color=mf.ARM_COLOUR["a2c"],
                linewidth=1.2, solid_capstyle="butt", zorder=2)
        ax.plot([point], [position], marker="s", markersize=5,
                color=mf.ARM_COLOUR["a2c"], zorder=3)
        ticks.append(position)
        labels.append(label)
        printed.append((label, len(a2c) * len(rein), point, low, high))
    ax.axvline(0.5, color=mf.META_GREY, linewidth=0.8, linestyle=(0, (4, 3)),
               zorder=1)
    # Axes coordinates, so the note sits inside the panel whatever the row count.
    ax.text(0.5, 1.02, "no difference", transform=ax.transAxes, color=mf.META_GREY,
            fontsize=7, ha="center", va="bottom")
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("P(A2C scores above REINFORCE) over seed pairs")
    ax.set_title(f"Probability of improvement, {mf.TASK_LABEL[mf.TASK]}", pad=14)
    ax.margins(y=0.30)
    fig.savefig(path)
    plt.close(fig)
    print(f"\n{path.name}: probability that A2C beats REINFORCE, over all seed pairs")
    print(f"  {'condition':<22}{'pairs':>6}{'P':>9}{'low':>9}{'high':>9}")
    for label, pairs, point, low, high in printed:
        print(f"  {label:<22}{pairs:>6}{point:>9.3f}{low:>9.3f}{high:>9.3f}")
    return path


# --------------------------------------------------------------------------
# Figure 6: performance profile
# --------------------------------------------------------------------------

def draw_profile(cells, path, conditions=("default", "tuned")):
    """Fraction of an arm's runs scoring above each threshold, with a band."""
    present = [(c, label) for c, label in CONDITIONS if c in conditions
               and (c, "reinforce") in cells and (c, "a2c") in cells]
    if not present:
        print("\nfig6 skipped: neither headline condition has both arms")
        return None
    every = [s for key in cells for _, s in cells[key]]
    grid = np.linspace(min(every), max(every), 200)
    fig, axes = plt.subplots(1, len(present), figsize=(3.5, 2.5), sharey=True)
    # Room reserved at the bottom for the legend, which no position inside the
    # panels leaves clear of a curve or its band.
    fig.subplots_adjust(bottom=0.34, top=0.88, wspace=0.08)
    axes = np.atleast_1d(axes)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    printed = []
    for ax, (condition, label) in zip(axes, present):
        for arm in ("reinforce", "a2c"):
            scores = np.array([s for _, s in cells[(condition, arm)]], dtype=float)
            fraction = (scores[None, :] > grid[:, None]).mean(axis=1)
            draws = rng.integers(0, len(scores), size=(RESAMPLES, len(scores)))
            sampled = (scores[draws][:, None, :] > grid[None, :, None]).mean(axis=2)
            low = np.percentile(sampled, 2.5, axis=0)
            high = np.percentile(sampled, 97.5, axis=0)
            ax.fill_between(grid, low, high, color=mf.ARM_COLOUR[arm], alpha=0.16,
                            linewidth=0)
            ax.plot(grid, fraction, color=mf.ARM_COLOUR[arm], linewidth=1.3,
                    label=mf.ARM_LABEL[arm])
            printed.append((label, mf.ARM_LABEL[arm], len(scores)))
        ax.set_title(label)
        ax.set_xlabel(f"{mf.METRIC} (dimensionless)")
        ax.margins(x=0.02)
    axes[0].set_ylabel("Fraction of runs above")
    axes[0].set_ylim(-0.03, 1.03)
    # Below the panels, not inside one: in every version tried, a legend placed
    # in an axes sat on top of a curve or its band.
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.0))
    fig.savefig(path)
    plt.close(fig)
    print(f"\n{path.name}: performance profile, {len(grid)} thresholds from "
          f"{grid[0]:.4f} to {grid[-1]:.4f}")
    for label, arm, n in printed:
        print(f"  {label:<22}{arm:<11}{n:>3} runs")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="albuterol",
                        choices=list(mf.TASK_LABEL), help="one task at a time")
    args = parser.parse_args()

    mf.TASK = args.task
    mf.PUBLISHED = mf.PUBLISHED_BY_TASK[args.task]
    mf.style()
    FIGURES.mkdir(exist_ok=True)
    tag = "" if args.task == "albuterol" else f"_{args.task}"

    runs = mf.load()
    cells = by_condition(runs)
    print(f"{mf.METRIC}, {mf.TASK_LABEL[args.task]}, {len(runs)} completed runs, "
          f"{len(cells)} condition and arm cells.\nEvery interval is a stratified "
          f"bootstrap over seeds, {RESAMPLES} resamples, seed {BOOTSTRAP_SEED}.")

    written = [
        draw_seeds(cells, FIGURES / f"fig4_seeds{tag}.pdf"),
        draw_improvement(cells, FIGURES / f"fig5_improvement{tag}.pdf"),
        draw_profile(cells, FIGURES / f"fig6_profile{tag}.pdf"),
        # The two reported cells alone: the figure the paper's equivalence test
        # needs, with the ablation rows left to fig3 and the full set to fig4.
        draw_seeds(cells, FIGURES / f"fig8_equivalence{tag}.pdf",
                   conditions=("default", "tuned")),
    ]
    written = [p for p in written if p]

    print("\nrun_ids behind each cell:")
    for (condition, arm), values in cells.items():
        seeds = ", ".join(str(seed) for seed, _ in values)
        print(f"  {condition}/{arm}: seeds {seeds}")
    print("\nwritten to figures/: " + ", ".join(p.name for p in written))
    print("Open each one and check it before it goes in the paper.")


if __name__ == "__main__":
    main()
