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


**Table S7. Measured wall clock, Albuterol_similarity, Apple M4 CPU.** All 82 logged
runs, from `results/run_index.csv`, of which 80 completed and two failed. One block is
excluded from per-run timing claims and the reason is given below the table. Medians
are over the completed runs of a block; both failed runs are counted in the run count and
in their block totals.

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
| A2C given the hill-climbing replay, tuned | 6 | 4706.4 s | 7.97 h |
| Total | 82 | | 32.63 h |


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
annotates is stated in Section S26 below.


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
else changed (Section 9.3, design section 12.6). Five seeds, 101 to 105, in every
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
set to False and nothing else changed (Section 9.5, design section 12.7). Five seeds, 101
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
`docs/experimental_design.md`. The paper does not report this second metric; its values
are here and in Table S15 below.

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
was Table 4, for the page limit. The paper no longer reports this second metric, so these
are the only values of it.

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
a run**: all six failures in the index are in the tuning, repeatability and added-replay
conditions, and the added-replay failure was retried under a new run_id, so every reported
cell still rests on five completed runs. And the spread of the widest cell is concrete rather than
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
generator's draw order. Figures S27 and S11 end within 1e-9 of each run's
`run_index.csv` value on all forty reported runs. Figures S3 and S10 are drawn by
`make_figures.py` itself, which is the source of every interval in the paper.

| Figure | File | Script | What it shows |
|---|---|---|---|
| Figure S3 | `fig3_ablation_jnk3.pdf` | `make_figures.py --task jnk3` | The JNK3 counterpart of Figure S10: REINFORCE with and without experience replay at both step sizes, beside tuned A2C, means with 95 per cent bootstrap intervals over five seeds. |
| Figure S4 | `fig4_seeds.pdf` | `make_seed_figures.py` | Every reported Albuterol_similarity run as one point beside its condition's mean, median and 95 per cent interval, so the five values behind each cell are visible rather than summarised. Lab 8 section 2.2 asks for the median beside the mean, because low seeds pull one from the other. |
| Figure S5 | `fig4_seeds_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3, where it makes the widest cell in the study legible: tuned REINFORCE, standard deviation 0.1539, mean 0.0646 below its median. |
| Figure S29 | `fig8_equivalence.pdf` | `make_seed_figures.py` | The Albuterol_similarity counterpart of Figure 3 of the paper: the two reported conditions alone, every run as one point beside its condition's mean, median and 95 per cent bootstrap interval. Figure S4 adds the ablation rows. |
| Figure S6 | `fig5_improvement.pdf` | `make_seed_figures.py` | The probability that a randomly drawn A2C run exceeds a randomly drawn REINFORCE run on Albuterol_similarity, by condition, with bootstrap intervals. A non-parametric companion to the equivalence test. |
| Figure S7 | `fig5_improvement_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3. At five runs per arm the intervals reach from 0.000 to 0.800. Reported in Section S22 below. |
| Figure S8 | `fig6_profile.pdf` | `make_seed_figures.py` | The performance profile for Albuterol_similarity: the fraction of runs of each arm whose Top-10 AUC exceeds a threshold, across all thresholds. |
| Figure S9 | `fig6_profile_jnk3.pdf` | `make_seed_figures.py --task jnk3` | The same for JNK3. |
| Figure S10 | `fig3_ablation.pdf` | `make_figures.py` | The Albuterol_similarity ablations and the diagnostic: REINFORCE with experience replay disabled and as shipped, and A2C as shipped and with ACEGEN's own batch prefetching restored, each a five-seed mean with its 95 per cent bootstrap interval, against a dashed line at the published A2C value of 0.82. Every value it draws is also in Table S28 below, which carried those rows in the paper until 30 December, when they were moved here for the page limit. |
| Figure S11 | `fig7_learning_jnk3.pdf` | `make_learning_curves.py --task jnk3` | Top-10 AUC against molecule budget for all four JNK3 cells, built as Figure 2 of the paper is, with 95 per cent bootstrap bands over five seeds. The tuned REINFORCE band is wide from the first point rather than widening late. Every curve ends within 1e-9 of its `run_index.csv` value. |

`fig1_headline_jnk3.pdf` and `fig2_sensitivity_jnk3.pdf` are not listed again here: the
first is Figure S12 above, which was Figure 3 of the paper until 30 December, and the
second is Figure S2 above.

The learning curves must be generated inside ACEGEN's own environment, because
`make_learning_curves.py` calls `moleval`'s `top_auc` rather than reimplementing it. Three
reimplementations from `scores.csv` returned a different number, which is why the published
function is called instead.


## Section S18. Repeatability

Moved from the paper on 30 December for the page limit. No value changed; every number here is the one the paper reported and traces to the same run_ids.

Repeatability is measured as agreement between the molecule sequences of two runs at the
same seed, compared position by position in generation order. Scores are not compared,
because two runs that differ would differ in score by chance and a score comparison would
carry no information about determinism.

Three pairs were run at seed 901 on the Apple M4. REINFORCE with the seed applied agreed
at 10,108 of 10,108 positions and A2C with prefetching off at 10,012 of 10,012, both
pre-stated as identical. The third pair is a negative control: with ACEGEN's asynchronous
mini-batch prefetching restored, the two runs were pre-stated as expected to differ and
agreed at 16 of 10,000 positions. The check is informative only because it detects that
difference. Determinism does not transfer between processors, so two further pairs, one
per arm, were run at the same seed on the cluster of Section 7.6, where every JNK3 run was
executed. Both agreed at every position, 10,090 of 10,090 and 10,000 of 10,000, each
pre-stated as identical in Section 8.4 of the experimental design, which also fixed the
reading of a disagreement before the runs were submitted. Determinism from the recorded
seed therefore holds on both machines and for both arms. Table S2 of
`docs/supplementary_tables.md` gives the five pairs, the ten run_ids and the position of
the control pair's first disagreement.

Every run reported in Sections 9.1 to 9.4 was produced with the seed applied and
prefetching off, so each is repeatable from its recorded seed. The five runs of the
prefetch diagnostic, which is the second row of Table S28 and the candidate Section 10.1
of the paper eliminates, were produced with prefetching restored and are
therefore not repeatable from their seed, by construction, as their configuration files
and Section 12.4 of the experimental design state.

The two A2C runs of that pair generated byte-identical molecule sequences in 10,863.5 s
and 4,698.4 s respectively, a factor of 2.31 for a computation that differs in nothing.
Wall clock on this shared cluster is therefore an unreliable measure of the work done,
which bears on the anomaly reported as item 9 of Section 11.


## Section S19. Behavioural comparison at matched score, Albuterol_similarity

Moved from the paper on 30 December for the page limit. No value changed; every number here is the one the paper reported and traces to the same run_ids.

At default settings the two arms are not separable by score (Section 9.1). What each arm
found was computed from the molecules saved under `results/raw/` for the ten default runs
by `scripts/behavioural_overlap.py`, with no additional runs. The full tables for both
conditions are Tables S3 to S6 of `docs/supplementary_tables.md`.

Agreement between the highest-scoring molecule sets of two runs was measured as a Jaccard
index, within each arm over the 10 seed pairs of that arm and between arms over the 25
cross-arm pairs. On all three measures the between-arm value is below both within-arm
values: 0.042 between arms against 0.080 and 0.126 within, for the top 10 by molecule;
0.019 against 0.033 and 0.058 for the top 100 by molecule; and 0.089 against 0.114 and
0.328 for the top 100 by Bemis-Murcko scaffold. The standard deviations of the top-10 row
and of the within-REINFORCE column are of the same order as the means they accompany, so
the ordering is consistent across the three measures rather than established by any one
of them. The same comparison on JNK3 is Section S20 below, where the ordering holds for
overlap and internal diversity and reverses for the scaffold count.

In the top 100, REINFORCE produced 2.8 plus or minus 2.0 distinct scaffolds against A2C's
17.4 plus or minus 6.6, and internal diversity, the mean pairwise Tanimoto distance on
2048-bit ECFP4 fingerprints within a run's top 100, was 0.630 plus or minus 0.100 against
0.772 plus or minus 0.025. The unique-generation rate, the proportion of generated
molecules not previously generated in the same run, fell over the four quarters of the
budget from 1.000 to 0.891 for REINFORCE while A2C stayed at 0.993 or above.


The per-run scaffold count ranges from 1 to 6 for REINFORCE and 7 to 25 for A2C, and two
of the five REINFORCE runs reached their top 100 on a single scaffold.

In the tuned condition, where the two arms are separable by score and REINFORCE leads by
0.2048 (Section 9.2), each of the five REINFORCE runs has exactly one distinct scaffold in
its top 100 and the within-REINFORCE scaffold overlap is 1.000 plus or minus 0.000, so all
five seeds reached their top 100 on the same single scaffold. The per-run count of valid
unique molecules is 3001 plus or minus 289, ranging from 2,645 to 3,349, against 9,402 to
9,522 for the same algorithm at default settings. The unique-generation rate falls from
0.758 in the first quarter of the budget to 0.095 in the last. Per-run values are in
`results/behavioural_per_run[_tuned][_jnk3].csv` and every run pair in
`results/behavioural_overlap[_tuned][_jnk3].csv`.

The same five measures were computed on the tuned condition with experience replay
removed (Section 9.3), from the molecules those five runs had already written. Removing
replay raises the unique-generation rate in the last quarter of the budget from 0.095
plus or minus 0.029 to 0.411 plus or minus 0.177, internal diversity from 0.516 plus or
minus 0.068 to 0.684 plus or minus 0.038, and the count of valid unique molecules from
3001 plus or minus 289 to 4288 plus or minus 1037. The count of distinct scaffolds in the
top 100 rises from 1.0 plus or minus 0.0 to 3.2 plus or minus 2.2, against 2.8 plus or
minus 2.0 for the same algorithm at default settings. The within-REINFORCE scaffold
overlap falls from 1.000 plus or minus 0.000 to 0.270 plus or minus 0.263. Per-run values
and every run pair are in
`results/behavioural_[per_run|overlap]_ablation_noreplay_tuned.csv`, and the three
conditions are set side by side in Table S12 of `docs/supplementary_tables.md`.

For comparison with the published behavioural evidence, Table 2 of [1] reports the
proportion of unique molecules generated, summed over the 23 MolOpt tasks, as 22.28 plus
or minus 0.10 for REINFORCE and 18.38 plus or minus 0.50 for A2C. That quantity is the
whole-run unique proportion over all tasks; the quantities reported here are per-task
and, for the scaffold count and internal diversity, restricted to the top 100.


## Section S20. Behavioural comparison on JNK3

Moved from the paper on 30 December for the page limit. No value changed; every number here is the one the paper reported and traces to the same run_ids.

The same five measures were computed for the twenty JNK3 runs of the default and tuned
conditions, from the molecules already saved under `results/raw/` and with no additional
runs. The full tables are Tables S10 and S11 of `docs/supplementary_tables.md`.

At shipped settings the separation between the arms is sharper than on
Albuterol_similarity. The between-arm Jaccard index is 0.000 for the top 10 by molecule,
0.000 for the top 100 by molecule and 0.001 for the top 100 by scaffold, against
within-arm values of 0.005 and 0.016, 0.015 and 0.023, and 0.048 and 0.040. The two arms
score within 0.0785 of each other (Section 9.4) and their highest-scoring sets do not
intersect.

One measure runs the other way on this objective. In the top 100, REINFORCE produced 83.0
plus or minus 5.2 distinct scaffolds against A2C's 75.4 plus or minus 8.4, where on
Albuterol_similarity the same comparison gave 2.8 against 17.4. Internal diversity keeps
its direction, 0.375 plus or minus 0.045 for REINFORCE against 0.683 plus or minus 0.015
for A2C. REINFORCE's top 100 therefore spans more distinct scaffolds than A2C's while
being less varied by fingerprint distance, and the two measures disagree.

In the tuned condition the collapse reported for Albuterol_similarity in Section S19
appears again, with the opposite consequence for agreement between seeds. Every
within-REINFORCE Jaccard index is 0.000 plus or minus 0.000 on all three measures, where
the Albuterol tuned condition gave 1.000 plus or minus 0.000 by scaffold. The per-run
count of distinct scaffolds is 39.2 plus or minus 27.8, ranging from 1 to 78, and the
count of valid unique molecules ranges from 759 to 7,017 against a 10,000-molecule budget.
The unique-generation rate in the first quarter is already 0.616 plus or minus 0.193.

Across the five tuned REINFORCE runs, no behavioural measure orders with score: the
correlation with Top-10 AUC is -0.09 for the count of valid unique molecules, +0.50 for
the scaffold count and +0.39 for internal diversity, over five runs. No claim is made that
the degree of collapse determines the score.

The same five measures were computed on the JNK3 tuned condition with experience replay
removed (Section 9.5), from the molecules those runs had already written, and the result
differs from the Albuterol counterpart of Section S19 in the one measure that did not
recover there. The per-run count of distinct scaffolds rises from 39.2 plus or minus 27.8
to 69.8 plus or minus 30.5, against 83.0 plus or minus 5.2 for the same algorithm at the
shipped settings, so on this objective removing replay returns most of the scaffold
breadth that the tuned setting removed. Internal diversity rises from 0.288 plus or minus
0.088 to 0.656 plus or minus 0.056 and the unique-generation rate in the final quarter from
0.302 plus or minus 0.320 to 0.602 plus or minus 0.412, with valid unique molecules at 5616
plus or minus 2197 of the 10,000-molecule budget. Every within-REINFORCE Jaccard index
remains 0.000 plus or minus 0.000, as it already was with replay on, so on JNK3 there is no
agreement between seeds for the ablation to remove. The standard deviations of the
final-quarter rate and of the scaffold count are of the same order as or larger than the
means they accompany, and no claim rests on either taken alone. Per-run values and every
run pair are in `results/behavioural_[per_run|overlap]_ablation_noreplay_tuned_jnk3.csv`
and the three JNK3 conditions are set side by side in Table S13 of
`docs/supplementary_tables.md`.


## Section S21. Robustness of the reporting convention

Moved from the paper on 30 December for the page limit. No value changed; every number here is the one the paper reported and traces to the same run_ids.

Top-10 AUC integrates over the budget, so it rewards reaching a high-scoring set early as
well as reaching it. To establish what that contributes, a second summary was computed from
the same molecules: the mean score of the ten best valid and unique molecules each run
produced within its own budget, the end state of the same run where Top-10 AUC is the area
under the path to it. The filtering, the budget and the endpoint are identical under both.
This analysis was chosen after the results above were known and is declared as such, dated,
in section 12.9 of `docs/experimental_design.md`. It is not the published metric, it
replaces no reported number, and no cell of Table 1 or Table 2 changes. Table S14 of
`docs/supplementary_tables.md` gives both summaries for all forty runs, from
`scripts/metric_robustness.py`.

Under matched tuning on Albuterol_similarity the difference between the arms is -0.2048 by
Top-10 AUC and -0.0630 (95 per cent CI -0.1213 to -0.0051) by the end-state summary, a
factor of 3.3. The tuned REINFORCE end-state value is 1.0000 in each of the five seeds, and
the tuned A2C value is 0.9370 (95 per cent CI 0.8787 to 0.9949): both arms reach the top of
this objective's range, and the Top-10 AUC difference between them is accumulated before
they do. Under matched tuning on JNK3 the end-state difference is -0.0076 (95 per cent CI
-0.1248 to +0.1206); no comparison is drawn with the published -0.01, because the published
figures are Top-10 AUC and the two quantities are not the same measurement.

The shipped-settings rows move in the other direction. On Albuterol_similarity the
difference is -0.0039 by Top-10 AUC, whose interval contains zero, and -0.0791 (95 per cent
CI -0.1229 to -0.0139) by the end-state summary, whose interval does not. On JNK3 it is
-0.0785 and -0.1214 (95 per cent CI -0.1442 to -0.1006), both excluding zero. The statement
in Section 9.1 that the arms are not separable at the shipped settings is therefore specific
to Top-10 AUC on Albuterol_similarity.


## Section S22. Probability of improvement and performance profiles

Moved from the paper on 30 December for the page limit. No value changed; every number here is the one the paper reported and traces to the same run_ids.

Every difference reported above compares two means. Two further summaries of the same forty
runs, both from Agarwal et al. [16, 17] and computed by `scripts/make_seed_figures.py`, do
not. The probability of improvement is the fraction of the twenty-five pairs that can be
formed by taking one run from each arm in which the A2C run scores higher, with a bootstrap
interval drawn as in Section 8.4. The performance profile is the fraction of each arm's runs
whose Top-10 AUC exceeds a threshold, across all thresholds. Neither introduces a new
measurement or replaces a reported number. Figures S6 to S9 of
`docs/supplementary_tables.md` plot both for both objectives.

On Albuterol_similarity the probability of improvement is 0.440 (95 per cent CI 0.000 to
0.800) at the shipped settings and 0.000 (0.000 to 0.000) under matched tuning. On JNK3 it
is 0.000 (0.000 to 0.000) at the shipped settings and 0.400 (0.000 to 0.800) under matched
tuning. The two conditions at 0.000, in which no A2C run of the five exceeds any REINFORCE
run, are the two whose Top-10 AUC difference has an interval excluding zero: matched tuning
on Albuterol_similarity and the shipped settings on JNK3. In the other two the interval on
this quantity runs from 0.000 to 0.800 at five runs per arm.

## Section S23. Why no graphics processing unit was used

Moved from Methodology 7.6 on 30 December for the page limit. No value changed.

The JNK3 reward is computed by a separate scoring process on the central processing unit,
and the ratio of A2C to REINFORCE wall clock in the two pilot runs, 2.16 on JNK3 against
4.71 on Albuterol_similarity at equal molecule budgets, is consistent with the scoring
process rather than the policy network dominating the JNK3 wall clock. Those are single
runs at a pilot seed and inform the decision rather than reporting a result.

## Section S24. The JNK3 scoring server's port collision, in full

Moved from Methodology 7.7 on 30 December for the page limit. No value changed.

The server is started on the first local port on which nothing is yet listening, beginning
at 8000. A server takes tens of seconds to begin answering, so two jobs that start on the
same compute node inside that window select the same port: one binds it, the other's server
process exits, and the second job then queries the first job's server without any record of
having done so in either job's own log beyond the port number. Two clients sharing a server
therefore receive what two servers would have returned. For wall clock, a shared server
answers two runs instead of one and the jobs sharing a node also share its processor, so
sharing cannot be separated from contention.

## Figure S12. JNK3 at shipped settings, with the published values

`figures/fig1_headline_jnk3.pdf`, from `scripts/make_figures.py --task jnk3`. Moved
from the paper on 30 December for the page limit. Table 1 of the paper carries all
four reproduction cells, so no value left the paper with it.

Original caption: JNK3 at shipped settings, with the published values.** Top-10 AUC (dimensionless) for both algorithms at ACEGEN's shipped settings. Filled markers are our five-seed means with 95 per cent stratified bootstrap intervals over seeds; open markers are the published means with their standard deviations, from Table 1 of [1]. Circles are REINFORCE, squares are A2C. Higher is better. Generated by `scripts/make_figures.py --task jnk3` from `results/run_index.csv`; the underlying run_ids are listed in Section 13. REINFORCE reproduces on JNK3 and A2C does not, the same pattern as on Albuterol_similarity: REINFORCE 0.7616 plus or minus 0.0286 [0.7434, 0.7873] against a published 0.75, and A2C 0.6831 plus or minus 0.0115 [0.6735, 0.6906] against a published 0.74, a shortfall of 0.0569.

## Section S25. The limitations in full

The thirteen items of the paper's Section 11, with the supporting argument that the
page limit removed from each. Same numbering. Moved on 30 December; no value changed.

1. The comparison establishes parity over the four hyperparameters the two
   implementations share, not over the full space each exposes. Six of A2C's
   hyperparameters have no counterpart in REINFORCE's implementation and remained at
   their shipped values.
2. The two algorithms differ as shipped by more than a learned baseline: at least six
   differences separate them, including REINFORCE's experience replay, which A2C's
   implementation does not provide. No tuning-parity experiment can therefore
   attribute the published difference to the baseline alone. Section 9.3 measures the
   replay confound rather than leaving it unquantified, from both directions: removing it
   from REINFORCE, and adding it to A2C through the wrapper of Section S32, which returns
   0.0737 (0.0152 to 0.1323) of the difference against the 0.2698 (0.2177 to 0.3297) the
   same component is worth to REINFORCE. The value at the shipped settings is smaller
   than the published difference of 0.14. Reading the released code against the commit we
   ran found one further difference, in REINFORCE and not in A2C: the replay buffer's
   ranking priority is the reward tensor at the publication-era release and its
   per-molecule maximum here. That reduction is forced and not chosen, because the earlier
   form raises inside the sampler on the first write under the library versions this study
   pins. Whether it functioned under the 2024 versions that produced the published numbers
   is not established. `docs/experimental_design.md` sections 12.10 and 12.11 record both
   comparisons.
3. One of the two published cells did not reproduce and the reason is not established.
   Section 10.1 bounds the candidates and eliminates one of the four. Of the three that
   remain, two concern software versions the published work does not state and which
   cannot be installed under the source repository's own lock file. The third, the
   hardware, is testable on the cluster and was deliberately not tested, because Section 7
   fixes the device for every condition of an objective or none while the shortfall falls
   on one arm; that is a choice, not an impossibility.
4. Eight configurations over four dimensions is a thin search. The sweep selects a
   configuration under an equal budget; it is not an ablation, because every
   configuration varies all four hyperparameters at once. No statement that any single
   one caused the variation reported in Section S26 follows from this design.
5. Top-10 AUC at a fixed budget measures how quickly a high-scoring set is reached. The
   pilot run was still improving at the cutoff, so this study compares speed under a
   budget rather than converged performance. Section S21 of `docs/supplementary_tables.md` measures what that contributes: most of
   the reported difference under matched tuning on Albuterol_similarity is accumulated
   before both arms reach the top of the range.
   The same check makes the shipped-settings difference larger on both objectives.
6. The behavioural comparison in Sections S19 and S20 of `docs/supplementary_tables.md` is an observation, not a test. No
   significance test is applied, several standard deviations are of the same order as
   their means, and the measures are not independent. They also disagree across the two
   objectives. Overlap and internal diversity order the same way on both: the arms agree
   with each other less than seeds of either arm agree among themselves, and A2C is the
   more varied arm. The scaffold count does not, REINFORCE producing fewer distinct
   scaffolds than A2C on Albuterol_similarity and slightly more on JNK3. The claim
   therefore rests on the two measures that agree on both objectives, and the scaffold
   count is reported as a task-dependent observation rather than a property of either
   algorithm.
7. The two tasks belong to different families, one similarity-based and one
   target-based, so the size of any difference is confounded with the type of task. This
   was a deliberate choice of a contrasting pair and is not corrected by the design.
8. Each task ran on one machine and the two tasks on different machines, for the reason
   in Section 7.6. Within a task both algorithms ran on identical hardware, so no
   comparison between the arms is confounded by the machine, but a difference between the
   two tasks cannot be separated from the difference in machine. Software versions were
   identical on both. Nothing here separates an effect of the algorithms from an effect
   of the environment common to both.
9. Wall clock for ten of the 76 Albuterol_similarity runs is anomalous by a factor of
   about 20 relative to the same configurations elsewhere, and the cause is not
   established. Those runs are excluded from timing claims but their scores are retained,
   because they agree with the same configurations at other seeds.
10. The equivalence claim of Section 2 is not supported on JNK3, and Section 9.5 shows
   why: the tuned half-width is 1.7 times the declared margin, so no position of the
   difference, zero included, could have satisfied the test in this condition. The tuned
   interval spans -0.1736 to +0.0692 and contains the declared margin, zero and the
   published difference alike, and five seeds do not separate those readings. The
   configuration was selected on two tuning seeds, as the protocol fixes, so the
   instability is a property of the selection under this protocol and not of a choice made
   after seeing these runs. This is the second drawback Patterson et al. identify in
   two-stage tuning: the procedure is unbiased for the configuration it selects, but it
   carries no account of the uncertainty in the selection itself, so a configuration chosen
   on few seeds may not be the one that performs best on others [18]. Henderson et al.
   report the corresponding effect at this sample size directly, ten runs of one
   configuration split into two groups of five giving distributions that differed
   significantly from each other [13]. Narrowing the interval would need more seeds in that
   cell, which is the measurement this study does not have.
11. The intervals themselves are approximate at this sample size. A percentile bootstrap
   over five values can only place its endpoints at the observed values, so it cannot
   extend beyond the range of the five runs, and Patterson et al. show that common interval
   methods under-cover when the distribution of run performance is skewed or has a long
   tail [18]. Every interval reported here should therefore be read as a summary of the
   spread of five runs rather than as a calibrated 95 per cent statement, and the
   equivalence verdict of Section 9.5, which turns on whether an interval lies inside a
   margin, inherits that approximation.
12. No calibration baseline is reported. Every comparison here is between the two arms or
   against the published values, and no run establishes what Top-10 AUC an untrained or
   randomly initialised generator reaches on either objective, so a reader cannot place the
   absolute values on a scale of their own. Patterson et al. argue for such baselines for
   that reason [18]. The pretrained prior that every run starts from would be the natural
   one, and scoring it without training would be a further run, which the compute closure
   recorded in `docs/run_completeness_audit.md` does not admit. The comparisons reported are
   unaffected, because all of them are between conditions that share that prior.
13. Four of the 72 JNK3 runs failed when a scoring server they did not own was closed
   under them, as Section 7.7 describes, and two further runs that completed had shared a
   server with each other. No score is affected, for the reason given there, but the wall
   clock of a run that shared a server is not interpretable and is excluded from timing
   claims.
14. The harness logs the score of every molecule, the configuration, the seed and the
   timing of each run, but not the critic's own value estimates, which ACEGEN's A2C script
   does not write out and which our wrapper around it does not add. The diagnostic this
   forecloses is the comparison of the critic's predicted return against the return
   actually obtained, which is the direct test of whether A2C's critic overestimated and
   so pushed the advantage in the wrong direction. That test bears on the unexplained
   shortfall of Section 10.1 of the paper, and no run logged here can answer it. Adding the
   estimate to the logged tensors is a change to our own wrapper and not to ACEGEN, so it
   is available to future work at the cost of re-running the A2C cells.

## Section S26. Sensitivity to the four shared hyperparameters, both objectives

Moved from Results on 30 December for the page limit. No value changed.

Across the eight sampled configurations on Albuterol_similarity, the mean over the two
tuning seeds ranged from 0.5123 to 0.9139 for REINFORCE, a range of 0.4016, and from 0.5193
to 0.7669 for A2C, a range of 0.2476. On JNK3 the same configurations ranged from 0.5481 to
0.8540 for REINFORCE, a range of 0.3059, and from 0.5802 to 0.7380 for A2C, a range of
0.1578. The ordering is the same on both objectives: the range is larger for REINFORCE than
for A2C, and on both it exceeds the published difference between the arms on that
objective. The selected configurations were t07 for REINFORCE and t04 for A2C. The eight
configurations with their learning rates and batch sizes, and the score of each under each
arm, are Tables S1 and S9 of `docs/supplementary_tables.md`, drawn as Figures S1 and S2
there; the full draw is in `configs/tuning/draw_seed7.yaml`. These are means over two
tuning seeds and are selection values, not results: they are not comparable with the
five-seed values in Table 1.

## Figure S27. Albuterol_similarity learning curves, all four cells

**This figure returned to the paper on 2 January as its Figure 2**, where it is reproduced
with the published baselines Lab 8 section 2.1 asks a learning curve to carry. It was moved
here on 30 December for the page limit and is kept as a numbered section so that the
references to S27 elsewhere in this document still resolve. The file is
`figures/fig7_learning.pdf`, from `scripts/make_learning_curves.py`, and no value has
changed: every curve ends at its `run_index.csv` value. Each point is the mean over five
seeds with a 95 per cent stratified bootstrap band, computed by calling the benchmark's own
Top-10 AUC function with the budget cut to that point, so the value at the final budget of
10,000 molecules is the value tabulated in Table 1 of the paper. Figure S11 is the JNK3
counterpart and stays here.

## Table S28. Declared ablations and diagnostic, both objectives

Moved from the paper on 30 December for the page limit. No value changed. Reported as
stated at the head of the paper's Section 9. Each row differs from its reference condition
in exactly one respect, so in each ablation and in the addition only `experience_replay`
differs. Every row names its objective, and a row that does not is on
Albuterol_similarity. No row enters the paper's Table 1. The first five are drawn as
Figures S10 and S3; the addition, which was run after those figures were settled, is in
neither, and Section S32 below gives it in full. Every cell is five runs; Lab 8's ablation table also
asks for the median, and Table S17 above gives the median, worst and best seed of each of
these rows along with every other reported cell, from one script, so that no median is
stated twice and the two cannot drift apart.

| Condition | Differs from | Top-10 AUC | Difference from reference |
|---|---|---|---|
| REINFORCE, experience replay removed | REINFORCE default | 0.6151 plus or minus 0.0236 [0.5966, 0.6324] | -0.0752, 95% CI -0.1058 to -0.0427 |
| A2C, ACEGEN's prefetching restored | A2C default | 0.7155 plus or minus 0.0578 [0.6703, 0.7606] | +0.0291, 95% CI -0.0245 to +0.0829 |
| REINFORCE tuned, experience replay removed | REINFORCE tuned | 0.6490 plus or minus 0.0703 [0.5940, 0.6997] | -0.2698, 95% CI -0.3297 to -0.2177 |
| REINFORCE tuned, experience replay removed, JNK3 | REINFORCE tuned, JNK3 | 0.5283 plus or minus 0.1159 [0.4356, 0.6201] | -0.2377, 95% CI -0.3821 to -0.0836 |
| REINFORCE, experience replay removed, JNK3 | REINFORCE default, JNK3 | 0.7068 plus or minus 0.0359 [0.6787, 0.7336] | -0.0548, 95% CI -0.0911 to -0.0198 |
| A2C tuned, experience replay ADDED | A2C tuned | 0.7876 plus or minus 0.0405 [0.7558, 0.8174] | +0.0737, 95% CI +0.0152 to +0.1323 |

## Section S30. Why proximal policy optimization was not run as a third arm

Summarised in the paper's Section 8.2 and recorded here in full. Two reasons, both fixed
before any main run.

First, ACEGEN's shipped PPO configuration at the pinned commit sets `experience_replay:
True`, with a replay batch size of 24 and a buffer of 100. The flag's own comment in the
source reads "If True, the algorithm is PPO+D". PPO and PPOD are separate rows of the
published Table 1 of [1], at 14.65 and 15.80, so running the shipped configuration
corresponds to the PPOD row rather than the PPO row, and which configuration produced the
published PPO row is not established from the repository.

Second, a third arm would add about 20 main runs and 32 matched tuning runs, roughly 52 in
all, whose wall clock on this hardware had not been measured when the decision was taken.

The exclusion is a limit on scope, not a result.

## Section S31. Evidence that the scaled study still behaves meaningfully

The paper's Section 8.8 states that this is a scaled reproduction: two of ACEGEN's 23 MolOpt
objectives rather than all 23. The coursework brief's Section 8 asks a scaled reproduction to
show evidence that the reduced version still behaves meaningfully. These are the values
behind the sentence there. They come from `results/learning_curve_albuterol.csv` and
`results/learning_curve_jnk3.csv`, written by `scripts/make_learning_curves.py --extract`
from molecules already under `results/raw/`, so they need no run that is not in the index.

| Objective | Condition | Arm | At 500 molecules | Final | Rise |
|---|---|---|---|---|---|
| Albuterol_similarity | Shipped settings | REINFORCE | 0.3509 | 0.6903 | +0.3394 |
| Albuterol_similarity | Shipped settings | A2C | 0.3660 | 0.6863 | +0.3203 |
| Albuterol_similarity | Matched tuning | REINFORCE | 0.3990 | 0.9187 | +0.5197 |
| Albuterol_similarity | Matched tuning | A2C | 0.3569 | 0.7139 | +0.3570 |
| JNK3 | Shipped settings | REINFORCE | 0.2618 | 0.7616 | +0.4998 |
| JNK3 | Shipped settings | A2C | 0.2931 | 0.6831 | +0.3900 |
| JNK3 | Matched tuning | REINFORCE | 0.3893 | 0.7660 | +0.3767 |
| JNK3 | Matched tuning | A2C | 0.2896 | 0.7114 | +0.4218 |

Every cell rises, by between 0.3203 and 0.5197, over the budget. 500 molecules is five per
cent of the 10,000-molecule budget and the first point of the grid of twenty that
`make_learning_curves.py` uses.

These early values are NOT a calibration or random baseline and must not be read as one.
Every run begins from the same pretrained GRU prior, so a value at 500 molecules reflects
that prior together with whatever the first updates have done, not an untrained generator.
No run scores the prior alone; that absence is Limitations item 12 of the paper.

## Section S32. Experience replay added to A2C on Albuterol_similarity

Declared in Section 12.12 of `docs/experimental_design.md` on 30 December 2026 and executed
on 1 and 2 January 2027, after the figures of this supplement were settled. It is the
converse of the three removal ablations above: rather than taking the hill-climbing
experience replay out of REINFORCE, it puts one into A2C, whose ACEGEN implementation has
no such branch.

**How it was built.** `src/mine/a2c_with_replay.py` patches the classes that ACEGEN's
`scripts/a2c/a2c.py` imports and then runs that script unchanged through `runpy`, so no
ACEGEN file is edited. It supplies the same three components REINFORCE's own script has: a
`TensorDictMaxValueWriter` buffer ranked on each sequence's maximum reward, a
score-proportional sampler drawing ten molecules per update, and concatenation of the
replayed batch with the fresh one before the loss is averaged. Each replayed molecule's
advantage is recomputed with the live critic rather than reused, since a stored advantage
would be stale with respect to a value function that has since been updated. The wrapper
counts the gradient steps a replayed batch entered and prints the count on exit, and
`src/mine/run_experiment.py` records the run as `failed` when that count is absent or zero,
because such a run is an ordinary A2C run and logging it under this condition would
misdescribe the number.

**What was run.** Six runs, five complete and one failed, all in `results/run_index.csv`.
The five complete runs are `a2c_albuterol_addreplay_tuned_s101b` and `_s102` to `_s105`,
with Top-10 AUC 0.741147, 0.840558, 0.753053, 0.801071 and 0.802366, a median of 0.801071
and a range of 0.099411. Wall clock 4,097.3 to 5,653.0 s a run on the Apple M4 of Section 7.6, and
7.97 hours for the block of six, the failed run included. The failure is `_s101`, which stopped at 5,567 of 10,000 molecules
after 86 gradient steps the replayed batch did enter; its cause, a disagreement over
dimension names between the fresh and replayed batches, and its fix are in
`docs/lab_notebook.md` under 1 January. It supplies no value, and the retry carries a new
run_id because `scripts/run_sweep.py` skips any run_id already in the index.

**What it shows.** Adding the component raised tuned A2C from 0.7139 plus or minus 0.0633 to
0.7876 plus or minus 0.0405, a difference of +0.0737 (95 per cent CI +0.0152 to +0.1323),
and left it 0.1311 (0.0973 to 0.1647) below tuned REINFORCE. The interval on what replay
contributes to A2C does not overlap the interval on what it contributes to REINFORCE at the
same settings, +0.0152 to +0.1323 against +0.2177 to +0.3297, so the component is worth
measurably less to A2C than to REINFORCE. About a third of the 0.2048 difference between the
arms under matched tuning is closed by giving A2C the component, and the rest is not. The
reading this supports is that the component and the algorithm interact: the credit for
REINFORCE's lead does not belong to the buffer alone, which a transfer of the whole
difference would have shown, nor to the algorithm alone, which no movement would have shown.

**What it does not show.** One objective only. The five JNK3 configurations of the same
condition, `a2c_jnk3_addreplay_tuned_s101` to `_s105`, exist and have no runs, for the
reason given in Section 8.6 of the paper: the JNK3 scoring function cannot be installed on
Apple silicon, so those runs need the cluster and were not submitted before compute closed.
`docs/run_completeness_audit.md` records that cell as declared and empty. The difference
between the two contributions is therefore established on Albuterol_similarity and untested
on the control objective, and no claim here extends to it.
