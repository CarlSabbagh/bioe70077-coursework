# Option A, drafted in full: Results 9.6 and 9.11 compressed into one subsection

**Status: a draft for CS to accept or reject. It has NOT been applied to `paper/paper.md`.**
Prepared 27 December so that the decision in `docs/page_limit_cut_plan.md` is a yes or no
rather than a piece of work still to do.

## What it costs and what it saves

Results 9.6 is 660 words and Results 9.11 is 575, so 1,235 words of the paper. The
replacement below is 545 words. **The saving is 690 words**, about two thirds of a page at
the 19 December calibration of 900 to 1,000 words a page for prose.

The cut plan estimated about 975 words from this move. It does not reach that. Writing it
out is what showed why: the numbers listed under "what is kept" below are each load-bearing
somewhere else in the paper, and cutting further would mean moving a claim to the
supplement rather than moving a value. That is the line this draft does not cross, and the
figure to plan with is 690.

## What leaves the paper and what does not

**No number leaves the record.** Every per-measure value dropped below is already in
`docs/supplementary_tables.md`, in Tables S3 to S6 for Albuterol_similarity at both
conditions, S10 and S11 for JNK3, and S12 and S13 for the two replay-off conditions, and in
the per-run CSV files the text names. Nothing is deleted anywhere; the paper points at it
instead of repeating it.

**What is kept in the paper**, because the Introduction's contribution 6, Discussion 10.3
and Limitations item 6 rest on it:

- the between-arm value below both within-arm values on all three overlap measures, on both
  objectives, which is the finding itself;
- all five tuned REINFORCE seeds on one scaffold on Albuterol_similarity and each on a
  different one on JNK3, which is the mechanism and the explanation of the widest cell;
- the collapse in generation, 3,001 valid unique molecules of 10,000 and a final-quarter
  unique rate of 0.095, which Discussion 10.3 quotes;
- the scaffold-count reversal between objectives, which Limitations item 6 rests on;
- the split of the collapse by the replay ablation, which is why the paper never says
  replay causes it;
- the two wording guards: that no claim rests on any single measure, and that no
  behavioural measure orders with score.

**What leaves the paper**: the individual Jaccard values, the per-measure standard
deviations, the per-run ranges, the internal diversity figures, and the quarter-by-quarter
unique rates. All are in the supplement.

## The cross-references to repair, if this is accepted

Five, all mechanical, and listed so the edit is not a search afterwards.

| Place | Now reads | Becomes |
|---|---|---|
| Results 9.6, line 717 | "The same comparison on JNK3 is Section 9.11" | deleted, the subsections are merged |
| Results 9.11, line 922 | "the collapse reported for Albuterol_similarity in Section 9.6" | internal to the merged subsection |
| Results 9.11, line 937 | "the Albuterol counterpart of Section 9.6" | internal to the merged subsection |
| Discussion 10.3, line 1079 | "Section 9.6 reports the opposite ordering" | unchanged, 9.6 keeps its number |
| Discussion 10.3, line 1093 | "the collapse in Section 9.6" | unchanged |

Results 9.7 to 9.12 shift up one, to 9.7 to 9.11, and every reference to them moves with
them. `scripts/verify.py` does not check section numbering, so that pass is by hand.

## THE REPLACEMENT TEXT

### 9.6 Behavioural comparison on both objectives

What each arm found, as distinct from how it scored, was computed for the forty default and
tuned runs of both objectives from the molecules already saved under `results/raw/`, by
`scripts/behavioural_overlap.py`, with no additional runs. Five measures were used: Jaccard
agreement between the highest-scoring sets of two runs, by molecule at the top 10 and top
100 and by Bemis-Murcko scaffold at the top 100; the count of distinct scaffolds in a run's
top 100; internal diversity as the mean pairwise Tanimoto distance on 2048-bit ECFP4
fingerprints within that top 100; and the unique-generation rate per quarter of the budget.
All values are in Tables S3 to S6 and S10 to S13 of `docs/supplementary_tables.md` and in
the per-run files named there.

On both objectives, and on all three overlap measures, agreement between the arms is below
agreement within either arm. At shipped settings the arms are not separable by score on
Albuterol_similarity (Section 9.1) and differ by 0.0785 on JNK3 (Section 9.8), and on JNK3
their highest-scoring sets do not intersect at all. The standard deviations of several of
these measures are of the same order as their means, so the ordering is carried by its
consistency across the three measures and not by any one of them.

One measure runs the other way between objectives. In the top 100, REINFORCE produced 2.8
plus or minus 2.0 distinct scaffolds against A2C's 17.4 plus or minus 6.6 on
Albuterol_similarity, and 83.0 plus or minus 5.2 against 75.4 plus or minus 8.4 on JNK3.
Scaffold concentration is therefore a property of REINFORCE on an objective and not of
REINFORCE.

In the tuned condition, where REINFORCE leads by 0.2048 on Albuterol_similarity
(Section 9.2), it generated 3,001 plus or minus 289 valid unique molecules of a
10,000-molecule budget against 9,402 to 9,522 for the same algorithm at shipped settings,
its final-quarter unique-generation rate fell to 0.095 against A2C's 0.929, and all five
seeds reached their top 100 on the same single scaffold. On JNK3 the same collapse occurs
and each seed reaches a different scaffold, every within-REINFORCE Jaccard index being
0.000, with the per-run scaffold count ranging from 1 to 78 and valid unique molecules from
759 to 7,017. Across those five runs no behavioural measure orders with score, the
correlations being -0.09, +0.50 and +0.39 over five runs, and no claim is made that the
degree of collapse determines the score.

Removing experience replay from the tuned condition (Section 9.4) separates the collapse in
two on Albuterol_similarity: the exploration shutdown and the agreement between seeds
return towards their shipped-settings values, while the narrow scaffold focus does not, so
the collapse is not attributed to replay alone. On JNK3 most of the scaffold breadth
returns and there was no between-seed agreement for the ablation to remove. Several
standard deviations in this comparison exceed their means and no claim rests on any one of
them.

For comparison with the published behavioural evidence, Table 2 of [1] reports the
proportion of unique molecules summed over the 23 MolOpt tasks as 22.28 plus or minus 0.10
for REINFORCE against 18.38 plus or minus 0.50 for A2C. That is a whole-run proportion over
all tasks; the quantities here are per-task and, for the scaffold count and internal
diversity, restricted to the top 100.
