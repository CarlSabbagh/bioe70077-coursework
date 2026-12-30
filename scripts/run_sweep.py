#!/usr/bin/env python3
"""Run a block of experiments, one config at a time, and log every one.

Written by Claude (Anthropic) at my request. See AI_USE.md.

Nothing here runs ACEGEN itself. Each config is handed to src/mine/run_experiment.py,
which does the version checks, the logging and the metric, so a run started by this
script is logged exactly like one started by hand. A run already in
results/run_index.csv is skipped rather than repeated, so the sweep can be stopped and
resumed, which matters when a block takes hours.

    ~/Desktop/acegen-open/.venv/bin/python scripts/run_sweep.py --condition tuning \
        --algorithm reinforce --task albuterol

    python scripts/run_sweep.py --condition default --list   # show what would run

By default the sweep stops at the first failure, because a failure usually means every
later run fails the same way. --keep-going runs the rest; the failed run is still
logged, as the brief requires every run executed to be reported.
"""

import argparse
import csv
import subprocess
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "results" / "run_index.csv"
RUNNER = ROOT / "src" / "mine" / "run_experiment.py"


def already_run():
    """run_ids in the index, and those whose row is not a completed run.

    A run_id is skipped once it is in the index, so the index stays append-only and
    every run_id in it is unique. But a row that failed or was aborted is a hole, not
    a result, and a silent skip would hide it. Those run_ids are returned separately
    so the sweep can name them.
    """
    if not INDEX.exists():
        return set(), {}
    with INDEX.open(newline="") as f:
        rows = list(csv.DictReader(f))
    return (
        {row["run_id"] for row in rows},
        {row["run_id"]: row["status"] for row in rows if row["status"] != "complete"},
    )


def matching_configs(condition, algorithm, task):
    chosen = []
    for path in sorted(ROOT.glob("configs/**/*.yaml")):
        if path.name.startswith("TEMPLATE") or path.name == "draw_seed7.yaml":
            continue
        cfg = yaml.safe_load(path.read_text())
        if condition and cfg.get("condition") != condition:
            continue
        if algorithm and cfg.get("algorithm") != algorithm:
            continue
        if task and task.lower() not in cfg.get("task", "").lower():
            continue
        chosen.append((path, cfg))
    return chosen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--condition", help="default, tuning, tuned, ablation_noreplay, ablation_noreplay_tuned, addreplay_tuned, pilot")
    parser.add_argument("--algorithm", choices=["reinforce", "a2c"])
    parser.add_argument("--task", help="part of the task name, e.g. albuterol or JNK3")
    parser.add_argument("--list", action="store_true", help="show the runs and stop")
    parser.add_argument("--keep-going", action="store_true")
    args = parser.parse_args()

    chosen = matching_configs(args.condition, args.algorithm, args.task)
    if not chosen:
        sys.exit("no config matches those filters")
    done, not_complete = already_run()
    todo = [(p, c) for p, c in chosen if c["run_id"] not in done]

    print(f"{len(chosen)} configs match, {len(chosen) - len(todo)} already logged, "
          f"{len(todo)} to run")
    skipped_holes = [(c["run_id"], not_complete[c["run_id"]])
                     for _, c in chosen if c["run_id"] in not_complete]
    for run_id, status in skipped_holes:
        print(f"  !!! {run_id} is in the index with status {status} and is NOT rerun. "
              f"Remove its row by hand if it is to be run again.")
    for path, cfg in todo:
        print(f"  {cfg['run_id']:<42} {path.relative_to(ROOT)}")
    if args.list or not todo:
        return 0

    started = time.time()
    failures = []
    for number, (path, cfg) in enumerate(todo, start=1):
        elapsed = time.time() - started
        print(f"\n=== {number} of {len(todo)}: {cfg['run_id']} "
              f"({elapsed / 60:.0f} min elapsed) ===", flush=True)
        result = subprocess.run([sys.executable, str(RUNNER), str(path)])
        if result.returncode:
            failures.append(cfg["run_id"])
            print(f"!!! {cfg['run_id']} did not complete. If it reached the logging "
                  f"step it is in results/run_index.csv with its status; a crash "
                  f"before that step leaves no row. Check the index either way.")
            if not args.keep_going:
                print("Stopping. Use --keep-going to run the rest anyway.")
                break

    attempted = number if todo else 0
    print(f"\n{attempted - len(failures)} of {len(todo)} completed in "
          f"{(time.time() - started) / 60:.0f} minutes "
          f"({attempted} attempted, {len(todo) - attempted} never started)")
    if failures:
        print("did not complete: " + ", ".join(failures))
        print("Every one of them is in results/run_index.csv and needs a notebook entry.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
