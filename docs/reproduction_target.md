# REPRODUCTION TARGET

Status: SETTLED 15 December 2026, before any main or tuning run.
Purpose: Criterion 3's mandatory item is "a reproduction, or justified scaled
reproduction, of a published result". No other file in this repository names the
published value being reproduced or what counts as a match. This file is that
statement, and it is fixed before the main runs.

---

## 1. The published result being reproduced

Source: Bou et al., "ACEGEN: Reinforcement Learning of Generative Chemical Agents
for Drug Discovery", Journal of Chemical Information and Modeling, 2024, Table 1.
Quantity: Top-10 AUC on the MolOpt benchmark, oracle budget 10,000 generated
molecules, five runs per cell, reported as mean plus or minus standard deviation.
Implementation version started from: commit 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5.

PRIMARY TARGET
  REINFORCE, Albuterol_similarity, Top-10 AUC 0.68 +- 0.03.

SECONDARY CELLS, reported alongside with the same test applied
  A2C,       Albuterol_similarity, 0.82 +- 0.04
  REINFORCE, JNK3,                 0.75 +- 0.03
  A2C,       JNK3,                 0.74 +- 0.06

The primary target is on Albuterol_similarity because that task runs on the local
machine, while JNK3 depends on HPC access. The mandatory item is therefore not
hostage to a queue.

VERIFICATION. All four cells were read off Table 1 of the paper PDF on 15 December
2026, at page 5902 of J. Chem. Inf. Model. 2024, 64, 5900-5911. The caption reads
"Algorithm Comparison for the Area Under the Curve (AUC) of the Top 10 Molecules on
MolOpt Benchmark Objectives", which also settles Top-10 against the repository README's
Top-100, and continues "Each algorithm was run 5 times with different seeds, and results
were averaged". The published total row gives REINFORCE 13.67, A2C 14.27, PPO 14.65 and
PPOD 15.80.

CONFIRMED BY CS, 15 December 2026, with the table in front of him: the four cells, the
total row (13.67, 14.27, 14.65, 15.80) and the standard-deviation convention all match
what is written here. No number here comes from any assistant's memory of the table.

## 2. Which runs constitute the reproduction

No additional runs. The "default" condition of the main experiment is the
reproduction: ACEGEN's shipped configurations, five seeds (101 to 105), 10,000
molecules, Top-10 AUC. Twenty runs covering the four cells above.

## 3. What counts as a match, declared in advance

A cell counts as REPRODUCED when the published mean falls inside the 95 per cent
stratified bootstrap confidence interval of our five-seed mean for that cell.

For every cell, reproduced or not, we additionally report the signed difference

    d = our mean - published mean

with its confidence interval. The top band of Criterion 3 asks for every difference
to be explained, which requires the difference to be quantified rather than reduced
to a pass or fail.

Rules considered and rejected, recorded so the choice is visible:
  - our mean within twice the combined standard error of theirs: needs a second
    declared constant and adds nothing the chosen rule lacks;
  - the two intervals overlap: too weak a bar to defend.

This rule is fixed before any main run and is not revised after seeing results.

## 4. Scaled reproduction, if compute forces it

Criterion 3 permits a reproduction "in full or at a justified reduced scale". If the
measured JNK3 wall clock does not fit the available compute, the reduced scale is a
smaller seed count applied IDENTICALLY to every cell, never a reduced scale in one
arm only, and the reduction is stated in the paper with its reason. The oracle budget
of 10,000 molecules is not reduced, because it defines the published metric.

## 5. Differences from the published setting, known before running

These are declared now so that a failure to reproduce is explained rather than
discovered. Each is a candidate explanation for a difference in any cell.

  1. Seeding. ACEGEN's reinforce.py does not apply its configured random seed at the
     commit used here. Our wrapper applies it without editing ACEGEN. Commit 489bc64 of
     24 July 2025 removed the inline seeding and left an unused import, so it
     does not affect the 2024 published numbers.
  2. A2C batch preparation. ACEGEN prepares A2C mini-batches in background threads,
     which made same-seed runs differ. With that disabled, our A2C trains once on the
     first batch where ACEGEN's version trains on it twice. This is a real deviation
     from the published implementation.
  3. Hardware. Apple M4 CPU locally, HPC for JNK3. The published runs' hardware is
     not stated in a form we can match.
  4. Library versions. Recorded per run in results/run_index.csv: torch, torchrl,
     tensordict, rdkit, Python, acegen, MolScore.
  5. Commit drift. Which commit produced the 2024 published numbers has not been
     established. Our commit is from 2026.

## 6. Where the explanation is written in the paper

  - Methodology: the deviations themselves, as inherited implementation plus stated
    changes.
  - Results: the reproduction table, published against ours, with intervals and the
    signed difference, and no interpretation.
  - Discussion: why any difference arose and which candidate accounts for it.
