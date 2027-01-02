# Draft insertion for Results 9.4: A2C GIVEN the hill-climbing replay

NOT APPLIED to paper/paper.md. Design section 12.12; runs
`a2c_albuterol_addreplay_tuned_s101b` and `_s102` to `_s105`, logged 1 and 2 January 2027.

MEASURED COST, not estimated. Baseline 10,824 stripped words and 12 pages. With the
paragraph below plus the shortened navigation sentence: 10,915 words, **13 pages, with 102
words on page 13**, zero overfull boxes. So applying it needs about 91 further words out,
or a figure height change, which past experience says is the stronger lever.

## The paragraph, to follow the replay ablation paragraph of Section 9.4

The converse test, declared in Section 12.12 before it was run, gave A2C the same hill
climber through a wrapper that leaves every ACEGEN file unchanged and recomputes each
replayed molecule's advantage with the live critic. It raised tuned A2C from 0.7139 to
0.7876 plus or minus 0.0405 [0.7558, 0.8174], a difference of 0.0737 (95 per cent CI 0.0152
to 0.1323), and left it 0.1311 (0.0973 to 0.1647) below tuned REINFORCE. The two intervals
on what replay contributes do not overlap, so the component is worth measurably less to A2C
and does not transfer between the algorithms.

## The shortened navigation sentence that opens 9.4, which pays for part of it

Table S28 of `docs/supplementary_tables.md` gives the ablations, the addition and the
diagnostic with their intervals, drawn as Figures S10 and S3. Each changes one thing, every
value is stated below, and none enters Table 1.

## Where the remaining words could come from, for Carl to choose

1. Shrink `fig1_headline_jnk3.pdf` from 1.92 in to about 1.75 in. On 31 December a 12.8 pt
   shrink of the same figure moved page 13 from 102 words to 40. It must be re-rendered and
   looked at afterwards, because a shorter frame once put the seed-count note on the data.
2. Compress the closing paragraph of 9.4, which states Section 12.6's reading at 90 words
   and can say the same in about 60 without losing the pre-registration or the wording
   discipline.
3. Move the prefetch diagnostic paragraph of 9.4 to the supplement, where Table S28 already
   carries its values and Section 10.1 already discusses it. About 45 words.

Options 2 and 3 together are about 75 words and need no figure re-rendering.
