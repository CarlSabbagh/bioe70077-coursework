# Supplementary tables and figures

These tables and one figure were moved out of `paper/paper.md` on 19 December 2026 to
bring the paper inside the brief's 12-page limit, which is a binary requirement. Nothing
was removed from the record: every value here is printed by `scripts/make_figures.py` or
`scripts/behavioural_overlap.py` from `results/run_index.csv` and `results/raw/`, and
every run behind it is in the run index with its run_id. The paper states the quantity
each table carries and points here for the full table.

Numbering in the paper changed when these moved. The map below is to the paper AS IT
STOOD BEFORE 19 December. The paper was renumbered again on 21 December, when its
reproduction tables for the two objectives were merged into one Table 1 and its two
condition tables into one Table 2, leaving the paper with Tables 1 to 3. The map is:

| Here | In the paper before 19 December |
|---|---|
| Table S1 | Table 3 |
| Table S2 | Table 5 |
| Table S3 | Table 6 |
| Table S4 | Table 7 |
| Table S5 | Table 8 |
| Table S6 | Table 9 |
| Table S7 | Table 10 |
| Table S8 | Table 12 |
| Figure S1 | Figure 2 |
| Table S9 | new on 21 December, never in the paper |
| Figure S2 | new on 21 December, never in the paper |
| Table S10 | new on 21 December, never in the paper |
| Table S11 | new on 21 December, never in the paper |

Captions below are unchanged except for the table number and for cross-references
between these tables, which now name the table in this document. Section numbers in a
caption refer to sections of the paper.


**Table S1. Top-10 AUC of the eight tuning configurations, each arm, Albuterol_similarity.**
Mean over tuning seeds 201 and 202, budget 10,000 scored molecules. The same eight
configurations, drawn once under sampler seed 7, were applied to both arms. Learning rate
and batch size are shown; Adam's epsilon and the weight decay are in
`configs/tuning/draw_seed7.yaml`. The configuration selected for each arm is marked.

| Configuration | Learning rate | Batch size | REINFORCE | A2C |
|---|---|---|---|---|
| t01 | 1.94e-05 | 16 | 0.7884 | 0.5641 |
| t02 | 4.60e-05 | 64 | 0.6770 | 0.5752 |
| t03 | 1.36e-04 | 32 | 0.8678 | 0.7054 |
| t04 | 3.27e-04 | 64 | 0.8921 | 0.7669 (selected) |
| t05 | 2.19e-04 | 128 | 0.7479 | 0.6505 |
| t06 | 5.86e-05 | 16 | 0.8688 | 0.6616 |
| t07 | 7.53e-04 | 32 | 0.9139 (selected) | 0.6836 |
| t08 | 1.20e-05 | 128 | 0.5123 | 0.5193 |
| Range | | | 0.4016 | 0.2476 |


**Table S2. Repeatability at seed 901, both tasks and both machines, 10,000-molecule
budget.** Each pair is the same configuration run twice under two run_ids. Agreement is
the number of generation positions at which the two runs produced the same molecule, over
the positions the shorter run reached. The third pair is a negative control: with ACEGEN's
asynchronous mini-batch prefetching restored, the two runs are expected to differ, and
the check is informative only because it detects that difference. The first three pairs
were run on the Apple M4 and the last two on the cluster of Section 7.6, because
determinism does not transfer between processors.

| Pair | Machine | Expected | Molecules | Agreement | Result |
|---|---|---|---|---|---|
| REINFORCE, Albuterol_similarity, seed applied | Apple M4 | identical | 10,108 and 10,108 | 10,108 of 10,108 (100.00%) | identical |
| A2C, Albuterol_similarity, prefetching off | Apple M4 | identical | 10,012 and 10,012 | 10,012 of 10,012 (100.00%) | identical |
| A2C, Albuterol_similarity, prefetching restored (control) | Apple M4 | different | 10,015 and 10,000 | 16 of 10,000 (0.16%) | different |
| REINFORCE, JNK3, seed applied | cluster | identical | 10,090 and 10,090 | 10,090 of 10,090 (100.00%) | identical |
| A2C, JNK3, prefetching off | cluster | identical | 10,000 and 10,000 | 10,000 of 10,000 (100.00%) | identical |

Run_ids, in table order: `reinforce_albuterol_repeat1_s901` and
`reinforce_albuterol_repeat2_s901`; `a2c_albuterol_repeat1b_s901` and
`a2c_albuterol_repeat2_s901`; `a2c_albuterol_repeatprefetch1_s901` and
`a2c_albuterol_repeatprefetch2_s901`; `reinforce_jnk3_repeat1_s901` and
`reinforce_jnk3_repeat2_s901`; `a2c_jnk3_repeat1_s901` and `a2c_jnk3_repeat2_s901`. In
the control pair the first disagreement occurs at generation position 17. A further run,
`a2c_albuterol_repeat1_s901`, failed before generating any molecule and is reported in
Section 9.1 of the paper with the other executed runs; its run_id is retained and the
retry carries the suffix `b`. The two JNK3 pairs are declared in Section 8.4 of the
experimental design, which fixed the reading of either outcome before they were
submitted. The two A2C runs of the JNK3 pair took 10,863.5 s and 4,698.4 s for byte-identical
output.


**Table S3. Agreement between runs, Albuterol_similarity, default condition.** Jaccard
index of the highest-scoring molecule sets of two runs, as the mean over run pairs plus
or minus one standard deviation. Within-arm values are over the 10 pairs of five seeds of
one algorithm; between-arm values are over the 25 cross-arm pairs. Scaffolds are
Bemis-Murcko scaffolds of the top 100.

| Agreement | Between arms | Within A2C | Within REINFORCE |
|---|---|---|---|
| Top 10, by molecule | 0.042 plus or minus 0.058 | 0.080 plus or minus 0.075 | 0.126 plus or minus 0.144 |
| Top 100, by molecule | 0.019 plus or minus 0.012 | 0.033 plus or minus 0.010 | 0.058 plus or minus 0.065 |
| Top 100, by scaffold | 0.089 plus or minus 0.043 | 0.114 plus or minus 0.045 | 0.328 plus or minus 0.250 |


**Table S4. Composition of the top 100, Albuterol_similarity, default condition.** Mean
over five seeds plus or minus one standard deviation. Internal diversity is the mean
pairwise Tanimoto distance on 2048-bit ECFP4 fingerprints within one run's top 100, so a
higher value is a more varied set. The unique-generation rate is the proportion of
generated molecules not previously generated in the same run, measured over the whole
generated sequence in each quarter of the 10,000-molecule budget.

| Quantity | REINFORCE | A2C |
|---|---|---|
| Distinct Bemis-Murcko scaffolds | 2.8 plus or minus 2.0 | 17.4 plus or minus 6.6 |
| Internal diversity (Tanimoto distance) | 0.630 plus or minus 0.100 | 0.772 plus or minus 0.025 |
| Unique-generation rate, quarter 1 | 1.000 plus or minus 0.000 | 1.000 plus or minus 0.000 |
| Unique-generation rate, quarter 2 | 0.998 plus or minus 0.001 | 0.999 plus or minus 0.001 |
| Unique-generation rate, quarter 3 | 0.984 plus or minus 0.009 | 0.997 plus or minus 0.001 |
| Unique-generation rate, quarter 4 | 0.891 plus or minus 0.022 | 0.993 plus or minus 0.002 |


**Table S5. Agreement between runs, Albuterol_similarity, tuned condition.** Defined as in Table S3.

| Agreement | Between arms | Within A2C | Within REINFORCE |
|---|---|---|---|
| Top 10, by molecule | 0.020 plus or minus 0.039 | 0.103 plus or minus 0.115 | 0.044 plus or minus 0.051 |
| Top 100, by molecule | 0.016 plus or minus 0.018 | 0.061 plus or minus 0.084 | 0.105 plus or minus 0.085 |
| Top 100, by scaffold | 0.233 plus or minus 0.180 | 0.263 plus or minus 0.268 | 1.000 plus or minus 0.000 |


**Table S6. Composition of the top 100, Albuterol_similarity, tuned condition.** Defined as in Table S4.

| Quantity | REINFORCE | A2C |
|---|---|---|
| Distinct Bemis-Murcko scaffolds | 1.0 plus or minus 0.0 | 11.6 plus or minus 11.8 |
| Internal diversity (Tanimoto distance) | 0.516 plus or minus 0.068 | 0.659 plus or minus 0.130 |
| Unique-generation rate, quarter 1 | 0.758 plus or minus 0.057 | 1.000 plus or minus 0.001 |
| Unique-generation rate, quarter 2 | 0.322 plus or minus 0.054 | 0.998 plus or minus 0.002 |
| Unique-generation rate, quarter 3 | 0.146 plus or minus 0.036 | 0.987 plus or minus 0.019 |
| Unique-generation rate, quarter 4 | 0.095 plus or minus 0.029 | 0.929 plus or minus 0.090 |


**Table S7. Measured wall clock, Albuterol_similarity, Apple M4 CPU.** All 76 logged
runs, from `results/run_index.csv`, of which 75 completed and one failed. One block is
excluded from per-run timing claims and the reason is given below the table. Medians
are over the completed runs of a block; the failed run is counted in the run count and
in the block total.

| Block | Runs | Median per run | Block total |
|---|---|---|---|
| REINFORCE default | 5 | 158.1 s | 0.22 h |
| A2C default | 5 | 855.4 s | 1.17 h |
| REINFORCE tuning, 8 configurations by 2 seeds | 16 | 274.7 s | 1.45 h |
| A2C tuning, 8 configurations by 2 seeds | 16 | 597.5 s | 2.90 h |
| REINFORCE ablation, replay removed | 5 | 125.6 s | 0.18 h |
| REINFORCE ablation, replay removed, tuned | 5 | 2048.3 s | 2.00 h |
| A2C diagnostic, prefetching restored | 5 | 829.5 s | 1.15 h |
| Pilots | 2 |  | 0.28 h |
| REINFORCE tuned | 5 | 5740.8 s | 6.63 h |
| A2C tuned | 5 | 513.5 s | 7.38 h |
| REINFORCE repeatability check, seed 901 | 2 | 171.6 s | 0.10 h |
| A2C repeatability check, seed 901 | 5 | 897.2 s | 1.22 h |
| Total | 76 | | 24.66 h |


**Table S8. Measured wall clock, JNK3, Imperial College London CX3, x86_64 CPU, four
cores and 16 GB per job.** All 72 logged runs, from `results/run_index.csv`, of which 68
completed and four failed. Failed runs are counted in the run count and in the block
total; medians are over the completed runs of a block. The pilot runs used a seed outside
every reported set and are listed for completeness. Produced by
`scripts/make_figures.py --task jnk3`.

| Block | Runs | Failed | Median per run | Block total |
|---|---|---|---|---|
| REINFORCE default | 5 | 0 | 1552.0 s | 2.73 h |
| A2C default | 5 | 0 | 5602.9 s | 8.36 h |
| REINFORCE tuned | 5 | 0 | 2460.9 s | 4.05 h |
| A2C tuned | 5 | 0 | 4515.6 s | 6.41 h |
| REINFORCE tuning, 8 configurations by 2 seeds | 19 | 3 | 2257.6 s | 12.43 h |
| A2C tuning, 8 configurations by 2 seeds | 17 | 1 | 4597.9 s | 21.33 h |
| REINFORCE pilot | 1 | 0 | 2860.9 s | 0.79 h |
| A2C pilot | 1 | 0 | 6183.4 s | 1.72 h |
| REINFORCE repeatability pair | 2 | 0 | 1823.0 s | 1.01 h |
| A2C repeatability pair | 2 | 0 | 7780.9 s | 4.32 h |
| REINFORCE tuned, replay removed | 5 | 0 | 1894.1 s | 2.82 h |
| REINFORCE, replay removed | 5 | 0 | 1478.2 s | 2.08 h |
| Total | 72 | 4 | | 68.05 h |

A tuning block holds more than sixteen runs because four runs failed for the reason given
in Section 7.7 of the paper and were resubmitted under new run_ids. Both the spent run
and its replacement are counted here and in the block total, since both consumed compute.
Only the completed runs enter the median, and only the replacements support a reported
value.

**Figure S1. Both algorithms are sensitive to the four shared hyperparameters.** Top-10
AUC (dimensionless) of each of the eight sampled configurations, per algorithm, ranked
by score rather than by configuration identity, so that the two arms' ranges can be
compared directly. Each point is the mean of two tuning seeds (201 and 202), which are
disjoint from the five reported seeds; these are selection values and are not results.
The annotated spread is the range across the eight configurations. Higher is better.
Generated by `scripts/make_figures.py` from `results/run_index.csv`.

`scripts/make_figures.py` writes Figure S1 to `figures/fig2_sensitivity.pdf`. The paper does not reproduce
it, because the sweep is a selection step at tuning seeds and not a result; the range it
annotates is stated in Section 9.3 of the paper.


**Table S9. Top-10 AUC of the eight tuning configurations, each arm, JNK3.** The same
eight configurations as Table S1, drawn once under sampler seed 7, applied to JNK3.
Columns and conventions are as in Table S1.

| Configuration | Learning rate | Batch size | REINFORCE | A2C |
|---|---|---|---|---|
| t01 | 1.94e-05 | 16 | 0.7845 | 0.6141 |
| t02 | 4.60e-05 | 64 | 0.7203 | 0.5935 |
| t03 | 1.36e-04 | 32 | 0.8421 | 0.6788 |
| t04 | 3.27e-04 | 64 | 0.8420 | 0.7380 (selected) |
| t05 | 2.19e-04 | 128 | 0.8076 | 0.6721 |
| t06 | 5.86e-05 | 16 | 0.8278 | 0.6497 |
| t07 | 7.53e-04 | 32 | 0.8540 (selected) | 0.7056 |
| t08 | 1.20e-05 | 128 | 0.5481 | 0.5802 |
| Range | | | 0.3059 | 0.1578 |

The rule selected t07 for REINFORCE and t04 for A2C, the same two configurations it
selected on Albuterol_similarity.

**Figure S2. Both algorithms are sensitive to the four shared hyperparameters on JNK3.**
Defined as in Figure S1, for JNK3, in `figures/fig2_sensitivity_jnk3.pdf`. Generated by `scripts/make_figures.py --task jnk3` as
`figures/fig2_sensitivity_jnk3.pdf`.

**Table S10. Behavioural comparison, JNK3, shipped settings.** Defined as in Tables S3 and
S4, for the ten JNK3 runs of the default condition. Overlaps are Jaccard indices, within
each arm over that arm's 10 seed pairs and between arms over the 25 cross-arm pairs.
Internal diversity is the mean pairwise Tanimoto distance on 2048-bit ECFP4 fingerprints
within a run's top 100, so a higher value is a more varied set. Produced by
`scripts/behavioural_overlap.py --task jnk3 --condition default`.

| Measure | Between arms | Within A2C | Within REINFORCE |
|---|---|---|---|
| Top 10, by molecule | 0.000 plus or minus 0.000 | 0.005 plus or minus 0.017 | 0.016 plus or minus 0.037 |
| Top 100, by molecule | 0.000 plus or minus 0.001 | 0.015 plus or minus 0.010 | 0.023 plus or minus 0.031 |
| Top 100, by scaffold | 0.001 plus or minus 0.002 | 0.048 plus or minus 0.019 | 0.040 plus or minus 0.044 |

| Per run, over the top 100 | REINFORCE | A2C |
|---|---|---|
| Distinct scaffolds | 83.0 plus or minus 5.2 | 75.4 plus or minus 8.4 |
| Internal diversity | 0.375 plus or minus 0.045 | 0.683 plus or minus 0.015 |
| Valid unique molecules | 8763 plus or minus 234 | 9432 plus or minus 21 |
| Unique-generation rate, final quarter | 0.805 plus or minus 0.090 | 0.995 plus or minus 0.005 |

**Table S11. Behavioural comparison, JNK3, tuned condition.** Defined as in Table S10, for
the ten JNK3 runs of the tuned condition. Produced by
`scripts/behavioural_overlap.py --task jnk3 --condition tuned`.

| Measure | Between arms | Within A2C | Within REINFORCE |
|---|---|---|---|
| Top 10, by molecule | 0.000 plus or minus 0.000 | 0.005 plus or minus 0.017 | 0.000 plus or minus 0.000 |
| Top 100, by molecule | 0.000 plus or minus 0.000 | 0.014 plus or minus 0.008 | 0.000 plus or minus 0.000 |
| Top 100, by scaffold | 0.000 plus or minus 0.000 | 0.072 plus or minus 0.019 | 0.000 plus or minus 0.000 |

| Per run, over the top 100 | REINFORCE | A2C |
|---|---|---|
| Distinct scaffolds | 39.2 plus or minus 27.8 | 72.6 plus or minus 6.8 |
| Internal diversity | 0.288 plus or minus 0.088 | 0.670 plus or minus 0.014 |
| Unique-generation rate, first quarter | 0.616 plus or minus 0.193 | 1.000 plus or minus 0.000 |
| Unique-generation rate, final quarter | 0.302 plus or minus 0.320 | 0.983 plus or minus 0.013 |

Per-run values, including the per-seed scaffold counts that the standard deviation of
27.797 summarises, are in `results/behavioural_per_run_jnk3.csv` and
`results/behavioural_per_run_tuned_jnk3.csv`. The five tuned REINFORCE runs range from 759
to 7,017 valid unique molecules and from 1 to 78 distinct scaffolds, and the two
lowest-scoring of them fail in opposite ways: `reinforce_jnk3_tuned_s103` scored 0.6099
having generated 759 valid unique molecules, its unique-generation rate falling to 0.007
in the final quarter, while `reinforce_jnk3_tuned_s105` scored 0.5918 with 7,017 valid
unique molecules confined to a single scaffold.

**Table S12. Behavioural comparison, Albuterol_similarity, REINFORCE only, with the
tuned replay-off ablation.** The five measures of Table S3 for the same algorithm in
three conditions: shipped settings with replay on, the tuned configuration t07 with
replay on, and the tuned configuration with `experience_replay` set to False and nothing
else changed (Section 9.4, design section 12.6). Five seeds, 101 to 105, in every
condition, computed from the molecules under `results/raw/` by
`scripts/behavioural_overlap.py` with no additional runs. Overlap is a Jaccard index over
the 10 seed pairs of the condition, by Bemis-Murcko scaffold over each run's top 100 by
score. Internal diversity is the mean pairwise Tanimoto distance on 2048-bit ECFP4
fingerprints within a run's top 100, so higher is more varied. The unique-generation rate
is the proportion of generated molecules not previously generated in the same run, over
the final quarter of the 10,000-molecule budget. Each value is a mean plus or minus one
standard deviation.

| Measure | Default, replay on | Tuned, replay on | Tuned, replay off |
|---|---|---|---|
| Valid unique molecules | 9454 plus or minus 49 | 3001 plus or minus 289 | 4288 plus or minus 1037 |
| Distinct scaffolds, top 100 | 2.8 plus or minus 2.0 | 1.0 plus or minus 0.0 | 3.2 plus or minus 2.2 |
| Within-arm overlap, top 100 by scaffold | 0.328 plus or minus 0.250 | 1.000 plus or minus 0.000 | 0.270 plus or minus 0.263 |
| Internal diversity | 0.630 plus or minus 0.100 | 0.516 plus or minus 0.068 | 0.684 plus or minus 0.038 |
| Unique-generation rate, final quarter | 0.891 plus or minus 0.022 | 0.095 plus or minus 0.029 | 0.411 plus or minus 0.177 |

Per-run values are in `results/behavioural_per_run_ablation_noreplay_tuned.csv` and every
run pair in `results/behavioural_overlap_ablation_noreplay_tuned.csv`. The per-seed
scaffold counts behind the 3.2 are 1, 4, 1, 4 and 6.

**Table S13. Behavioural comparison, JNK3, REINFORCE only, with the tuned replay-off
ablation.** The JNK3 counterpart of Table S12, defined in the same way: the five measures
for the same algorithm in three conditions, shipped settings with replay on, the tuned
configuration t07 with replay on, and the tuned configuration with `experience_replay`
set to False and nothing else changed (Section 9.9, design section 12.7). Five seeds, 101
to 105, in every condition, computed from the molecules under `results/raw/` by
`scripts/behavioural_overlap.py` with no additional runs. Each value is a mean plus or
minus one standard deviation. Several standard deviations here are of the same order as
or larger than the means they accompany and no claim rests on any single row.

| Measure | Default, replay on | Tuned, replay on | Tuned, replay off |
|---|---|---|---|
| Valid unique molecules | 8763 plus or minus 235 | 3677 plus or minus 2250 | 5616 plus or minus 2197 |
| Distinct scaffolds, top 100 | 83.0 plus or minus 5.2 | 39.2 plus or minus 27.8 | 69.8 plus or minus 30.5 |
| Within-arm overlap, top 100 by scaffold | 0.040 plus or minus 0.044 | 0.000 plus or minus 0.000 | 0.000 plus or minus 0.000 |
| Internal diversity | 0.375 plus or minus 0.045 | 0.288 plus or minus 0.088 | 0.656 plus or minus 0.056 |
| Unique-generation rate, final quarter | 0.805 plus or minus 0.090 | 0.302 plus or minus 0.320 | 0.602 plus or minus 0.412 |

Per-run values are in `results/behavioural_per_run_ablation_noreplay_tuned_jnk3.csv` and
every run pair in `results/behavioural_overlap_ablation_noreplay_tuned_jnk3.csv`. The
per-seed scaffold counts behind the 69.8 are 29, 51, 71, 98 and 100, and the valid unique
counts range from 2,277 to 7,235. Read against Table S12: on Albuterol_similarity the
measure that did not recover when replay was removed is the per-run scaffold count, and on
JNK3 it is the one that does.

## Table S14. Both summaries for every reported run of the headline conditions

Top-10 AUC is the logged value from `results/run_index.csv`. The final top-10 mean
is the mean score of the ten best valid and unique molecules within the same run's
own budget, computed by `scripts/metric_robustness.py` from `results/raw/`. The
last column is how many valid unique molecules the run produced within that budget,
out of the rows it scored. Declared post hoc in section 12.9 of
`docs/experimental_design.md`. See Section 9.12 and Table 4 of the paper.

| Objective | run_id | Condition | Arm | Seed | Top-10 AUC | Final top-10 mean | Valid unique in budget |
|---|---|---|---|---|---|---|---|
| Albuterol_similarity | `a2c_albuterol_default_s101` | Shipped settings | A2C | 101 | 0.6550 | 0.8489 | 9633 |
| Albuterol_similarity | `a2c_albuterol_default_s102` | Shipped settings | A2C | 102 | 0.7420 | 0.8858 | 9652 |
| Albuterol_similarity | `a2c_albuterol_default_s103` | Shipped settings | A2C | 103 | 0.6602 | 0.9005 | 9614 |
| Albuterol_similarity | `a2c_albuterol_default_s104` | Shipped settings | A2C | 104 | 0.6970 | 0.8785 | 9603 |
| Albuterol_similarity | `a2c_albuterol_default_s105` | Shipped settings | A2C | 105 | 0.6774 | 0.8833 | 9638 |
| Albuterol_similarity | `reinforce_albuterol_default_s101` | Shipped settings | REINFORCE | 101 | 0.6425 | 0.8351 | 9419 |
| Albuterol_similarity | `reinforce_albuterol_default_s102` | Shipped settings | REINFORCE | 102 | 0.7139 | 1.0000 | 9442 |
| Albuterol_similarity | `reinforce_albuterol_default_s103` | Shipped settings | REINFORCE | 103 | 0.7047 | 0.9981 | 9486 |
| Albuterol_similarity | `reinforce_albuterol_default_s104` | Shipped settings | REINFORCE | 104 | 0.7171 | 0.9895 | 9402 |
| Albuterol_similarity | `reinforce_albuterol_default_s105` | Shipped settings | REINFORCE | 105 | 0.6731 | 0.9696 | 9522 |
| Albuterol_similarity | `a2c_albuterol_tuned_s101` | Matched tuning | A2C | 101 | 0.7142 | 0.9914 | 9399 |
| Albuterol_similarity | `a2c_albuterol_tuned_s102` | Matched tuning | A2C | 102 | 0.6436 | 0.8538 | 9512 |
| Albuterol_similarity | `a2c_albuterol_tuned_s103` | Matched tuning | A2C | 103 | 0.7933 | 0.9941 | 8922 |
| Albuterol_similarity | `a2c_albuterol_tuned_s104` | Matched tuning | A2C | 104 | 0.6604 | 0.8485 | 9530 |
| Albuterol_similarity | `a2c_albuterol_tuned_s105` | Matched tuning | A2C | 105 | 0.7580 | 0.9974 | 9406 |
| Albuterol_similarity | `reinforce_albuterol_tuned_s101` | Matched tuning | REINFORCE | 101 | 0.9430 | 1.0000 | 2846 |
| Albuterol_similarity | `reinforce_albuterol_tuned_s102` | Matched tuning | REINFORCE | 102 | 0.9134 | 1.0000 | 2927 |
| Albuterol_similarity | `reinforce_albuterol_tuned_s103` | Matched tuning | REINFORCE | 103 | 0.9066 | 1.0000 | 3238 |
| Albuterol_similarity | `reinforce_albuterol_tuned_s104` | Matched tuning | REINFORCE | 104 | 0.9010 | 1.0000 | 3349 |
| Albuterol_similarity | `reinforce_albuterol_tuned_s105` | Matched tuning | REINFORCE | 105 | 0.9296 | 1.0000 | 2645 |
| JNK3 | `a2c_jnk3_default_s101` | Shipped settings | A2C | 101 | 0.6936 | 0.8280 | 9453 |
| JNK3 | `a2c_jnk3_default_s102` | Shipped settings | A2C | 102 | 0.6889 | 0.8330 | 9404 |
| JNK3 | `a2c_jnk3_default_s103` | Shipped settings | A2C | 103 | 0.6807 | 0.8200 | 9447 |
| JNK3 | `a2c_jnk3_default_s104` | Shipped settings | A2C | 104 | 0.6877 | 0.7850 | 9415 |
| JNK3 | `a2c_jnk3_default_s105` | Shipped settings | A2C | 105 | 0.6643 | 0.8150 | 9441 |
| JNK3 | `reinforce_jnk3_default_s101` | Shipped settings | REINFORCE | 101 | 0.7566 | 0.9170 | 8871 |
| JNK3 | `reinforce_jnk3_default_s102` | Shipped settings | REINFORCE | 102 | 0.7484 | 0.9270 | 8711 |
| JNK3 | `reinforce_jnk3_default_s103` | Shipped settings | REINFORCE | 103 | 0.8099 | 0.9600 | 8416 |
| JNK3 | `reinforce_jnk3_default_s104` | Shipped settings | REINFORCE | 104 | 0.7346 | 0.9240 | 8764 |
| JNK3 | `reinforce_jnk3_default_s105` | Shipped settings | REINFORCE | 105 | 0.7583 | 0.9600 | 9055 |
| JNK3 | `a2c_jnk3_tuned_s101` | Matched tuning | A2C | 101 | 0.7353 | 0.8730 | 9401 |
| JNK3 | `a2c_jnk3_tuned_s102` | Matched tuning | A2C | 102 | 0.7283 | 0.8230 | 9267 |
| JNK3 | `a2c_jnk3_tuned_s103` | Matched tuning | A2C | 103 | 0.7306 | 0.8990 | 9351 |
| JNK3 | `a2c_jnk3_tuned_s104` | Matched tuning | A2C | 104 | 0.6730 | 0.8020 | 9368 |
| JNK3 | `a2c_jnk3_tuned_s105` | Matched tuning | A2C | 105 | 0.6895 | 0.8070 | 9278 |
| JNK3 | `reinforce_jnk3_tuned_s101` | Matched tuning | REINFORCE | 101 | 0.8306 | 0.9320 | 3012 |
| JNK3 | `reinforce_jnk3_tuned_s102` | Matched tuning | REINFORCE | 102 | 0.8809 | 0.9660 | 3565 |
| JNK3 | `reinforce_jnk3_tuned_s103` | Matched tuning | REINFORCE | 103 | 0.6099 | 0.6410 | 759 |
| JNK3 | `reinforce_jnk3_tuned_s104` | Matched tuning | REINFORCE | 104 | 0.9167 | 0.9710 | 4034 |
| JNK3 | `reinforce_jnk3_tuned_s105` | Matched tuning | REINFORCE | 105 | 0.5918 | 0.7320 | 7017 |

## Table S15. The difference between the arms under two summaries of the same runs

A2C minus REINFORCE, five seeds per cell, with 95 per cent stratified bootstrap intervals
over seeds. The Top-10 AUC column is the quantity reported everywhere else in the paper and
its values are repeated here unchanged from Tables 1 and 2. Moved from the paper, where it
was Table 4, for the page limit; Section 9.12 carries its values in prose.

| Objective | Condition | Top-10 AUC | Final top-10 mean |
|---|---|---|---|
| Albuterol_similarity | Shipped settings | -0.0039 [-0.0384, +0.0354] | -0.0791 [-0.1229, -0.0139] |
| Albuterol_similarity | Matched tuning | -0.2048 [-0.2548, -0.1526] | -0.0630 [-0.1213, -0.0051] |
| JNK3 | Shipped settings | -0.0785 [-0.1045, -0.0580] | -0.1214 [-0.1442, -0.1006] |
| JNK3 | Matched tuning | -0.0546 [-0.1736, +0.0692] | -0.0076 [-0.1248, +0.1206] |


## Table S17. Per-cell median, worst seed and best seed

Generated by `scripts/make_cell_summary.py` from `results/run_index.csv`. It supplies the
three quantities Tables 1 to 3 of the paper do not carry: the median of the five runs, and
the seed and value of the worst and best run of each cell. The mean and its interval are in
those tables and are deliberately not repeated, because every interval in this study comes
from `scripts/make_figures.py` and from nowhere else; the standard deviation is repeated
only so that each row can be matched to its row there.

| Objective | Condition | Arm | n | SD | Median | Worst seed | Best seed | Excluded |
|---|---|---|---|---|---|---|---|---|
| Albuterol_similarity | Shipped settings | REINFORCE | 5 | 0.0318 | 0.7047 | 101 (0.6425) | 104 (0.7171) | 0 |
| Albuterol_similarity | Shipped settings | A2C | 5 | 0.0352 | 0.6774 | 101 (0.6550) | 102 (0.7420) | 0 |
| Albuterol_similarity | Matched tuning | REINFORCE | 5 | 0.0173 | 0.9134 | 104 (0.9010) | 101 (0.9430) | 0 |
| Albuterol_similarity | Matched tuning | A2C | 5 | 0.0633 | 0.7142 | 102 (0.6436) | 103 (0.7933) | 0 |
| Albuterol_similarity | Shipped, replay removed | REINFORCE | 5 | 0.0236 | 0.6138 | 103 (0.5806) | 102 (0.6398) | 0 |
| Albuterol_similarity | Tuned, replay removed | REINFORCE | 5 | 0.0703 | 0.6747 | 102 (0.5449) | 105 (0.7219) | 0 |
| Albuterol_similarity | Prefetching restored | A2C | 5 | 0.0578 | 0.7131 | 104 (0.6512) | 103 (0.7882) | 0 |
| JNK3 | Shipped settings | REINFORCE | 5 | 0.0286 | 0.7566 | 104 (0.7346) | 103 (0.8099) | 0 |
| JNK3 | Shipped settings | A2C | 5 | 0.0115 | 0.6877 | 105 (0.6643) | 101 (0.6936) | 0 |
| JNK3 | Matched tuning | REINFORCE | 5 | 0.1539 | 0.8306 | 105 (0.5918) | 104 (0.9167) | 0 |
| JNK3 | Matched tuning | A2C | 5 | 0.0282 | 0.7283 | 104 (0.6730) | 101 (0.7353) | 0 |
| JNK3 | Shipped, replay removed | REINFORCE | 5 | 0.0359 | 0.7049 | 104 (0.6619) | 102 (0.7454) | 0 |
| JNK3 | Tuned, replay removed | REINFORCE | 5 | 0.1159 | 0.5420 | 103 (0.3728) | 105 (0.6868) | 0 |

Completed runs only. The mean and its 95 per cent interval for each row are in Tables 1 to 3 of the paper and are not repeated here, for the reason given at the head of `scripts/make_cell_summary.py`. `Excluded` counts runs of that cell with any other status; a zero throughout means no reported cell lost a run.

Two things are visible here that a mean and an interval do not show. **No reported cell lost
a run**: all five failures in the index are in the tuning and repeatability conditions, none
of which supplies a reported value. And the spread of the widest cell is concrete rather than
summarised: tuned REINFORCE on JNK3 runs from 0.5918 at seed 105 to 0.9167 at seed 104.

## Table S16. Every setting of every reported condition, with its provenance

Generated by `scripts/make_settings_table.py` from the committed configuration files, so it
cannot disagree with what was run. The two shipped columns are ACEGEN's own
`config_denovo.yaml` for each arm at commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`,
which the default condition runs unchanged; the tuned columns are the configurations the
matched protocol of Section 8.3 selected. Seed 101 stands for each block, every other
setting being identical across its five seeds, which `scripts/verify.py` checks.

| Setting | as shipped, REINFORCE | as shipped, A2C | tuned, REINFORCE | tuned, A2C |
|---|---|---|---|---|
| `total_smiles` | 10000 | 10000 | 10000 | 10000 |
| `model` | gru | gru | gru | gru |
| `num_envs` † | 128 | 16 | 32 | 64 |
| `lr` | 0.0001 | 0.0001 | 0.000753 | 0.000327 |
| `eps` † | 1.0e-08 | 1.0e-06 | 1.84e-08 | 3.28e-07 |
| `weight_decay` | 0.0 | 0.0 | 0.0 | 6.89e-07 |
| `experience_replay` | true | n/a | true | n/a |
| `replay_buffer_size` | 100 | n/a | 100 | n/a |
| `replay_batch_size` | 10 | n/a | 10 | n/a |
| `shared_nets` | n/a | false | n/a | false |
| `gamma` | n/a | 0.999 | n/a | 0.999 |
| `lmbda` | n/a | 0.99 | n/a | 0.99 |
| `critic_coef` | n/a | 0.5 | n/a | 0.5 |
| `entropy_coef` | n/a | 0.05 | n/a | 0.05 |
| `kl_coef` | n/a | 0.001 | n/a | 0.001 |
| `mini_batch_size` | n/a | 16 | n/a | 64 |
| `max_grad_norm` | n/a | 0.5 | n/a | 0.5 |

`n/a` marks a setting the other arm's implementation does not have.
† marks a setting whose two shipped values differ.

Of the seventeen settings, **two carry the same value in both arms as shipped**,
`total_smiles` and `model`, which is the matched budget and the common pretrained prior.
Two more are present in both arms with different shipped values, `num_envs` and `eps`, and
one is present in both with the same shipped value, `lr`. Every remaining setting exists in
one implementation and not the other. This is the documented basis of the coursework task
stated as a table rather than as prose.

## Figures S3 to S11. The figures generated from the logged runs but not reproduced in the paper

`figures/` contains fourteen vector figures. Three appear in the paper, as Figures 1 to 3,
and two more are Figures S1 and S2 above. The remaining nine are catalogued here so that
every file in the supplementary folder is accounted for and none of it is output that
nothing explains. Each is a PDF generated from `results/raw/` and `results/run_index.csv` by the script
named. Figures S4 to S9 come from a script that seeds its own bootstrap separately from
`make_figures.py`, and every cell mean and interval it draws agrees with that script to
four decimal places on both objectives, so no interval in the paper is an artefact of one
generator's draw order. Figure 2 of the paper and Figure S11 end within 1e-9 of each run's
`run_index.csv` value on all forty reported runs. Figures S3 and S10 are drawn by
`make_figures.py` itself, which is the source of every interval in the paper.

| # | File | Script | What it shows |
|---|---|---|---|
| S3 | `fig3_ablation_jnk3.pdf` | `make_figures.py --task jnk3` | The JNK3 counterpart of Figure S10: REINFORCE with and without experience replay at both step sizes, beside tuned A2C, means with 95 per cent bootstrap intervals over five seeds. |
| S4 | `fig4_seeds.pdf` | `make_seed_figures.py` | Every reported Albuterol_similarity run as one point beside its condition's mean and interval, so the five values behind each cell are visible rather than summarised. |
| S5 | `fig4_seeds_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3, where it makes the widest cell in the study legible: tuned REINFORCE, standard deviation 0.1539. |
| S6 | `fig5_improvement.pdf` | `make_seed_figures.py` | The probability that a randomly drawn A2C run exceeds a randomly drawn REINFORCE run on Albuterol_similarity, by condition, with bootstrap intervals. A non-parametric companion to the equivalence test. |
| S7 | `fig5_improvement_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3. At five runs per arm the intervals reach from 0.000 to 0.800. Reported in Section 9.13. |
| S8 | `fig6_profile.pdf` | `make_seed_figures.py` | The performance profile for Albuterol_similarity: the fraction of runs of each arm whose Top-10 AUC exceeds a threshold, across all thresholds. |
| S9 | `fig6_profile_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3. |
| S10 | `fig3_ablation.pdf` | `make_figures.py` | The Albuterol_similarity ablations and the diagnostic: REINFORCE with experience replay disabled and as shipped, and A2C as shipped and with ACEGEN's own batch prefetching restored, each a five-seed mean with its 95 per cent bootstrap interval, against a dashed line at the published A2C value of 0.82. Every value it draws is also in Table 3 of the paper. Moved here on 30 December when Figure 2 of the paper became the learning curves. |
| S11 | `fig7_learning_jnk3.pdf` | `make_learning_curves.py --task jnk3` | Top-10 AUC against molecule budget for all four JNK3 cells, built as Figure 2 of the paper is, with 95 per cent bootstrap bands over five seeds. The tuned REINFORCE band is wide from the first point rather than widening late. Every curve ends within 1e-9 of its `run_index.csv` value. |

`fig1_headline_jnk3.pdf` and `fig2_sensitivity_jnk3.pdf` are not listed again here: the
first is Figure 3 of the paper and the second is Figure S2 above.

The learning curves must be generated inside ACEGEN's own environment, because
`make_learning_curves.py` calls `moleval`'s `top_auc` rather than reimplementing it. Three
reimplementations from `scores.csv` returned a different number, which is why the published
function is called instead.
