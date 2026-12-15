# BIOE70077 Coursework: standing rules for this repository

## What this project is

Research-paper coursework for Reinforcement Learning for Bioengineers (BIOE70077),
Imperial College London. 75% of the module. Due 11 January 2027.
Five criteria at 20 marks each. A missing mandatory item drops its whole criterion to
the lowest band.

Source paper: Bou et al., "ACEGEN: Reinforcement Learning of Generative Chemical
Agents for Drug Discovery", Journal of Chemical Information and Modeling, 2024.
Repository: https://github.com/Acellera/acegen-open  (MIT licence)
Commit built from: 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5

RECORDING THAT HASH IS MANDATORY. Criterion 2's mandatory item is the source paper and
repository cited with the version started from. "main as of a date" is not a version.

## The coursework task

The module teaches two remedies for REINFORCE: a learned state-dependent baseline
(A2C, Week 7) and a limited policy update (PPO, Week 9). ACEGEN's published MolOpt
totals put both ahead of REINFORCE at default settings: 13.67, 14.27, 14.65. The
question is whether those gaps survive equal tuning effort, or are artefacts of the
settings each method shipped with.

ARMS: REINFORCE and A2C. PPO third only if measured run time allows.
  Before using PPO, check whether ACEGEN's PPO config is actually PPOD. Its
  experience_replay flag carries the comment "If True, the algorithm is PPO+D", and
  PPO and PPOD are separate published rows (14.65 and 15.80). Record what you find.
  ANSWERED 15 Dec 2026: the flag is True in the shipped config, so that arm is PPOD.
  Recorded in docs/experimental_design.md section 12.3. PPO is excluded as a third arm.

TASKS: Albuterol_similarity and JNK3. A contrasting pair, not two of a kind.
  Published A2C minus REINFORCE: Albuterol +0.14, JNK3 -0.01.
  Albuterol is the TEST: it carries the largest published gap, so there is something
  for equal tuning to close or fail to close.
  JNK3 is the CONTROL: no published gap. If matched tuning opens one, the protocol
  manufactures differences and that gets reported.
  This pairing is how Criterion 4's "tests alternative explanations" is satisfied with
  no extra compute. Never drop a task to save runs without saying so explicitly.

SEEDS: 5 per condition. The 70% band for Criterion 3 asks for five or more seeds OR
interval estimates. We do both.

METRIC: Top-10 AUC, the MolOpt score ACEGEN's Table 1 reports. Settled against that
table's caption, which states Top 10. The repository README says Top-100; where the two
disagree the paper governs. Every reported number uses Top-10 AUC.

HYPOTHESIS: stated once, in docs/experimental_design.md section 2. It is not restated
here. A hypothesis kept in two files drifts, and the version in the design document is
the one the paper cites.

REPRODUCTION TARGET: named once, in docs/reproduction_target.md, with the rule for what
counts as a match. Criterion 3's mandatory item. Not restated here, for the same reason.

## Experiment logging (non-negotiable)

The brief's Section 7 specifies this. Every item below is assessed.

- Every experiment is defined by a config file in configs/. Never CLI flags used once.
- Every run gets a unique run_id and records its seed.
- Save raw results and full logs to results/raw/<run_id>/, not only summary numbers.
- Record per run: software versions, hardware, wall-clock time.
- Append one row per run to results/run_index.csv.
- Keep a short note per experiment in docs/lab_notebook.md: what was run, why, what
  happened, INCLUDING ANYTHING THAT DID NOT WORK.
- Any harness that appends a row to results/run_index.csv appends a dated stub to
  docs/lab_notebook.md in the same operation, keyed by the same run_id. The brief
  wants the note written on the day. A habit that depends on remembering will not
  survive December, so the code writes the stub and I fill in what happened.
- Report every run executed, including failed and inconclusive ones. This is the
  support site's Stage 4 instruction and it is stricter than the brief's wording.

Software versions to record, from ACEGEN's pinned stack:
  torch, torchrl, tensordict, rdkit, Python, acegen
ACEGEN commits a uv.lock for exact reproducibility. Use it.

## Matched budgets (the experiment's integrity)

Comparing methods trained, tuned or evaluated under unequal budgets is on the brief's
list of things that do not count as a contribution.

- Any change to one condition is applied identically to all conditions.
- Tuning: identical trial count, identical number of hyperparameters tuned, identical
  per-trial budget, identical sampler and sampler seed, per algorithm.
- If a budget changes, every condition is re-run. Never mix budgets in one table.
- A fair comparison changes one thing. If two change at once, the result cannot say
  which mattered.

THE ESCAPE CLAUSE. Section 7 says to match "or report any difference". An unmatched
condition that is declared and justified survives. One that is hidden does not. If
compute forces a compromise, log it and tell me, do not quietly absorb it.

Shipped settings are NOT matched. For reference:
  num_envs:      REINFORCE 128, A2C 16, PPO 64
  lr:            REINFORCE 0.0001, A2C 0.0001, PPO 0.0005
  eps:           REINFORCE 1e-08, A2C 1e-06, PPO 1e-06
  weight_decay:  REINFORCE 0, A2C 0, PPO 1e-06
  replay:        REINFORCE yes, A2C no, PPO yes
Only total_smiles (10,000) and the GRU prior are common. This is the documented basis
for the coursework task.

Shared tuning space: lr, eps, weight_decay, num_envs.
Per-algorithm: entropy_coef, kl_coef, gamma, lmbda, critic_coef, max_grad_norm
(A2C, PPO), ppo_epochs and ppo_clip (PPO only).

## Uncertainty

Stratified bootstrap confidence intervals PER TASK, following Agarwal et al. 2021
(rliable), github.com/google-research/rliable.

DO NOT aggregate the two tasks into an interquartile mean. IQM is built for large task
suites. Two tasks by five seeds is ten runs, and the IQM of ten values discards four.
Report each task separately. This choice and its reason go in the Experimental Design.

## Figures and numbers

- Every figure is generated by a script in scripts/ from results/raw/.
- Vector output only (PDF or SVG). Axes labelled with units. Legible at single-column
  width. Self-contained captions.
- Show uncertainty. Put the baseline in the same plot or table as the contribution.
- No number appears in the paper unless it traces to a run_id in run_index.csv.

## Attribution and separation

- Code I wrote lives in src/mine/ and scripts/.
- Never edit ACEGEN files in place. Wrap them.
- Keep the unmodified ACEGEN baseline in one place and develop in a separate branch or
  copy. This is the support site's Stage 2 instruction.
- Anything inherited is cited and kept clearly separate from my own contribution.
- Append every AI tool use to AI_USE.md as it happens, not at the end.

## The division of labour

THIS REPO owns numbers: the harness, configs, run index, logging, tuning sweeps,
metrics, confidence intervals, figure scripts, the reproducibility verifier, and
checking that every number traces to a run_id.

THE CLAUDE PROJECT owns sentences: teaching the theory, drafting the 15 paper
elements, Related Work, captions, citation and notation checks, criteria audits, the
README prose, the AI disclosure, the pre-submission audit.

If a task produces or changes a sentence, it belongs there, not here.

## Notation

Module notation in all code comments, docstrings and maths:
s_t state, a_t action, r_t reward, G_t return, theta policy weights,
pi(a|s,theta) policy, alpha step size, gamma discount, b baseline, A_t advantage,
J(theta) objective.

## Never

- Never report a number from a run that was not logged.
- Never add a citation that has not been opened and checked by me.
- Never let an agent's unlogged run become a reported result. The brief says every
  result must come from a run I performed and be traceable to raw results, "including
  runs that an agent launched on your behalf".
- Never run the main experiments before the experimental design is written down in
  docs/experimental_design.md. That ordering is a Stage 3 done-when item.
