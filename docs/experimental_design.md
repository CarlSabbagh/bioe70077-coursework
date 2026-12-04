# EXPERIMENTAL DESIGN

WRITE THIS BEFORE THE MAIN EXPERIMENTS. The support site's Stage 3 lists "the
experimental design written down before the major experiments" as a done-when item,
and Criterion 3 is where it is marked. Filling it in afterwards defeats the point.

Status: NOT YET WRITTEN. Fill each section. Leave MISSING where a value is unknown
rather than guessing.

---

## 1. The coursework task

One sentence, falsifiable.

MISSING

## 2. The hypothesis

Named quantity, threshold, matching condition. THIS SECTION IS THE SINGLE SOURCE.
CLAUDE.md points here instead of restating it, and the paper cites this section.
Change it here or not at all.

Under matched tuning budgets, the Top-10 AUC gap between A2C and REINFORCE on
Albuterol_similarity narrows by at least half relative to the published 0.14, while
the gap on JNK3 stays within 0.03 of zero.

## 3. Motivation: the documented limitation

Criterion 1's top band needs a limitation documented in the literature or shown in own
results. Candidates:

- Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph, Madry. "Implementation Matters
  in Deep RL: A Case Study on PPO and TRPO". ICLR 2020.
  Code-level optimizations, not the algorithmic claim, drive PPO's reported advantage
  over TRPO. The same argument, one domain over.
- Agarwal et al. 2021 (rliable). Point-estimate comparison in the few-run regime is
  unreliable. ACEGEN compares point-estimate totals over 5 seeds.
- ACEGEN's own Table 1. A2C leads by 0.60 in the 23-task total while being level or
  behind on bioactivity tasks. The advantage concentrates in similarity and
  rediscovery tasks, which the paper does not discuss.

## 4. Independent variable, dependent variable, control

- Independent variable: MISSING
- Dependent variable: MISSING
- Control condition: MISSING

## 5. Conditions

| Algorithm | Task | Condition | Seeds | Runs |
|---|---|---|---|---|
| REINFORCE | Albuterol_similarity | default | 5 | 5 |
| REINFORCE | Albuterol_similarity | tuned | 5 | 5 |
| A2C | Albuterol_similarity | default | 5 | 5 |
| A2C | Albuterol_similarity | tuned | 5 | 5 |
| REINFORCE | JNK3 | default | 5 | 5 |
| REINFORCE | JNK3 | tuned | 5 | 5 |
| A2C | JNK3 | default | 5 | 5 |
| A2C | JNK3 | tuned | 5 | 5 |

Main experiment total: 40 runs. Plus tuning trials. Plus baseline reproduction.

## 6. The matched tuning protocol

Every condition gets identical:
- trial count:              MISSING
- number of hyperparameters tuned: MISSING
- per-trial budget:         MISSING
- sampler and sampler seed: MISSING

Shared tuning space: lr, eps, weight_decay, num_envs.
Per-algorithm additions: MISSING

If any of these cannot be matched, record the difference here and report it in the
paper. Section 7 permits a reported difference, never a hidden one.

## 7. Evaluation protocol

- Metric: Top-10 AUC. Settled: the paper's Table 1 caption states Top 10. The
  repository README calls it Top-100; where the two disagree the paper governs.
  Published figures quoted in this study are therefore Top-10 AUC.
- Budget: 10,000 generated molecules, MolOpt's oracle budget.
- Uncertainty: stratified bootstrap confidence intervals PER TASK, via rliable.
- NOT aggregating the two tasks into an IQM. Reason: IQM is built for large task
  suites; two tasks by five seeds is ten runs and the IQM of ten discards four.
  State this reason in the paper.

## 8. Compute estimate

- Measured wall clock for one run: MISSING
- Main experiment runs: 40
- Tuning runs: MISSING
- Reproduction runs: MISSING
- Total estimated hours: MISSING
- Scaled-down fallback if it does not fit: MISSING

Stage 3 requires compute judged realistic with a scaled-down fallback. A fallback
applies the same reduced budget to baseline and contribution alike.

## 9. Second layer: behavioural comparison

At matched score, do the methods find the same molecules or different ones?
Metrics: MISSING

## 10. What would falsify the hypothesis

MISSING

## 11. Distinction from the brief's Section 11 example

The brief contains a policy-gradient sensitivity example: starting from PPO, sweeping
the clipping parameter against the paper's default. It states that an example
submitted unchanged with no independent question is marked as having no contribution.

This study differs: a cross-method tuning-parity question on a molecular benchmark,
not a single-parameter sweep on one method. SAY THIS IN THE INTRODUCTION. A marker
will see the resemblance before the difference.
