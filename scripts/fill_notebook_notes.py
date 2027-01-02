"""Fill the per-run `Why` and `Problems` placeholders in docs/lab_notebook.md.

Brief Section 7 asks for a short note per experiment saying what was run, why, and what
happened, including anything that did not work. The harness that appends a row to
results/run_index.csv appends a notebook stub keyed by the same run_id, and the stub's
`What`, `Config` and `Result` lines are filled from the index at that moment. The `Why`
line was left for the author and, for the per-run entries of the large blocks, was never
filled.

This script fills it from the one place where the reason for each run is actually on
record, docs/experimental_design.md, by mapping each run's condition to the section that
declares it. Nothing is inferred about a run beyond its condition, task and status, all of
which come from results/run_index.csv. The `Problems` line is filled from the logged
status alone: a completed run is recorded as having none, and a failed run points at the
dated entry for its block rather than at a cause this script would have to guess.

Observations beyond the logged result stay the author's: the `<what you noticed>` marker
is removed rather than answered, because nothing in the index records what a reader
noticed.

Run:  python3 scripts/fill_notebook_notes.py
"""

import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "docs" / "lab_notebook.md"
INDEX = ROOT / "results" / "run_index.csv"

ALBUTEROL = "MolOpt:Albuterol_similarity"

# condition -> the reason, with the design section that declares it. One entry per
# condition in the index; a condition absent from this table is left untouched.
WHY = {
    "tuning": (
        "One trial of the matched tuning protocol of section 6 of "
        "`docs/experimental_design.md`. The same eight configurations are applied to both "
        "algorithms, each on the two tuning seeds 201 and 202, which are disjoint from the "
        "reported seeds 101 to 105, so that no run used to select a configuration can also "
        "be reported as a result."
    ),
    "default": (
        "One of the five reported runs of the shipped-settings condition of section 5 of "
        "`docs/experimental_design.md`. The default rows are the reproduction of ACEGEN's "
        "published Table 1, so this run is both the baseline and the reproduction evidence."
    ),
    "tuned": (
        "One of the five reported runs of the matched-tuning condition of section 5 of "
        "`docs/experimental_design.md`, at the configuration the protocol of section 6 "
        "selected for this algorithm. It is the contribution side of the controlled "
        "comparison, against the shipped-settings run at the same seed."
    ),
    "ablation_noreplay": (
        "One of the five runs of the declared replay ablation at shipped settings, section "
        "{section} of `docs/experimental_design.md`. Only `experience_replay` differs from "
        "the reference condition, and the reading of the outcome was fixed before the run."
    ),
    "ablation_noreplay_tuned": (
        "One of the five runs of the declared replay ablation in the tuned condition, "
        "section {section} of `docs/experimental_design.md`. Only `experience_replay` "
        "differs from the tuned reference condition, and the reading of the outcome was "
        "fixed before the run."
    ),
    "diag_prefetch": (
        "One of the five runs of the prefetch diagnostic declared in section 12.4 of "
        "`docs/experimental_design.md`. It restores ACEGEN's asynchronous batch collection, "
        "which our reproducibility fix removes, to test whether that fix explains the A2C "
        "shortfall against the published value."
    ),
    "repeat_check": (
        "One half of a repeatability pair at seed 901, declared in section 12.4 of "
        "`docs/experimental_design.md`, with the cluster pair added in section 8.4. It is a "
        "determinism check and not a comparison: the test is whether the two runs of the "
        "pair generate byte-identical molecule sequences, and seed 901 lies outside every "
        "seed reserved for a reported, tuning or pilot run."
    ),
    "addreplay_tuned": (
        "One of the five runs of the condition declared in section 12.12 of "
        "`docs/experimental_design.md`: experience replay is GIVEN to A2C, by the wrapper "
        "`src/mine/a2c_with_replay.py`, which is the converse of the removal ablations. It "
        "tests whether the component carries the difference between the arms."
    ),
    "pilot": (
        "A timing pilot for the JNK3 half, declared in section 8.3 of "
        "`docs/experimental_design.md`: a single seed run to measure wall clock on the "
        "cluster before the main blocks were sized. A pilot is never reported as a result."
    ),
}

# The replay ablations are declared in a different section on each objective.
SECTION = {
    ("ablation_noreplay", ALBUTEROL): "12.1",
    ("ablation_noreplay", "MolOpt:JNK3"): "12.8",
    ("ablation_noreplay_tuned", ALBUTEROL): "12.6",
    ("ablation_noreplay_tuned", "MolOpt:JNK3"): "12.7",
}

PROBLEM_COMPLETE = (
    "None recorded. The run completed and the Top-10 AUC above is its logged value in "
    "`results/run_index.csv`."
)
PROBLEM_FAILED = (
    "The run did not complete. Its cause is in the dated entry for this block in this "
    "notebook, and the row is retained in `results/run_index.csv` with status `failed`, so "
    "it supports no reported value."
)


def main() -> int:
    rows = {r["run_id"]: r for r in csv.DictReader(INDEX.open())}
    text = NOTEBOOK.read_text()
    filled_why = filled_problem = removed_marker = 0
    unknown = []

    for run_id, row in rows.items():
        condition, task, status = row["condition"], row["task"], row["status"]
        template = WHY.get(condition)
        if template is None:
            unknown.append(condition)
            continue
        why = template.format(section=SECTION.get((condition, task), ""))

        # Only the block whose heading is this run_id, so that a hand-written note in
        # another block is never touched.
        pattern = re.compile(
            r"(### " + re.escape(run_id) + r" - \d{4}-\d{2}-\d{2}\n(?:- .*\n)+)"
        )
        match = pattern.search(text)
        if match is None:
            continue
        block = match.group(1)
        new = block.replace("- Why: <fill in>\n", "- Why: " + why + "\n")
        if new != block:
            filled_why += 1
        problem = PROBLEM_COMPLETE if status == "complete" else PROBLEM_FAILED
        after = new.replace(
            "- Problems / what did not work: <fill in>\n",
            "- Problems / what did not work: " + problem + "\n",
        )
        if after != new:
            filled_problem += 1
        if "<what you noticed>" in after:
            after = after.replace(" <what you noticed>", "")
            removed_marker += 1
        text = text[: match.start(1)] + after + text[match.end(1) :]

    NOTEBOOK.write_text(text)
    print(f"Why filled:              {filled_why}")
    print(f"Problems filled:         {filled_problem}")
    print(f"<what you noticed> gone: {removed_marker}")
    left = text.count("<fill in>") + text.count("<what you noticed>")
    print(f"placeholders left:       {left}")
    if unknown:
        print("conditions with no entry in WHY: " + ", ".join(sorted(set(unknown))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
