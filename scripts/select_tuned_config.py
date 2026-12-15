#!/usr/bin/env python3
"""Pick the winning tuning configuration for one arm and write its five main configs.

Written by Claude (Anthropic) at my request. See AI_USE.md.

Selection rule, fixed in docs/experimental_design.md section 6 before any trial was run:
each of the eight configurations is run at tuning seeds 201 and 202, and the winner is
the one with the highest mean Top-10 AUC over those two. The tuning seeds are disjoint
from the reported seeds 101 to 105, so the configuration is not chosen on the runs that
are then reported.

    python scripts/select_tuned_config.py --algorithm reinforce --task albuterol
    python scripts/select_tuned_config.py --algorithm reinforce --task albuterol --write

Without --write it only reports. With --write it generates the five tuned main configs.
It refuses to choose while any trial is missing or incomplete, because a winner picked
from a partial sweep is a winner picked from an unequal budget.

It also prints the spread across the eight configurations, which section 6 requires to
be reported: if a parameter never moves the score, that is a finding about the benchmark
and it belongs in the paper rather than in a drawer.
"""

import argparse
import csv
import statistics
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_configs as mc  # noqa: E402  the generator holds the shipped settings


def trials_from_index(algorithm, task_name):
    rows = []
    with (ROOT / "results" / "run_index.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            if (row["condition"] == "tuning" and row["algorithm"] == algorithm
                    and row["task"] == task_name):
                rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--algorithm", required=True, choices=["reinforce", "a2c"])
    parser.add_argument("--task", required=True, choices=list(mc.TASKS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    task_name = mc.TASKS[args.task]
    rows = trials_from_index(args.algorithm, task_name)
    points = {p["trial_id"]: p
              for p in yaml.safe_load(mc.DRAW.read_text())["configurations"]}

    scores = {}
    for trial_id in points:
        mine = [r for r in rows if r["trial_id"] == trial_id]
        values = [float(r["metric_value"]) for r in mine
                  if r["status"] == "complete" and r["metric_value"]]
        if len(values) != len(mc.TUNING_SEEDS):
            sys.exit(
                f"{trial_id}: {len(values)} of {len(mc.TUNING_SEEDS)} seeds complete. "
                "Finish the sweep first: a winner chosen from a partial sweep is a "
                "winner chosen under an unequal budget."
            )
        scores[trial_id] = values

    print(f"{args.algorithm} on {task_name}, mean Top-10 AUC over seeds "
          f"{mc.TUNING_SEEDS}:\n")
    print(f"{'trial':<7}{'lr':>10}{'eps':>10}{'wd':>10}{'envs':>6}{'mean':>9}{'spread':>9}")
    for trial_id, values in scores.items():
        p = points[trial_id]
        print(f"{trial_id:<7}{p['lr']:>10.3g}{p['eps']:>10.3g}{p['weight_decay']:>10.3g}"
              f"{p['num_envs']:>6}{statistics.mean(values):>9.4f}"
              f"{max(values) - min(values):>9.4f}")

    means = {t: statistics.mean(v) for t, v in scores.items()}
    winner = max(means, key=means.get)
    span = max(means.values()) - min(means.values())
    print(f"\nwinner: {winner}, mean {means[winner]:.4f}")
    print(f"spread across the eight configurations: {span:.4f}")
    if span < 0.01:
        print("That spread is small. Report it: on this task the shared parameters "
              "barely move the score, which bears on whether the gap could close.")
    print("Report which parameter the variation tracks, as section 6 requires.")

    if not args.write:
        print("\nNothing written. Add --write to generate the five tuned configs.")
        return 0

    overrides = {k: points[winner][k] for k in mc.TUNED}
    for seed in mc.REPORTED_SEEDS:
        run_id = f"{args.algorithm}_{args.task}_tuned_s{seed}"
        text = mc.config_text(
            comment=[
                f"Main condition: {args.algorithm} on {task_name}, tuned.",
                "",
                f"Configuration {winner} of the eight in configs/tuning/draw_seed7.yaml, chosen",
                f"for the highest mean Top-10 AUC over tuning seeds {mc.TUNING_SEEDS}, which are",
                f"disjoint from these reported seeds. Written by scripts/select_tuned_config.py",
                "from the logged trials, not by hand.",
            ],
            run_id=run_id, condition="tuned", algorithm=args.algorithm, task=args.task,
            trial_id=winner,
            acegen=mc.acegen_block(args.algorithm, args.task, seed, overrides),
            budget=mc.tuning_budget(points[winner]),
        )
        path = ROOT / "configs" / f"{run_id}.yaml"
        if path.exists():
            print(f"{path.name} already exists and was left alone")
            continue
        path.write_text(text)
        print(f"wrote configs/{path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
