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

## What was measured afterwards, 2 January

Three cuts were applied on a copy and compiled, on top of the paragraph above:

1. The shortened navigation sentence (above).
2. Section 12.6's reading compressed from 90 words to about 60, keeping the pre-registration
   and the wording discipline.
3. The prefetch diagnostic paragraph of 9.4 deleted. Its values are in Table S28, and Section
   10.1 states the diagnostic itself with its interval (+0.0291, -0.0245 to +0.0829), so
   nothing is orphaned.

Result: 10,860 stripped words, still **13 pages**, with page 13 down from 102 words to 59,
zero overfull boxes. The body ends mid-column and the bibliography reflows in whole entries,
so 59 words of capacity is the gap that remains.

Also measured and reverted: shrinking `fig1_headline` from 1.92 in to 1.80 in moved the page
count and page 13's word count by nothing, unlike the 12.8 pt shrink of 30 December. A
smaller figure does not always buy a page.

## The last 60 words, which is Carl's call

Every remaining candidate in 9.4 carries a number or a declaration. The two nearest to
restatement are:

1. **Section 10.2's opening, about 40 words.** It restates Section 9.2 verbatim: matched
   tuning raised REINFORCE by 0.2285 (0.2015 to 0.2584) and A2C by 0.0276 (-0.0291 to
   0.0844). A Discussion may point at the Results for the figures rather than repeat them,
   but Janan's own papers restate the headline number in the discussion, so this is a
   presentation judgement and not a free cut.
2. **The factor-of-3.6 sentence in 9.4, about 20 words of its 55.** The sentence is
   mechanism evidence and Section 10.2 rests on it, so only its restated means can go, not
   the factor itself.

Neither is free. The zero-cost alternative is that the condition and its runs are now named
and explained in `docs/run_completeness_audit.md`, which is what Criterion 5's five lost
marks were about, while the paper says nothing of the result.
