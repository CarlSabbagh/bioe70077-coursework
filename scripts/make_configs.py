#!/usr/bin/env python3
"""Generate the config files for the tuning sweep, the ablation and the JNK3 pilots.

Written by Claude (Anthropic) at my request. See AI_USE.md.

Every experiment in this study is defined by a committed config file, one file per run,
as CLAUDE.md requires. Writing sixty-odd of them by hand invites a typo that silently
breaks the matched budget, so they are generated from the protocol in
docs/experimental_design.md section 6 and committed.

The eight tuning configurations are drawn ONCE, with sampler seed 7, and written to
configs/tuning/draw_seed7.yaml. Every later run reads that file instead of drawing
again, so the draw survives a change of Python or of this script. Delete the file and
the next run of this script redraws it; do not do that after a trial has been run.

    python scripts/make_configs.py            # write any file that is missing
    python scripts/make_configs.py --force    # rewrite them all (not after a run)

The same eight configurations are applied to both algorithms and both tasks. That is a
stronger match than an equal count of trials: the arms search identical points.
"""

import argparse
import math
import random
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIGS = ROOT / "configs"
DRAW = CONFIGS / "tuning" / "draw_seed7.yaml"

SAMPLER = "stratified random search (Latin hypercube)"
SAMPLER_SEED = 7
TRIALS = 8
TUNED = ["lr", "eps", "weight_decay", "num_envs"]  # the keys present in BOTH configs
TUNING_SEEDS = [201, 202]        # disjoint from the reported seeds 101 to 105
REPORTED_SEEDS = [101, 102, 103, 104, 105]
BUDGET = 10_000
TASKS = {"albuterol": "MolOpt:Albuterol_similarity", "jnk3": "MolOpt:JNK3"}

# Tuning run_ids that were executed, failed, and are reported as failed. Each keeps its
# config file, because every row in results/run_index.csv must be defined by a committed
# config and a failed run is reported rather than removed. The value is the suffix of the
# retry's run_id. The retry is the same trial at the same seed under a new id, so the
# matched budget in section 6 is unchanged: each configuration still contributes one
# completed run per tuning seed.
#
# All four failed on 19 December 2026 on CX3 for the same reason, which is a race in
# MolScore and not in anything this study wrote. MolScore picks its scoring server's port
# with `port = 8000; while self._check_port(port): port += 1`, and `_check_port` reports a
# port busy only once something is listening on it. Two jobs that start on one compute
# node before either server is up therefore choose the same port. One binds it, the
# other's server dies, and the loser's own readiness check still passes because the
# winner is answering there. The loser then scores through a server it does not own and
# loses it the moment the winner exits. See docs/lab_notebook.md and docs/hpc.md.
SPENT_TUNING = {
    "a2c_jnk3_tune_t07_s201": "b",
    "reinforce_jnk3_tune_t06_s201": "b",
    "reinforce_jnk3_tune_t07_s202": "b",
    "reinforce_jnk3_tune_t08_s202": "b",
}

PROVENANCE = {
    "acegen_commit": "1d3fb4196252dc3ef9042ee73ac58c7c600a36b5",
    "repo_commit": "",
    "hardware": "",
    "torch": "2.11.0",
    "torchrl": "0.11.1",
    "tensordict": "0.11.0",
    "rdkit": "2026.9.1",
    "python": "3.11.15",
    "acegen_version": "1.1",
}

# ACEGEN's shipped settings at the commit above, for the keys each script accepts.
# run_experiment.py refuses any key the shipped config does not have, and records every
# value that differs, so these dictionaries must stay faithful.
SHIPPED = {
    "reinforce": {
        "num_envs": 128, "lr": 0.0001, "eps": 1.0e-08, "weight_decay": 0.0,
        "experience_replay": True, "replay_buffer_size": 100, "replay_batch_size": 10,
    },
    "a2c": {
        "num_envs": 16, "lr": 0.0001, "eps": 1.0e-06, "weight_decay": 0.0,
        "shared_nets": False, "gamma": 0.999, "lmbda": 0.99, "critic_coef": 0.5,
        "entropy_coef": 0.05, "kl_coef": 0.001, "mini_batch_size": 16,
        "max_grad_norm": 0.5,
    },
}


def log_strata(rng, low, high, n):
    """One value from each of n equal bands of a log range, in a random order.

    Plain random search wastes a small budget: with eight points in four dimensions it
    can leave a whole decade of the learning rate unvisited, and then a flat result says
    nothing about the parameter. Stratifying guarantees one point per band. The draw is
    still made once, from sampler seed 7, and is still identical for both algorithms.
    """
    lo, hi = math.log10(low), math.log10(high)
    values = [10 ** rng.uniform(lo + i * (hi - lo) / n, lo + (i + 1) * (hi - lo) / n)
              for i in range(n)]
    rng.shuffle(values)
    return values


def draw_configurations():
    """The eight points of the shared tuning space. Drawn once, then read from file.

    A Latin hypercube: each parameter is stratified over its own range and the strata
    are then paired at random, so every band of every parameter appears exactly once.
    """
    rng = random.Random(SAMPLER_SEED)
    lrs = log_strata(rng, 1e-5, 1e-3, TRIALS)
    epss = log_strata(rng, 1e-8, 1e-6, TRIALS)
    # weight_decay is 0 in both shipped configs, so zero keeps half the places in the
    # space and the other half are stratified over the range.
    decays = [0.0] * (TRIALS // 2) + log_strata(rng, 1e-7, 1e-4, TRIALS // 2)
    rng.shuffle(decays)
    envs = [16, 32, 64, 128] * (TRIALS // 4)
    rng.shuffle(envs)
    return [
        {
            "trial_id": f"t{trial + 1:02d}",
            "lr": float(f"{lrs[trial]:.3g}"),
            "eps": float(f"{epss[trial]:.3g}"),
            "weight_decay": float(f"{decays[trial]:.3g}"),
            "num_envs": envs[trial],
        }
        for trial in range(TRIALS)
    ]


def acegen_block(algorithm, task, seed, overrides=None):
    settings = {"seed": seed, "total_smiles": BUDGET, "molscore_mode": "single",
                "molscore_task": TASKS[task], "model": "gru"}
    settings.update(SHIPPED[algorithm])
    settings.update(overrides or {})
    if algorithm == "a2c":
        # ACEGEN ships A2C with mini_batch_size equal to num_envs, so each collected
        # batch produces exactly one update. mini_batch_size is not in the shared
        # tuning space, so it is DERIVED rather than tuned: it tracks num_envs to keep
        # the shipped one-update-per-batch structure at every num_envs. Leaving it at
        # 16 while num_envs rises would silently add mini-batching, which is a second
        # change. Declared in docs/experimental_design.md section 6.
        settings["mini_batch_size"] = settings["num_envs"]
    return settings


def write(path, text, force):
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return True


def header(lines):
    return "".join(f"# {line}\n" if line else "#\n" for line in lines)


def config_text(comment, run_id, condition, algorithm, task, acegen, budget,
                trial_id=None, extra=None):
    body = {"run_id": run_id, "condition": condition, "algorithm": algorithm,
            "task": TASKS[task]}
    if trial_id:
        body["trial_id"] = trial_id
    body.update(extra or {})
    return (
        header(comment)
        + "\n"
        + yaml.safe_dump(body, sort_keys=False)
        + "\n# --- ACEGEN passthrough ---\n"
        + yaml.safe_dump({"acegen": acegen}, sort_keys=False)
        + "\n# --- matched budget declaration ---\n"
        + yaml.safe_dump({"budget": budget}, sort_keys=False)
        + "\n# --- provenance ---\n"
        + yaml.safe_dump({"provenance": PROVENANCE}, sort_keys=False)
    )


def tuning_budget(point):
    return {"total_smiles": BUDGET, "tuning_trials": TRIALS,
            "tuned_hyperparameters": len(TUNED), "per_trial_budget": BUDGET,
            "sampler": f"{SAMPLER}, draw recorded in {DRAW.relative_to(ROOT)}",
            "sampler_seed": SAMPLER_SEED}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    if not DRAW.exists() or args.force:
        points = draw_configurations()
        DRAW.write_text(
            header([
                "The eight configurations of the shared tuning space, drawn once with",
                f"sampler seed {SAMPLER_SEED} by scripts/make_configs.py. The SAME eight are applied",
                "to both algorithms and both tasks. Read, never redrawn: this file is the",
                "record of the draw. Do not edit or delete it once a trial has been run.",
            ]) + "\n" + yaml.safe_dump({"sampler": SAMPLER, "sampler_seed": SAMPLER_SEED,
                                       "tuned": TUNED, "configurations": points},
                                      sort_keys=False)
        )
        print(f"drew {TRIALS} configurations -> {DRAW.relative_to(ROOT)}")
    points = yaml.safe_load(DRAW.read_text())["configurations"]
    if len(points) != TRIALS:
        sys.exit(f"{DRAW} holds {len(points)} configurations, expected {TRIALS}")

    written = 0

    # 1. The tuning sweep: 2 algorithms x 2 tasks x 8 trials x 2 seeds = 64 runs.
    for algorithm in ("reinforce", "a2c"):
        for task in TASKS:
            for point in points:
                overrides = {k: point[k] for k in TUNED}
                for seed in TUNING_SEEDS:
                    base_id = f"{algorithm}_{task}_tune_{point['trial_id']}_s{seed}"
                    ids = [base_id]
                    if base_id in SPENT_TUNING:
                        ids.append(base_id + SPENT_TUNING[base_id])
                    for run_id in ids:
                        path = CONFIGS / "tuning" / f"{run_id}.yaml"
                        retry = run_id != base_id
                        text = config_text(
                            comment=[
                                f"Tuning trial {point['trial_id']} of {TRIALS}, {algorithm} on {TASKS[task]}.",
                                "",
                                "One of the eight configurations in configs/tuning/draw_seed7.yaml, the",
                                "same eight for both algorithms and both tasks. Each trial is run at",
                                f"seeds {TUNING_SEEDS[0]} and {TUNING_SEEDS[1]} and selected on their mean. These seeds are",
                                f"disjoint from the reported seeds {REPORTED_SEEDS[0]} to {REPORTED_SEEDS[-1]}: selecting a",
                                "configuration on the seeds that are then reported would be a selection",
                                "confound. A tuning trial is NOT a result and is never reported as one.",
                            ] + ([
                                "",
                                f"RETRY of {base_id}, which was executed, lost its MolScore scoring",
                                "server mid-run and is reported with status failed. Same trial, same",
                                "seed, same settings, new run_id. See SPENT_TUNING in",
                                "scripts/make_configs.py for the cause.",
                            ] if retry else []),
                            run_id=run_id, condition="tuning", algorithm=algorithm,
                            task=task, trial_id=point["trial_id"],
                            acegen=acegen_block(algorithm, task, seed, overrides),
                            budget=tuning_budget(point),
                        )
                        written += write(path, text, args.force)

    # 2. The default condition: ACEGEN as shipped, 2 algorithms x 2 tasks x 5 seeds.
    #    These twenty runs ARE the reproduction of ACEGEN Table 1: see
    #    docs/reproduction_target.md. They are not run twice.
    for algorithm in ("reinforce", "a2c"):
        for task in TASKS:
            for seed in REPORTED_SEEDS:
                run_id = f"{algorithm}_{task}_default_s{seed}"
                text = config_text(
                    comment=[
                        f"Main condition: {algorithm} on {TASKS[task]} at ACEGEN's shipped settings.",
                        "",
                        "Every value except the seed equals ACEGEN's own config_denovo.yaml at the",
                        "commit below; run_experiment.py records any difference in the run's folder.",
                        "",
                        "These twenty default runs are also the reproduction of ACEGEN Table 1. A cell",
                        "counts as reproduced when the published mean falls inside the 95 per cent",
                        "bootstrap interval of the five seeds. See docs/reproduction_target.md.",
                    ],
                    run_id=run_id, condition="default", algorithm=algorithm, task=task,
                    acegen=acegen_block(algorithm, task, seed),
                    budget={"total_smiles": BUDGET, "tuning_trials": None,
                            "tuned_hyperparameters": None, "per_trial_budget": None,
                            "sampler": "", "sampler_seed": None},
                )
                written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 3. The declared ablation: REINFORCE at default settings with replay off.
    # Extended 25 December 2026 to JNK3, declared in section 12.8. With both tasks present
    # the confound is measured at BOTH step sizes on BOTH objectives, which is what lets
    # the scaling argument of section 12.6 be tested twice rather than asserted from one.
    for task, section in (("albuterol", "12.1"), ("jnk3", "12.8")):
      for seed in REPORTED_SEEDS:
        run_id = f"reinforce_{task}_ablation_noreplay_s{seed}"
        text = config_text(
            comment=[
                "Declared ablation, NOT a main condition and never in the headline table.",
                "",
                "ACEGEN's REINFORCE ships with experience replay and its A2C has none, a",
                "difference that cannot be matched: a2c.py has no replay branch, and adding",
                "one would mean writing a new algorithm. Both arms therefore run as shipped",
                "and the difference is declared. This ablation measures its size instead of",
                "speculating: everything equals default REINFORCE except experience_replay,",
                f"so exactly one thing changes. See docs/experimental_design.md section {section}.",
            ],
            run_id=run_id, condition="ablation_noreplay", algorithm="reinforce",
            task=task,
            acegen=acegen_block("reinforce", task, seed,
                                {"experience_replay": False}),
            budget={"total_smiles": BUDGET, "tuning_trials": None,
                    "tuned_hyperparameters": None, "per_trial_budget": None,
                    "sampler": "", "sampler_seed": None},
        )
        written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 3b. The same ablation at the TUNED settings. Declared in section 12.6, added
    # 22 December 2026. The default-settings ablation above measures the replay
    # confound at the shipped learning rate of 1e-4. The headline comparison of the
    # study is in the TUNED condition, where the selected learning rate is 7.53e-4 and
    # the behavioural evidence of section 9.6 attributes the lead to scaffold collapse,
    # which is the replay mechanism itself. Measuring the confound only at the settings
    # where it is weak leaves the headline untested.
    #
    # Each config is DERIVED from the tuned config it ablates, read from disk, so that
    # it cannot drift from it: exactly one key differs.
    # Extended 24 December 2026 to JNK3, declared in section 12.7. The ablation is now
    # symmetric across the contrasting pair, which is what the design is built on.
    for task, section in (("albuterol", "12.6"), ("jnk3", "12.7")):
        for seed in REPORTED_SEEDS:
            source = CONFIGS / f"reinforce_{task}_tuned_s{seed}.yaml"
            if not source.is_file():
                print(f"  skipped tuned ablation {task} s{seed}: {source.name} does not exist yet")
                continue
            tuned = yaml.safe_load(source.read_text())
            if tuned["acegen"].get("experience_replay") is not True:
                sys.exit(f"{source.name} does not have replay on; the ablation would be empty")
            run_id = f"reinforce_{task}_ablation_noreplay_tuned_s{seed}"
            acegen = dict(tuned["acegen"])
            acegen["experience_replay"] = False
            text = config_text(
                comment=[
                    "Declared ablation, NOT a main condition and never in the headline table.",
                    "",
                    "Everything equals the TUNED REINFORCE condition except experience_replay,",
                    f"derived from {source.name} so exactly one key differs. The budget is the",
                    "same 10,000 scored molecules and the same selected configuration t07, so no",
                    "matched budget is altered and no hyperparameter is re-selected.",
                    "",
                    "The question, and the reading of every outcome, are fixed in advance in",
                    f"section {section} of docs/experimental_design.md, committed before these runs.",
                ],
                run_id=run_id, condition="ablation_noreplay_tuned", algorithm="reinforce",
                task=task, trial_id=tuned.get("trial_id"),
                acegen=acegen, budget=dict(tuned["budget"]),
            )
            written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 4. The two JNK3 timing pilots, which fill the last MISSING values in section 8.
    for algorithm in ("reinforce", "a2c"):
        run_id = f"{algorithm}_jnk3_pilot_s900"
        text = config_text(
            comment=[
                f"Pilot: one {algorithm} run on JNK3 at ACEGEN's shipped settings, to measure",
                "wall-clock time on the HPC. NOT a main result and NOT a tuning trial.",
                "",
                "Section 8 of the experimental design cannot be completed without this: JNK3",
                "adds oracle scoring time that Albuterol does not, so the Albuterol rates of",
                "175 s (REINFORCE) and 822 s (A2C) must not be assumed to transfer.",
                "",
                "Seed 900 is deliberate. It stays outside the seeds kept for the main runs",
                "(101 to 105), so a pilot cannot be mistaken for, or reused as, one of them.",
            ],
            run_id=run_id, condition="pilot", algorithm=algorithm, task="jnk3",
            acegen=acegen_block(algorithm, "jnk3", 900),
            budget={"total_smiles": BUDGET, "tuning_trials": None,
                    "tuned_hyperparameters": None, "per_trial_budget": None,
                    "sampler": "", "sampler_seed": None},
        )
        written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 5. The declared diagnostic: A2C at default settings with ACEGEN's own prefetching
    #    left on. Tests whether the first-batch deviation explains the A2C shortfall.
    for seed in REPORTED_SEEDS:
        run_id = f"a2c_albuterol_diag_prefetch_s{seed}"
        text = config_text(
            comment=[
                "Declared DIAGNOSTIC, not a main condition and never in the headline table.",
                "",
                "Our A2C default five-seed mean is 0.6863 against ACEGEN's published 0.82, a",
                "shortfall of 0.134 that is systematic rather than noisy. The leading candidate",
                "is our own reproducibility fix: ACEGEN builds A2C's buffer with prefetch=4, so",
                "its published version trains TWICE on the first batch of molecules, and ours,",
                "with prefetching off, trains on it once. This condition changes exactly that",
                "one thing back and measures what it is worth.",
                "",
                "These runs are NOT repeatable from their seed. Prefetching is the reason the",
                "seed does not fix the run, which is why it is off everywhere else. That is a",
                "property of the thing being measured, not a fault in the measurement, and it",
                "is why this condition is reported as a diagnostic with its own spread.",
                "See docs/experimental_design.md section 12.4.",
            ],
            run_id=run_id, condition="diag_prefetch", algorithm="a2c", task="albuterol",
            acegen=acegen_block("a2c", "albuterol", seed),
            budget={"total_smiles": BUDGET, "tuning_trials": None,
                    "tuned_hyperparameters": None, "per_trial_budget": None,
                    "sampler": "", "sampler_seed": None},
            extra={"prefetch": "shipped"},
        )
        written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 6. The repeatability check. Section 12.4 says repeatability is reported as a
    #    check, same seed and same molecules, and nothing in the run index evidences it.
    #    Each pair is the SAME seed run twice under two run_ids.
    REPEAT_SEED = 901  # outside the reported (101-105), tuning (201-202) and pilot (900)
    repeat_pairs = [
        ("reinforce", "off", "the seed is applied at all, which ACEGEN's reinforce.py "
                             "does not do"),
        ("a2c", "off", "prefetching is off, which is how every main run was made"),
        ("a2c", "shipped", "prefetching is on, the negative control: these two runs are "
                           "expected to DIFFER"),
    ]
    # On 17 December a2c_albuterol_repeat1_s901 failed before it generated a molecule
    # (ModuleNotFoundError: no module named 'acegen'; see docs/lab_notebook.md). The
    # failed run stays in the index, as Section 7 requires every executed run to, so its
    # run_id is spent and the retry needs a new one. The suffix records that, rather
    # than quietly overwriting a logged failure.
    SPENT = {"a2c_albuterol_repeat1_s901": "b"}
    for algorithm, prefetch, what in repeat_pairs:
        for repeat in (1, 2):
            tag = "repeat" if prefetch == "off" else "repeatprefetch"
            run_id = f"{algorithm}_albuterol_{tag}{repeat}_s{REPEAT_SEED}"
            # The spent run_id keeps its config file, because every run in the index
            # must be defined by a config and the failed run is reported, not removed.
            # The retry is a second file alongside it.
            ids = [run_id]
            if run_id in SPENT:
                ids.append(f"{algorithm}_albuterol_{tag}{repeat}{SPENT[run_id]}"
                           f"_s{REPEAT_SEED}")
            for run_id in ids:
                text = config_text(
                    comment=[
                        "Repeatability CHECK, not a result and never in any score table.",
                        "",
                        f"One of a pair of {algorithm} runs at the same seed ({REPEAT_SEED}), run",
                        f"under two run_ids. The pair demonstrates that {what}.",
                        "",
                        "The two runs of a pair are compared molecule by molecule with",
                        "scripts/check_repeatability.py. A score difference between them is NOT",
                        "the measurement: identical molecule sequences are. Comparing scores",
                        "would be comparing two draws from the same distribution and would buy",
                        "nothing. See docs/experimental_design.md section 12.4.",
                        "",
                        f"Seed {REPEAT_SEED} is outside the reported seeds (101 to 105), the",
                        "tuning seeds (201 and 202) and the pilot seed (900), so a check run",
                        "cannot be mistaken for, or reused as, any of them.",
                    ],
                    run_id=run_id, condition="repeat_check", algorithm=algorithm,
                    task="albuterol",
                    acegen=acegen_block(algorithm, "albuterol", REPEAT_SEED),
                    budget={"total_smiles": BUDGET, "tuning_trials": None,
                            "tuned_hyperparameters": None, "per_trial_budget": None,
                            "sampler": "", "sampler_seed": None},
                    extra={"prefetch": prefetch} if algorithm == "a2c" else None,
                )
                written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 7. The repeatability check ON THE CLUSTER. Section 8.2 of the experimental design
    #    names this as the fourth and last step of the JNK3 gate: Section 9.5's
    #    repeatability claim was established on the Mac and does not transfer to another
    #    machine. It was the one declared run of the whole study with no logged run_id,
    #    found by auditing the index against the design on 21 December 2026.
    #
    #    Section 8.2 asks for "a same-seed pair". Both arms are run here rather than one,
    #    because the hypothesis test on JNK3 rests on both arms and a REINFORCE-only pair
    #    would leave the A2C half of that test unevidenced on this machine. Four runs, all
    #    outside every score table, so no matched budget changes.
    for algorithm in ("reinforce", "a2c"):
        for repeat in (1, 2):
            run_id = f"{algorithm}_jnk3_repeat{repeat}_s{REPEAT_SEED}"
            text = config_text(
                comment=[
                    "Repeatability CHECK on the cluster, not a result and never in any",
                    "score table.",
                    "",
                    f"One of a pair of {algorithm} runs at the same seed ({REPEAT_SEED}) on",
                    "JNK3, run under two run_ids. Section 9.5 of the paper establishes",
                    "repeatability from the recorded seed on the Apple M4 only. Every JNK3",
                    "run was executed on Imperial's CX3 cluster, a different machine with a",
                    "different processor, so that claim does not cover the JNK3 half of the",
                    "study. This pair supplies the evidence that it does.",
                    "",
                    "The two runs of a pair are compared molecule by molecule with",
                    "scripts/check_repeatability.py. A score difference between them is NOT",
                    "the measurement: identical molecule sequences are.",
                    "",
                    "READING FIXED BEFORE THE RUNS. If the two sequences agree at every",
                    "position, the Section 9.5 claim extends to the cluster and the paper",
                    "says so. If they do not, the claim stays restricted to the Mac, the",
                    "JNK3 runs are reported as not demonstrated to be repeatable from their",
                    "seed, and the disagreement is reported with the position at which it",
                    "first appears. Neither outcome changes a score, because no score in any",
                    "table comes from this condition.",
                    "",
                    "The two runs are submitted as a serial chain, so that neither starts a",
                    "MolScore server while the other is starting one. See Section 7.7 of the",
                    "paper for why that matters and docs/hpc.md for the rule.",
                ],
                run_id=run_id, condition="repeat_check", algorithm=algorithm,
                task="jnk3",
                acegen=acegen_block(algorithm, "jnk3", REPEAT_SEED),
                budget={"total_smiles": BUDGET, "tuning_trials": None,
                        "tuned_hyperparameters": None, "per_trial_budget": None,
                        "sampler": "", "sampler_seed": None},
                extra={"prefetch": "off"} if algorithm == "a2c" else None,
            )
            written += write(CONFIGS / f"{run_id}.yaml", text, args.force)

    # 6 repeatability configs plus one for each spent run_id, which keeps its file
    total = (64 + len(SPENT_TUNING) + 20 + 2 * len(REPORTED_SEEDS) + 2 + 6 + 4
             + len(SPENT))
    print(f"{written} config files written, {total - written} already present and left alone")
    return 0


if __name__ == "__main__":
    sys.exit(main())
