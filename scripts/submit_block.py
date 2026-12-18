"""Submit one PBS job per matching config, on Imperial's CX3 cluster.

The cluster counterpart of scripts/run_sweep.py. run_sweep.py runs configs one after
another inside a single process, which suits a laptop. On the cluster each run is its own
job, so the queue can run them in parallel and one failure cannot take a whole block
down with it.

    python scripts/submit_block.py --condition default --task JNK3 --list
    python scripts/submit_block.py --condition default --task JNK3

Every job still goes through src/mine/run_experiment.py by way of hpc/run_config.pbs, so
the run index, the raw results, the version and hardware records and the lab notebook
stub are identical to a laptop run. Nothing about the logging changes because the
machine changed.

This script submits. It computes nothing, logs nothing and reports no number. The
filtering and the already-logged check are imported from run_sweep.py rather than
copied, so the two cannot drift apart.
"""

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PBS = ROOT / "hpc" / "run_config.pbs"


def load_run_sweep():
    """Import run_sweep.py as a module, so its filtering is reused and not duplicated."""
    spec = importlib.util.spec_from_file_location(
        "run_sweep", ROOT / "scripts" / "run_sweep.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--condition",
                        help="default, tuning, tuned, ablation_noreplay, pilot")
    parser.add_argument("--algorithm", choices=["reinforce", "a2c"])
    parser.add_argument("--task", help="part of the task name, e.g. albuterol or JNK3")
    parser.add_argument("--list", action="store_true",
                        help="show what would be submitted and stop")
    parser.add_argument("--max", type=int,
                        help="submit at most this many jobs, for a first batch")
    args = parser.parse_args()

    if not PBS.is_file():
        sys.exit(f"no {PBS.relative_to(ROOT)}; this script only runs on the cluster")

    sweep = load_run_sweep()
    chosen = sweep.matching_configs(args.condition, args.algorithm, args.task)
    if not chosen:
        sys.exit("no config matches those filters")

    done, not_complete = sweep.already_run()
    todo = [(p, c) for p, c in chosen if c["run_id"] not in done]

    print(f"{len(chosen)} configs match, {len(chosen) - len(todo)} already logged, "
          f"{len(todo)} to submit")

    # A run_id in the index that did not complete is a hole, not a result. It is never
    # resubmitted silently, because a silent skip would hide a failed run that the brief
    # requires to be reported.
    for _, cfg in chosen:
        status = not_complete.get(cfg["run_id"])
        if status:
            print(f"  !!! {cfg['run_id']} is in the index with status {status} and is "
                  f"NOT resubmitted. Remove its row by hand if it is to be run again.")

    if args.max is not None:
        todo = todo[:args.max]
        print(f"  submitting the first {len(todo)} of them")

    for path, cfg in todo:
        print(f"  {cfg['run_id']:<42} {path.relative_to(ROOT)}")

    if args.list or not todo:
        return 0

    submitted = []
    for path, cfg in todo:
        result = subprocess.run(
            ["qsub", "-v", f"CONFIG={path.relative_to(ROOT)}", str(PBS.relative_to(ROOT))],
            cwd=ROOT, capture_output=True, text=True,
        )
        if result.returncode != 0:
            print(f"qsub refused {cfg['run_id']}: {result.stderr.strip()}",
                  file=sys.stderr)
            print(f"{len(submitted)} of {len(todo)} submitted before the refusal",
                  file=sys.stderr)
            return 1
        job = result.stdout.strip()
        submitted.append(job)
        print(f"  {job}  {cfg['run_id']}")

    print(f"{len(submitted)} job(s) submitted. Watch them with: qstat -u $USER")
    print("A submitted job is not a completed run. Check results/run_index.csv, and "
          "remember scripts/verify.py is the test of whether the block is sound.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
