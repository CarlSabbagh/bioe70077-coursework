# Claim and evidence map

Section 7 of the coursework brief asks the paper to be drafted "from an outline listing, for
each section, your intended claims and the evidence behind each", and Stage 4 of the support
site repeats it. This is that listing, kept after drafting so that any reader can check the
paper against it rather than take the prose on trust.

How to read a row. **Claim** is what the paper asserts, in the paper's own words where they
are short enough. **Evidence** is the object a reader goes to. **Traces to** names the rows
of `results/run_index.csv` the number comes from, as `task | condition | algorithm`, or the
reference, or the file where a declaration was fixed before the runs.

`scripts/check_claim_map.py` checks this file against the paper, the supplement and the run
index on every run of `scripts/verify.py`: every number here must appear in the paper, every
section and supplementary object named here must exist, and every `task | condition |
algorithm` triple must exist in the index. A claim whose evidence moves breaks the check.

Three kinds of row carry no run: a **declaration** fixed in advance, a **citation** to the
literature, and a **limit**, which states what the evidence does not establish. They are
marked as such and are as much a part of the record as the measured rows.

## Abstract (element 3) and Introduction (element 5)

Every claim in these two sections is made again, with its interval, in the section named.
Nothing is asserted in the Abstract or the Introduction that is not measured below.

| Claim | Evidence | Traces to |
|---|---|---|
| A published benchmark ranks algorithms at each algorithm's own default settings, which differ | Section 8.2 and Table S16, built from the committed configs | `configs/`, [1] |
| The two shipped configurations share four hyperparameters and differ in at least six respects | Table S16 | `configs/` |
| 154 runs, five seeds per condition, a fixed budget of 10,000 scored molecules | Section 9 head, Table S8 | every row of `results/run_index.csv` |
| REINFORCE reproduced on both objectives, A2C on neither, falling short by 0.1337 and 0.0569 | Table 1, Figure 1 | Albuterol_similarity and JNK3 \| default \| reinforce and a2c |
| The published gap of 0.14 was absent, at -0.0039 (-0.0384 to 0.0354) | Table 1, Section 9.2 | Albuterol_similarity \| default \| both arms; [1] for 0.14 |
| Matched tuning reversed rather than narrowed: REINFORCE ahead by 0.2048 (0.1526 to 0.2548) | Section 9.2, Figure 1 | Albuterol_similarity \| tuned \| both arms |
| On the control objective tuning moved the arms by 0.0044 | Section 9.9 | JNK3 \| default and tuned \| reinforce |
| Experience replay is worth 0.2698 (0.2177 to 0.3297) | Section 9.4, Table S28 | Albuterol_similarity \| ablation_noreplay_tuned \| reinforce |
| The tuning span within one arm exceeds the published between-arm difference by 1.8 to 2.9 | Section 10.2, Figure S1, Figure S2, Section S26 | Albuterol_similarity \| tuning \| both arms |

## Related work (element 6)

| Claim | Evidence | Traces to |
|---|---|---|
| Reinforcement learning over a pretrained generator is an established means of steering it | Citation | [3] |
| Benchmarked generative methods reach their best scores at settings other than their defaults | Citation | [6] |
| Reported algorithmic improvements in RL may instead reflect greater reliance on tuning | Citation | [15] |
| Implementation choices, not the algorithm, can carry a reported improvement | Citation | [12], [14] |
| Seed variation alone can produce statistically different distributions | Citation | [13] |
| Stratified bootstrap intervals are applicable with a handful of runs per task | Citation | [16] |
| Two-stage tuning gives an unbiased estimate for the configuration chosen, but ignores the uncertainty in choosing it | Citation | [18] |

## Methodology (element 7)

| Claim | Evidence | Traces to |
|---|---|---|
| ACEGEN is used unchanged except for two declared fixes, which are wrappers and not edits | Section 7.1, Section 7.5 | `src/mine/seeded_acegen.py`, `LICENCE_AND_ATTRIBUTION.md` |
| Experience replay keeps the best-scoring molecules found so far and re-weights them into the gradient | Section 7.2, read from the source at the pinned commit | ACEGEN `reinforce.py` at `1d3fb419` |
| The reward is the MolOpt objective's score and the metric is Top-10 AUC | Section 7.3 | MolScore, [1] Table 1 caption |
| Two machines were used and the difference is declared, not hidden | Section 7.6, Table S8 | `hardware` column of `results/run_index.csv` |
| Determinism holds on both machines and both arms | Section S18 | both tasks \| repeat_check \| both arms |

## Experimental design (element 8)

| Claim | Evidence | Traces to |
|---|---|---|
| The hypothesis was fixed before any main run | Declaration | `docs/experimental_design.md` section 2 |
| The reproduction rule, that a cell reproduces when the published mean falls inside our default interval, was fixed before the runs | Declaration | `docs/reproduction_target.md` |
| Both arms received the same eight configurations, drawn once under a recorded sampler seed, the same trial count and the same per-trial budget | Section 8.3, Section S26 | both tasks \| tuning \| both arms |
| The four tuned hyperparameters were forced, not chosen: only four appear in both implementations | Table S16 | `configs/` |
| The equivalence margin of 0.07 was fixed before any JNK3 run, from the published standard deviations | Declaration | `docs/experimental_design.md`, [1] |
| Intervals are percentile stratified bootstrap intervals over seeds, 10,000 resamples, sampler seed 20261216, each difference resampling the two conditions independently | Section 8.4 | `scripts/make_figures.py` |
| Two of 23 objectives were run, the reduction applies to every condition of both arms, and the reduced study still behaves meaningfully | Section 8.8, Section S31, Figure 2, Figure S11 | `results/learning_curve_albuterol.csv`, `results/learning_curve_jnk3.csv` |
| Four JNK3 tuning runs failed, are retained with status `failed`, and support no reported value | Section 8.7, Section 9.8 | JNK3 \| tuning \| both arms |

## Results (element 9)

| Claim | Evidence | Traces to |
|---|---|---|
| REINFORCE reproduced on Albuterol_similarity, +0.0103 against the published 0.68 | Table 1 | Albuterol_similarity \| default \| reinforce |
| A2C did not, -0.1337 against the published 0.82 | Table 1, Figure 1 | Albuterol_similarity \| default \| a2c |
| Matched tuning raised REINFORCE by 0.2285 (+0.2015 to +0.2584) and A2C by 0.0276 (-0.0291 to +0.0844) | Section 9.2 | Albuterol_similarity \| default and tuned \| both arms |
| After matched tuning REINFORCE leads by 0.2048 (0.1526 to 0.2548) | Section 9.2, Figure 1 | Albuterol_similarity \| tuned \| both arms |
| Removing replay from tuned REINFORCE lowers it from 0.9187 to 0.6490, a difference of 0.2698 | Section 9.4, Table S28, Figure S10 | Albuterol_similarity \| tuned and ablation_noreplay_tuned \| reinforce |
| With replay removed the arms differ by -0.0650 (-0.1426 to +0.0066) and are not separable | Section 9.4 | Albuterol_similarity \| ablation_noreplay_tuned \| reinforce; Albuterol_similarity \| tuned \| a2c |
| The same component is worth 0.0752 (0.0427 to 0.1058) at the shipped settings, a factor of 3.6 | Section 9.4, Table S28 | Albuterol_similarity \| ablation_noreplay \| reinforce |
| Restoring prefetching moved A2C by +0.0291 (-0.0245 to +0.0829), which does not exclude zero | Section 9.4, Section 10.1 | Albuterol_similarity \| diag_prefetch \| a2c |
| REINFORCE reproduced on JNK3, +0.0116; A2C did not, -0.0569 | Table 1, Figure S12 | JNK3 \| default \| both arms |
| The JNK3 difference at the shipped settings is -0.0785 (-0.1045 to -0.0580) against a published -0.01 | Section 9.8 | JNK3 \| default \| both arms; [1] |
| Matched tuning moved REINFORCE by +0.0044 (-0.1178 to +0.1251) and A2C by +0.0283 (+0.0036 to +0.0509) on JNK3 | Section 9.9 | JNK3 \| default and tuned \| both arms |
| The equivalence claim at 0.07 is not supported: the difference is -0.0546 (-0.1736 to +0.0692) | Section 9.9, Figure 3 | JNK3 \| tuned \| both arms |
| The failure is a failure to demonstrate equivalence, not a demonstration of a difference | Limit, stated in Section 9.9 | the same interval, which contains zero and the published -0.01 |
| One cell carries that width: standard deviation 0.1539, five times the cell beside it and thirteen times the tightest, 0.0115 | Table 1, Figure 3, Table S17 | JNK3 \| tuned \| reinforce; JNK3 \| default \| a2c |
| Two low seeds carry it: the mean 0.7660 lies 0.0646 below the median 0.8306, where no other cell of Table 1 separates them by more than 0.0170 | Figure 3, Table S17 | all eight cells of Table 1 |
| On JNK3, removing replay from tuned REINFORCE is worth -0.2377 (-0.3821 to -0.0836), overlapping the Albuterol value | Section 9.9, Table S28, Figure S3 | JNK3 \| ablation_noreplay_tuned \| reinforce |
| Probability of improvement is 0.000 for exactly the two conditions whose difference excludes zero | Section S22, Figures S6 and S7 | both tasks \| default and tuned \| both arms |
| Every comparison recomputed under the repository's top-100 convention changed no conclusion | Section S21 | every reported run |

## Discussion (element 10)

| Claim | Evidence | Traces to |
|---|---|---|
| The A2C shortfall is systematic, not incidental: a pilot seed outside the reported set scored 0.6814 and every reported seed lies below the published mean | Section 10.1, Table S17 | Albuterol_similarity \| pilot \| a2c; Albuterol_similarity \| default \| a2c |
| An explanation resting on the environment as a whole is excluded, because REINFORCE reproduced in the same environment | Section 10.1 | both tasks \| default \| reinforce |
| Three candidate causes survive and none can be tested here | Limit, stated in Section 10.1 | no run; the commit behind [1] is not published |
| We do not identify the cause of the A2C shortfall | Limit, stated in Section 10.1 and the Conclusion | no run |
| The lead belongs to REINFORCE as ACEGEN ships it, not to the policy-gradient update | Section 9.4 ablation, read in Section 10.2 | Albuterol_similarity \| ablation_noreplay_tuned \| reinforce |
| Within one arm the eight configurations span 0.4016 for REINFORCE and 0.2476 for A2C | Section 10.2, Section S26 | Albuterol_similarity \| tuning \| both arms |
| Our own parity is bounded: tuning each arm over its own full space might order them differently | Limit, Limitations item 1 | no run |
| The prediction was committed before any JNK3 run and resolved toward the objective-independent class on its first limb only | Declaration and Section 10.4 | `docs/experimental_design.md` sections 12.6 to 12.11 |
| Our ablation is the converse of ACEGEN's own, which reports 13.21 without replay against 13.67 with | Citation and Section 10.3 | [1] Table 4 |
| Five seeds is inside the range the interval method's own authors state | Citation and Section 10.3 | [16] |
| The widest cell instantiates a named pitfall of two-stage tuning | Citation and Section 10.3 | [18] |

## Limitations (element 11)

Every item of Section 11 is a limit row: it states what the evidence does not establish, and
none of them rests on a run of its own. The two that readers reach for first:

| Claim | Evidence | Traces to |
|---|---|---|
| A percentile bootstrap over five values cannot place an endpoint outside the observed range, so the intervals summarise five runs rather than being calibrated | Limit, item 11 | [18] |
| No run establishes what Top-10 AUC an untrained generator reaches, so no calibration baseline is reported | Limit, item 12 | no run; every condition shares the same prior |
| The critic's value estimates were not logged, so whether A2C's critic overestimated returns cannot be tested from these raw results | Limit, item 14 | no run; the estimate is absent from every logged tensor |

## What this map does not do

It does not verify the citations. Opening each reference and checking that it says what the
sentence cites it for is recorded separately in `docs/citation_audit.md` and is not done
here.
