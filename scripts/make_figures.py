#!/usr/bin/env python3
"""Generate every figure in the paper from results/run_index.csv.

Written by Claude (Anthropic) at my request. See AI_USE.md.

No figure is drawn by hand. Each one is produced here, from the run index, so a
marker can regenerate the whole set with one command and every plotted value
traces to a run_id. The script reads nothing under results/raw/ and runs no
experiment.

    ~/code/acegen-open/.venv/bin/python scripts/make_figures.py

It writes PDF (CLAUDE.md requires vector output) into figures/ and prints the
table of every value it plotted, so the numbers in the paper and the numbers in
the figures come from one computation and cannot drift apart.

Uncertainty is a stratified bootstrap over seeds, per task, 10,000 resamples,
following Agarwal et al. 2021. The resampling is seeded (BOOTSTRAP_SEED) so the
intervals are identical on every run.
"""

import csv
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

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "results" / "run_index.csv"
FIGURES = ROOT / "figures"
METRIC = "Top-10 AUC"
TASK = "albuterol"
RESAMPLES = 10_000
BOOTSTRAP_SEED = 20261216

# ACEGEN Table 1, Bou et al. 2024, page 5902. Mean and standard deviation over
# five seeds, as Table 6's caption states. Opened and checked against the paper
# by hand; see docs/reproduction_target.md.
PUBLISHED = {"reinforce": (0.68, 0.03), "a2c": (0.82, 0.04)}

ARM_LABEL = {"reinforce": "REINFORCE", "a2c": "A2C"}
# One focal hue for the arm the study is about, one desaturated comparator.
# Both reach 3:1 on white and stay distinguishable in greyscale and in
# deuteranopia, and each arm also carries its own marker shape, so colour is
# never the only cue.
ARM_COLOUR = {"reinforce": "#1B4F9C", "a2c": "#B5651D"}
ARM_MARKER = {"reinforce": "o", "a2c": "s"}
META_GREY = "#6B6B6B"


def style():
    """Three font sizes, open frame, outward ticks, vector-safe fonts."""
    base, mid, small = 9, 8, 7
    plt.rcParams.update({
        "figure.dpi": 400, "savefig.dpi": 400, "savefig.bbox": "tight",
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "font.size": base, "axes.titlesize": base, "axes.labelsize": base,
        "legend.fontsize": mid, "xtick.labelsize": small,
        "ytick.labelsize": small,
        "axes.titleweight": "regular", "axes.titlelocation": "left",
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.direction": "out", "ytick.direction": "out",
        "legend.frameon": False, "axes.grid": False,
    })


def load():
    """Completed Albuterol runs, grouped by (condition, algorithm)."""
    if not INDEX.exists():
        sys.exit(f"no run index at {INDEX}")
    runs = []
    with INDEX.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] != "complete":
                continue
            if TASK not in row["task"].lower():
                continue
            if row["metric_name"] != METRIC or not row["metric_value"]:
                continue
            runs.append(row)
    if not runs:
        sys.exit("no completed Albuterol runs with a metric value in the index")
    return runs


def pick(runs, condition, algorithm, trial_id=None):
    """The metric values of one cell, with their run_ids, in seed order."""
    cell = [r for r in runs
            if r["condition"] == condition and r["algorithm"] == algorithm
            and (trial_id is None or r["trial_id"] == trial_id)]
    cell.sort(key=lambda r: int(r["seed"]))
    return (np.array([float(r["metric_value"]) for r in cell]),
            [r["run_id"] for r in cell])


def bootstrap(values, rng):
    """Mean and 95% stratified bootstrap interval over seeds."""
    if len(values) == 0:
        return np.nan, np.nan, np.nan
    if len(values) == 1:
        return values[0], np.nan, np.nan
    draws = rng.integers(0, len(values), size=(RESAMPLES, len(values)))
    means = values[draws].mean(axis=1)
    return values.mean(), *np.percentile(means, [2.5, 97.5])


def difference(a, b, rng):
    """Mean difference a - b and its interval, resampling each arm separately."""
    if len(a) < 2 or len(b) < 2:
        return np.nan, np.nan, np.nan
    da = a[rng.integers(0, len(a), size=(RESAMPLES, len(a)))].mean(axis=1)
    db = b[rng.integers(0, len(b), size=(RESAMPLES, len(b)))].mean(axis=1)
    return a.mean() - b.mean(), *np.percentile(da - db, [2.5, 97.5])


def report(runs):
    """Every value the figures use, printed before anything is drawn."""
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    cells, order = {}, []
    for condition in ("default", "tuned", "ablation_noreplay", "diag_prefetch"):
        for arm in ("reinforce", "a2c"):
            values, ids = pick(runs, condition, arm)
            if len(values) == 0:
                continue
            cells[(condition, arm)] = (values, ids)
            order.append((condition, arm))

    print(f"{METRIC}, Albuterol_similarity, mean with 95% stratified bootstrap")
    print(f"interval over seeds, {RESAMPLES} resamples, seed {BOOTSTRAP_SEED}.\n")
    print(f"{'condition':<20}{'arm':<11}{'n':>3}  {'mean':>8}{'low':>9}{'high':>9}"
          f"{'sd':>8}")
    for key in order:
        values, _ = cells[key]
        mean, low, high = bootstrap(values, rng)
        sd = values.std(ddof=1) if len(values) > 1 else float("nan")
        print(f"{key[0]:<20}{ARM_LABEL[key[1]]:<11}{len(values):>3}  "
              f"{mean:>8.4f}{low:>9.4f}{high:>9.4f}{sd:>8.4f}")

    print("\nDifferences:")
    for label, (left, right) in {
        "A2C - REINFORCE, default": (("default", "a2c"), ("default", "reinforce")),
        "A2C - REINFORCE, tuned": (("tuned", "a2c"), ("tuned", "reinforce")),
        "tuned - default, REINFORCE": (("tuned", "reinforce"), ("default", "reinforce")),
        "tuned - default, A2C": (("tuned", "a2c"), ("default", "a2c")),
        "replay on - off, REINFORCE": (("default", "reinforce"),
                                       ("ablation_noreplay", "reinforce")),
        "prefetch on - off, A2C": (("diag_prefetch", "a2c"), ("default", "a2c")),
    }.items():
        if left not in cells or right not in cells:
            continue
        mean, low, high = difference(cells[left][0], cells[right][0], rng)
        print(f"  {label:<30}{mean:>+9.4f}  [{low:>+.4f}, {high:>+.4f}]")

    print("\nrun_ids behind each cell:")
    for key in order:
        print(f"  {key[0]}/{key[1]}: {', '.join(cells[key][1])}")
    print()
    return cells


def figure_headline(cells, path):
    """Figure 1. Default and tuned, both arms, with the published values."""
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    conditions = [c for c in ("default", "tuned")
                  if any((c, a) in cells for a in ARM_LABEL)]
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    offsets = {"reinforce": -0.11, "a2c": 0.11}

    for arm in ("reinforce", "a2c"):
        xs, ys, lo, hi = [], [], [], []
        for i, condition in enumerate(conditions):
            if (condition, arm) not in cells:
                continue
            mean, low, high = bootstrap(cells[(condition, arm)][0], rng)
            xs.append(i + offsets[arm])
            ys.append(mean)
            lo.append(mean - low)
            hi.append(high - mean)
        ax.errorbar(xs, ys, yerr=[lo, hi], fmt=ARM_MARKER[arm], markersize=5,
                    color=ARM_COLOUR[arm], ecolor=ARM_COLOUR[arm], elinewidth=1.2,
                    capsize=2.5, linestyle="none", zorder=3)
        # Name each arm beside its own rightmost point. A legend box here would
        # sit inside the data area and its swatches read as further points.
        if xs:
            ax.annotate(ARM_LABEL[arm], xy=(xs[-1], ys[-1]), xytext=(7, 0),
                        textcoords="offset points", va="center", ha="left",
                        color=ARM_COLOUR[arm], fontsize=9)
        # The published value for the same cell, in the same panel.
        if "default" in conditions:
            mean, sd = PUBLISHED[arm]
            ax.errorbar([conditions.index("default") + offsets[arm]], [mean],
                        yerr=[sd], fmt=ARM_MARKER[arm], markersize=5,
                        markerfacecolor="white", markeredgecolor=ARM_COLOUR[arm],
                        ecolor=ARM_COLOUR[arm], elinewidth=0.8, capsize=2,
                        linestyle="none", zorder=2)

    ax.set_xticks(range(len(conditions)))
    ax.set_xticklabels(["Shipped settings" if c == "default" else "Matched tuning"
                        for c in conditions])
    ax.set_ylabel(f"{METRIC} (dimensionless)")
    ax.set_title("Matched tuning does not favour A2C")
    ax.set_xlim(-0.45, len(conditions) - 0.20)
    ax.margins(y=0.14)
    ax.text(0.02, 0.97, "higher = better", transform=ax.transAxes, ha="left",
            va="top", color=META_GREY, fontsize=7)
    ax.text(0.98, 0.03,
            "n = 5 seeds per cell\nopen markers: published (ACEGEN Table 1)",
            transform=ax.transAxes, ha="right", va="bottom", color=META_GREY,
            fontsize=7)
    fig.savefig(path)
    plt.close(fig)


def figure_sensitivity(cells, runs, path):
    """Figure 2. The eight tuning configurations per arm, ordered by score."""
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    drawn = False
    for arm in ("reinforce", "a2c"):
        trials = sorted({r["trial_id"] for r in runs
                         if r["condition"] == "tuning" and r["algorithm"] == arm
                         and r["trial_id"]})
        means = []
        for trial in trials:
            values, _ = pick(runs, "tuning", arm, trial)
            if len(values):
                means.append(values.mean())
        if not means:
            continue
        drawn = True
        means.sort()
        ax.plot(range(1, len(means) + 1), means, marker=ARM_MARKER[arm],
                markersize=4, linewidth=1.2, color=ARM_COLOUR[arm],
                label=ARM_LABEL[arm])
        ax.annotate(f"{ARM_LABEL[arm]}\nspread {max(means) - min(means):.2f}",
                    xy=(len(means), means[-1]), xytext=(4, 0),
                    textcoords="offset points", va="center", ha="left",
                    color=ARM_COLOUR[arm], fontsize=9)
    if not drawn:
        plt.close(fig)
        return False
    ax.set_xticks(range(1, max(8, len(means)) + 1))
    ax.set_xlabel("Configuration, ranked by score")
    ax.set_ylabel(f"{METRIC} (dimensionless)")
    ax.set_title("Both arms are sensitive to the shared settings")
    ax.margins(x=0.22, y=0.12)
    ax.text(0.02, 0.97, "higher = better", transform=ax.transAxes, ha="left",
            va="top", color=META_GREY, fontsize=7)
    ax.text(0.02, 0.89, "n = 2 tuning seeds per configuration",
            transform=ax.transAxes, ha="left", va="top", color=META_GREY,
            fontsize=7)
    fig.savefig(path)
    plt.close(fig)
    return True


def figure_ablation(cells, path):
    """Figure 3. One factor changed at a time, inside each arm."""
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    bars = [
        ("REINFORCE\nreplay off", ("ablation_noreplay", "reinforce")),
        ("REINFORCE\nas shipped", ("default", "reinforce")),
        ("A2C\nas shipped", ("default", "a2c")),
        ("A2C\nprefetch on", ("diag_prefetch", "a2c")),
    ]
    bars = [(label, key) for label, key in bars if key in cells]
    if not bars:
        return False
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    for i, (label, key) in enumerate(bars):
        mean, low, high = bootstrap(cells[key][0], rng)
        arm = key[1]
        ax.errorbar([i], [mean], yerr=[[mean - low], [high - mean]],
                    fmt=ARM_MARKER[arm], markersize=5, color=ARM_COLOUR[arm],
                    ecolor=ARM_COLOUR[arm], elinewidth=1.2, capsize=2.5,
                    linestyle="none", zorder=3)
    # The claim in the title is about the distance to the published A2C value,
    # so that value belongs in the same panel as the measurements.
    ax.axhline(PUBLISHED["a2c"][0], color=META_GREY, linewidth=0.8,
               linestyle=(0, (4, 3)), zorder=1)
    ax.annotate(f"published A2C, {PUBLISHED['a2c'][0]:.2f}",
                xy=(len(bars) - 1, PUBLISHED["a2c"][0]), xytext=(0, 4),
                textcoords="offset points", ha="right", va="bottom",
                color=META_GREY, fontsize=7)
    ax.set_xticks(range(len(bars)))
    ax.set_xticklabels([label for label, _ in bars])
    ax.set_ylabel(f"{METRIC} (dimensionless)")
    ax.set_title("Neither declared difference explains the published gap")
    ax.set_xlim(-0.5, len(bars) - 0.5)
    ax.margins(y=0.16)
    ax.text(0.02, 0.97, "higher = better", transform=ax.transAxes, ha="left",
            va="top", color=META_GREY, fontsize=7)
    ax.text(0.98, 0.03, "n = 5 seeds per point", transform=ax.transAxes,
            ha="right", va="bottom", color=META_GREY, fontsize=7)
    fig.savefig(path)
    plt.close(fig)
    return True


def main():
    style()
    FIGURES.mkdir(exist_ok=True)
    runs = load()
    cells = report(runs)

    written = []
    if any(("default", a) in cells for a in ARM_LABEL):
        figure_headline(cells, FIGURES / "fig1_headline.pdf")
        written.append("fig1_headline.pdf")
    if figure_sensitivity(cells, runs, FIGURES / "fig2_sensitivity.pdf"):
        written.append("fig2_sensitivity.pdf")
    if figure_ablation(cells, FIGURES / "fig3_ablation.pdf"):
        written.append("fig3_ablation.pdf")

    print("written to figures/: " + (", ".join(written) or "nothing"))
    print("Open each one and check it before it goes in the paper.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
