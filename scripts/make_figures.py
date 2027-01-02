#!/usr/bin/env python3
"""Generate every figure in the paper from results/run_index.csv.

Written by Claude (Anthropic) at my request. See AI_USE.md.

No figure is drawn by hand. Each one is produced here, from the run index, so a
marker can regenerate the whole set with one command and every plotted value
traces to a run_id. The script reads nothing under results/raw/ and runs no
experiment.

    ~/code/acegen-open/.venv/bin/python scripts/make_figures.py
    ~/code/acegen-open/.venv/bin/python scripts/make_figures.py --task jnk3

One task at a time. Section 7 of the experimental design reports each task
separately and forbids aggregating the two, so the script never mixes them.

It writes PDF (CLAUDE.md requires vector output) into figures/ and prints the
table of every value it plotted, so the numbers in the paper and the numbers in
the figures come from one computation and cannot drift apart.

Uncertainty is a stratified bootstrap over seeds, per task, 10,000 resamples,
following Agarwal et al. 2021. The resampling is seeded (BOOTSTRAP_SEED) so the
intervals are identical on every run.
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
    sys.exit(
        f"{missing.name} is not installed in this environment.\n"
        f"Install it with:  python -m pip install matplotlib"
    )

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_configs import TUNING_SEEDS  # noqa: E402  one source for the seed count

INDEX = ROOT / "results" / "run_index.csv"
FIGURES = ROOT / "figures"
METRIC = "Top-10 AUC"
RESAMPLES = 10_000
BOOTSTRAP_SEED = 20261216

# ACEGEN Table 1, Bou et al. 2024, page 5902. Mean and standard deviation over
# five seeds, as Table 6's caption states. Opened and checked against the paper
# by hand; see docs/reproduction_target.md.
PUBLISHED_BY_TASK = {
    "albuterol": {"reinforce": (0.68, 0.03), "a2c": (0.82, 0.04)},
    "jnk3": {"reinforce": (0.75, 0.03), "a2c": (0.74, 0.06)},
}
TASK_LABEL = {"albuterol": "Albuterol_similarity", "jnk3": "JNK3"}

# The equivalence margin for the control claim, declared in
# docs/experimental_design.md sections 2.1 and 2.2 before any JNK3 run and derived
# from the published standard deviations, never from our own spread. It applies to
# the JNK3 default gap and to nothing else. Albuterol carries no such claim, so its
# entry is None and no equivalence verdict is printed for it.
MARGIN = {"albuterol": None, "jnk3": 0.07}

# Set from --task in main(). The script reports one task at a time, because the
# design forbids aggregating the two (section 7: per-task intervals, no IQM).
TASK = "albuterol"
PUBLISHED = PUBLISHED_BY_TASK["albuterol"]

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
    """Completed runs of the selected task, grouped by (condition, algorithm)."""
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
        sys.exit(f"no completed {TASK_LABEL[TASK]} runs with a metric value "
                 f"in the index")
    return runs


def load_all():
    """Every logged run of the selected task, completed or not.

    The compute table counts a failed run in its block, because the brief requires
    every executed run to be reported, so it cannot be built from load()'s output.
    """
    rows = []
    with INDEX.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if TASK in row["task"].lower():
                rows.append(row)
    return rows


def compute_report(rows):
    """Measured wall clock per block, the source for the paper's compute table."""
    if not rows:
        return
    blocks, order = {}, []
    for row in rows:
        key = (row["condition"], row["algorithm"])
        if key not in blocks:
            blocks[key] = []
            order.append(key)
        blocks[key].append(row)

    print(f"\nMeasured wall clock, {TASK_LABEL[TASK]}. Every logged run, failed runs "
          f"included in\nthe count and the total; the median is over completed runs only.")
    print(f"{'condition':<24}{'arm':<11}{'runs':>5}{'failed':>7}  {'median/run':>12}"
          f"{'block total':>13}")
    total_s, total_n = 0.0, 0
    for key in order:
        rows_here = blocks[key]
        seconds = [float(r["wall_clock_s"]) for r in rows_here if r["wall_clock_s"]]
        done = [float(r["wall_clock_s"]) for r in rows_here
                if r["status"] == "complete" and r["wall_clock_s"]]
        failed = sum(1 for r in rows_here if r["status"] != "complete")
        block = sum(seconds)
        total_s += block
        total_n += len(rows_here)
        median = f"{float(np.median(done)):.1f} s" if done else "n/a"
        print(f"{key[0]:<24}{ARM_LABEL.get(key[1], key[1]):<11}{len(rows_here):>5}"
              f"{failed:>7}  {median:>12}{block / 3600:>12.2f} h")
    print(f"{'Total':<31}{total_n:>5}{'':>7}  {'':>12}{total_s / 3600:>12.2f} h")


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
    for condition in ("default", "tuned", "ablation_noreplay", "diag_prefetch",
                      "ablation_noreplay_tuned"):
        for arm in ("reinforce", "a2c"):
            values, ids = pick(runs, condition, arm)
            if len(values) == 0:
                continue
            cells[(condition, arm)] = (values, ids)
            order.append((condition, arm))

    print(f"{METRIC}, {TASK_LABEL[TASK]}, mean with 95% stratified bootstrap")
    print(f"interval over seeds, {RESAMPLES} resamples, seed {BOOTSTRAP_SEED}.\n")
    print(f"{'condition':<24}{'arm':<11}{'n':>3}  {'mean':>8}{'low':>9}{'high':>9}"
          f"{'sd':>8}")
    for key in order:
        values, _ = cells[key]
        mean, low, high = bootstrap(values, rng)
        sd = values.std(ddof=1) if len(values) > 1 else float("nan")
        print(f"{key[0]:<24}{ARM_LABEL[key[1]]:<11}{len(values):>3}  "
              f"{mean:>8.4f}{low:>9.4f}{high:>9.4f}{sd:>8.4f}")

    # Criterion 3's match rule, from docs/reproduction_target.md: a cell reproduces
    # when the published mean falls inside our 95% interval. The signed difference is
    # printed either way, so a cell that does not reproduce is reported, not buried.
    if ("default", "reinforce") in cells or ("default", "a2c") in cells:
        print("\nReproduction of the published default cells "
              "(ACEGEN Table 1, p. 5902):")
        for arm in ("reinforce", "a2c"):
            if ("default", arm) not in cells:
                continue
            values, _ = cells[("default", arm)]
            mean, low, high = bootstrap(values, np.random.default_rng(BOOTSTRAP_SEED))
            published = PUBLISHED[arm][0]
            inside = low <= published <= high
            print(f"  {ARM_LABEL[arm]:<11}ours {mean:.4f} [{low:.4f}, {high:.4f}]  "
                  f"published {published:.2f}  difference {mean - published:>+.4f}  "
                  f"{'REPRODUCED' if inside else 'NOT reproduced'}")

    print("\nDifferences:")
    # Each difference is computed ONCE and stored, because the equivalence block
    # below reports two of these same quantities. Recomputing them there drew a
    # second bootstrap sample and printed a second, slightly different interval for
    # the same number in the same output, which is exactly the traceability friction
    # Criterion 5 marks.
    #
    # WARNING, learned on 22 December 2026. These differences share the generator that
    # draws the cell table above, so they move when a CELL is added, not only when a
    # difference is added. Appending the tuned ablation as the last condition left the
    # cell table byte-identical and still shifted every difference below it in the
    # third and fourth decimal, because the new cell draws before this block. Nothing
    # here is wrong: one seeded pass, deterministic and reproducible. But if you add a
    # condition, EVERY difference in the paper must be re-read from this script, and
    # the published bounds will differ in the last decimal even where the data behind
    # them is untouched. Giving this block its own generator would fix that and would
    # itself move every difference once, including the JNK3 equivalence bounds, so it
    # was not done while the paper was being finished.
    differences = {}
    for label, (left, right) in {
        "A2C - REINFORCE, default": (("default", "a2c"), ("default", "reinforce")),
        "A2C - REINFORCE, tuned": (("tuned", "a2c"), ("tuned", "reinforce")),
        "tuned - default, REINFORCE": (("tuned", "reinforce"), ("default", "reinforce")),
        "tuned - default, A2C": (("tuned", "a2c"), ("default", "a2c")),
        "replay on - off, REINFORCE": (("default", "reinforce"),
                                       ("ablation_noreplay", "reinforce")),
        "prefetch on - off, A2C": (("diag_prefetch", "a2c"), ("default", "a2c")),
        # Appended LAST on purpose. The bootstrap draws from one advancing generator, so
        # inserting a row anywhere above would shift every interval printed after it.
        # Section 9.4 states this comparison, which had no entry here and so no audited
        # interval, against the standing rule that every interval in the paper is read
        # from this script and from nothing else.
        "A2C prefetch on - REINFORCE default": (("diag_prefetch", "a2c"),
                                                ("default", "reinforce")),
        # Appended LAST, after the line above, for the same reason it was: the two
        # comparisons section 12.6 of the design fixes as the reading of the tuned
        # ablation. Adding them anywhere earlier would shift every interval below.
        "replay on - off, REINFORCE tuned": (("tuned", "reinforce"),
                                             ("ablation_noreplay_tuned", "reinforce")),
        "REINFORCE tuned replay off - A2C tuned": (("ablation_noreplay_tuned", "reinforce"),
                                                   ("tuned", "a2c")),
    }.items():
        if left not in cells or right not in cells:
            continue
        mean, low, high = difference(cells[left][0], cells[right][0], rng)
        differences[label] = (mean, low, high)
        print(f"  {label:<30}{mean:>+9.4f}  [{low:>+.4f}, {high:>+.4f}]")

    # THE A2C HILL-CLIMBING REPLAY EXTENSION, design section 12.12, runs of 1 and 2
    # January 2027. Computed from a generator OF ITS OWN, not the advancing one above.
    # That is deliberate and it is the only way to add a condition without moving every
    # interval already in the paper: the warning above records that appending a condition
    # to the cell loop shifted every difference below it on 22 December 2026, in the third
    # and fourth decimal, with no data changed. A second generator seeded the same way is
    # as reproducible as the first and keeps this script the single source of every
    # interval in the paper. Nothing printed above this block moves.
    extra = np.random.default_rng(BOOTSTRAP_SEED)
    replay_values, replay_ids = pick(runs, "addreplay_tuned", "a2c")
    if len(replay_values):
        cells[("addreplay_tuned", "a2c")] = (replay_values, replay_ids)
        mean, low, high = bootstrap(replay_values, extra)
        sd = replay_values.std(ddof=1)
        print("\nA2C GIVEN the hill-climbing replay (design 12.12), own generator:")
        print(f"  {'addreplay_tuned':<24}{ARM_LABEL['a2c']:<11}{len(replay_values):>3}  "
              f"{mean:>8.4f}{low:>9.4f}{high:>9.4f}{sd:>8.4f}")
        for label, (left, right) in {
            "replay added - not, A2C tuned": (("addreplay_tuned", "a2c"),
                                              ("tuned", "a2c")),
            "A2C tuned with replay - REINFORCE tuned": (("addreplay_tuned", "a2c"),
                                                        ("tuned", "reinforce")),
        }.items():
            if left not in cells or right not in cells:
                continue
            mean, low, high = difference(cells[left][0], cells[right][0], extra)
            differences[label] = (mean, low, high)
            print(f"  {label:<40}{mean:>+9.4f}  [{low:>+.4f}, {high:>+.4f}]")

    # The control claim is an equivalence claim, so it is tested as one: the whole
    # interval must lie inside the declared margin. An interval that merely contains
    # zero is absence of evidence. See design sections 2.1 and 2.2.
    margin = MARGIN[TASK]
    if margin is not None:
        print(f"\nEquivalence of the arms at the declared margin of {margin:.2f} "
              f"(design 2.1 and 2.2).")
        # Section 2's hypothesis states the JNK3 claim UNDER MATCHED TUNING. The
        # shipped-settings row below is therefore not the hypothesis test: it is a
        # description of the default condition, which is the reproduction and the
        # section 2.4 diagnostic. Only the tuned row tests the hypothesis, and it
        # appears once the tuned block has been run. Labelling them the same way
        # would turn a reproduction result into a hypothesis result.
        print("  Section 2's claim is the TUNED row. The shipped-settings row "
              "describes the\n  default condition and tests no hypothesis.")
        for condition, label in (("default", "shipped settings"),
                                 ("tuned", "matched tuning")):
            key = f"A2C - REINFORCE, {condition}"
            if key not in differences:
                print(f"  {label:<18}{'not run':>9}")
                continue
            mean, low, high = differences[key]
            passed = -margin <= low and high <= margin
            print(f"  {label:<18}{mean:>+9.4f} [{low:>+.4f}, {high:>+.4f}]  "
                  f"{'within' if passed else 'OUTSIDE'} "
                  f"-{margin:.2f} to +{margin:.2f}")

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
    fig, ax = plt.subplots(figsize=(3.5, 1.92))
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
    # The title must be true of what is actually drawn. With only the default
    # condition on the panel, a claim about matched tuning would assert a
    # comparison that this task has not yet run.
    # It must also be true of THIS task. The earlier single string, "Matched
    # tuning does not favour A2C", was drawn on both panels and named the wrong
    # cause: Section 9.1 shows the published advantage was already absent at the
    # shipped settings, before any tuning, because A2C did not reproduce. On JNK3
    # the tuned difference is nominally in A2C's favour and is not established,
    # so "does not favour A2C" was not true of that panel at all.
    # The objective is named in the title as well as the caption. A figure's title is read
    # out of its page, and neither claim below holds on both objectives, so a title that
    # names no objective would read as a finding of the study rather than of one task.
    TUNED_TITLE = {
        "albuterol": "Albuterol_similarity: A2C does not reproduce,\n"
                     "and matched tuning puts REINFORCE ahead",
        "jnk3": "JNK3: A2C does not reproduce, and matched\n"
                "tuning does not separate the arms",
    }
    if "tuned" in conditions:
        ax.set_title(TUNED_TITLE[TASK])
    else:
        ax.set_title(f"{TASK_LABEL[TASK]} at shipped settings, with the published values")
    ax.set_xlim(-0.45, len(conditions) - 0.20)
    ax.margins(y=0.14)
    # The two notes sit in a clear strip below the data. Without it the lower one
    # runs into the tuned A2C error bar at this figure height, which the figure
    # style rules count as text on data.
    low, high = ax.get_ylim()
    ax.set_ylim(low - 0.22 * (high - low), high)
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
    fig, ax = plt.subplots(figsize=(3.5, 2.15))
    drawn = False
    for arm in ("reinforce", "a2c"):
        trials = sorted({r["trial_id"] for r in runs
                         if r["condition"] == "tuning" and r["algorithm"] == arm
                         and r["trial_id"]})
        means, short, by_trial = [], [], {}
        for trial in trials:
            values, _ = pick(runs, "tuning", arm, trial)
            by_trial[trial] = values
            # A trial with a missing seed is not comparable with one that has both,
            # and plotting its single run beside the others would show a spread that
            # the protocol did not produce. The figure is withheld until the sweep is
            # whole, which is the same rule select_tuned_config.py applies.
            if len(values) == len(TUNING_SEEDS):
                means.append(values.mean())
            elif len(values):
                short.append(f"{trial} ({len(values)} of {len(TUNING_SEEDS)} seeds)")
        if short:
            print(f"  fig2 withheld for {ARM_LABEL[arm]}: incomplete trials "
                  f"{', '.join(short)}")
            plt.close(fig)
            return False
        if not means:
            continue
        drawn = True
        means.sort()
        # Lab 8 section 2.8 shows every seed behind the means, because a mean of two
        # runs can hide a configuration whose two seeds disagree. Each configuration's
        # own runs are drawn at its rank, from the same values the mean was taken
        # over. No random draw is made here, so no interval in this script moves.
        ranked = sorted(by_trial.values(), key=lambda v: v.mean())
        for rank, values in enumerate(ranked, start=1):
            ax.plot([rank] * len(values), values, linestyle="none", marker="o",
                    markersize=3, markerfacecolor="none",
                    markeredgecolor=ARM_COLOUR[arm], markeredgewidth=0.6,
                    alpha=0.7, zorder=2)
        ax.plot(range(1, len(means) + 1), means, marker=ARM_MARKER[arm],
                markersize=4, linewidth=1.2, color=ARM_COLOUR[arm],
                label=ARM_LABEL[arm])
        # Lab 8 section 2.8 marks the setting that was used on the sensitivity
        # figure. select_tuned_config.py takes the highest mean over the two tuning
        # seeds, so the selected configuration is the rightmost point by construction.
        ax.plot([len(means)], [means[-1]], marker="o", markersize=9,
                markerfacecolor="none", markeredgecolor=ARM_COLOUR[arm],
                markeredgewidth=1.0, zorder=5)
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
    ax.text(0.98, 0.32, "higher = better", transform=ax.transAxes, ha="right",
            va="top", color=META_GREY, fontsize=7)
    ax.text(0.98, 0.16, "ringed: the selected configuration",
            transform=ax.transAxes, ha="right", va="top", color=META_GREY,
            fontsize=7)
    ax.text(0.98, 0.24, "n = 2 tuning seeds per configuration",
            transform=ax.transAxes, ha="right", va="top", color=META_GREY,
            fontsize=7)
    # Lab 8 section 2.8 marks a seed that failed. A run that crashed carries no
    # score, so it cannot be drawn at a position on this axis without inventing
    # one; the count is stated instead, from the index and not from a figure.
    failed = sum(1 for r in load_all()
                 if r["condition"] == "tuning" and r["status"] != "complete")
    if failed:
        ax.text(0.98, 0.08, f"{failed} run(s) crashed and were repeated",
                transform=ax.transAxes, ha="right", va="top", color=META_GREY,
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
    # The title is a claim about the declared differences, so the figure is only
    # honest when at least one of them was actually run on this task. With the
    # default cells alone it would assert an ablation that does not exist.
    if not any(condition != "default" for _, (condition, _) in bars):
        return False
    if not bars:
        return False
    fig, ax = plt.subplots(figsize=(3.5, 2.15))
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
    global TASK, PUBLISHED
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default="albuterol",
                        choices=list(PUBLISHED_BY_TASK),
                        help="which task to report and plot (default: albuterol)")
    args = parser.parse_args()
    TASK = args.task
    PUBLISHED = PUBLISHED_BY_TASK[TASK]

    style()
    FIGURES.mkdir(exist_ok=True)
    runs = load()
    cells = report(runs)
    compute_report(load_all())

    # The Albuterol files keep their original names, because the paper and the
    # README already reference them. The second task's files carry its name.
    tag = "" if TASK == "albuterol" else f"_{TASK}"

    written = []
    if any(("default", a) in cells for a in ARM_LABEL):
        figure_headline(cells, FIGURES / f"fig1_headline{tag}.pdf")
        written.append(f"fig1_headline{tag}.pdf")
    if figure_sensitivity(cells, runs, FIGURES / f"fig2_sensitivity{tag}.pdf"):
        written.append(f"fig2_sensitivity{tag}.pdf")
    if figure_ablation(cells, FIGURES / f"fig3_ablation{tag}.pdf"):
        written.append(f"fig3_ablation{tag}.pdf")

    print("written to figures/: " + (", ".join(written) or "nothing"))
    print("Open each one and check it before it goes in the paper.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
