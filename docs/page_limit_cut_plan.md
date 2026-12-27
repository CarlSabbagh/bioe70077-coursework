# The page-limit cut plan, 27 December 2026

Written by Claude at my request. See AI_USE.md. This document decides nothing: it
measures the problem and sets out the options. Which option is taken is mine.

## The measurement

Stripped of drafting comments (`bash scripts/to_ieee.sh`, then
`wc -w paper/build/paper_stripped.md`), the paper is **12,162 words** today, against
10,506 on 21 December and 9,299 after the 19 December supplementary split.

Four things are still unwritten, and each is required:

| Section | Now | Needs |
|---|---|---|
| Methodology 7.2, the problem formulation | absent | ~400 |
| Discussion 10.1, why A2C did not reproduce | 116, notes only | ~300 more |
| Discussion 10.2, what matched tuning shows | 43, notes only | ~350 more |
| Conclusion | absent | ~400 |
| **Total to add** | | **~1,450** |

So the paper is heading for about **13,600 words**.

## The target, from the only two compiles that have ever been measured

19 December, 10,403 words with twelve tables and no figures: **13 pages**. The same file
with eight tables moved to the supplement, 9,299 words: **11 pages**. 21 December, 10,506
words with five tables and the three figures embedded: **13 pages**, of which page 13 held
143 words of references.

Reading across those three points, 12 pages with the current five tables and three figures
is about **9,600 words**.

**The cut required is therefore about 4,000 words, which is a third of the paper.** A trim
does not reach that. This needs a structural decision, and the limit is binary: over 12
pages is the 0 to 9 band whatever else is right.

## What must not be cut

- **10.3, Comparison with the literature, 681 words.** This is where Criterion 4's
  comparison with the literature lives, and it draws four comparisons.
- **The four unwritten sections.** 7.2 carries a whole band of Criterion 2. Writing them
  short to save space trades a certain loss for an avoided one.
- **Any number traceable to a run_id**, unless it moves to the supplementary document with
  a pointer in its place. Nothing leaves the record.
- **9.9 and 9.10**, the JNK3 equivalence test and sweep, below 500 and 112 words. The
  second half of the study was built for 9.9.

## Where the words are

| Section | Words |
|---|---|
| 11. Limitations | 1,095 |
| 5. Introduction | 724 |
| 9.4 Ablation: experience replay | 685 |
| 10.3 Comparison with the literature | 681 |
| 9.9 JNK3 under matched tuning | 672 |
| 15. References | 655 |
| 9.6 Behavioural comparison at matched score | 654 |
| 9.11 Behavioural comparison on JNK3 | 571 |
| 9.8 JNK3: reproduction at the shipped settings | 483 |
| 9.12 Robustness of the reporting convention | 460 |
| 9.5 Repeatability | 370 |
| 7.6 Computational requirements | 363 |
| 9.1 Reproduction of the published results | 317 |
| 7.7 The JNK3 scoring server | 259 |
| Everything else, 29 sections | 3,183 |

## The safe trim: about 2,600 words, no content leaves the paper

Each of these shortens prose around a claim the paper keeps.

| Section | Now | Target | Saves | What goes |
|---|---|---|---|---|
| 11. Limitations | 1,095 | 650 | 445 | Items 2, 3 and 5 grew by about 600 words on 26 December when three checks were written into them. Each needs its finding in two sentences, not eight, with the detail already in `docs/experimental_design.md` sections 12.9 to 12.11. |
| 9.4 Ablation | 685 | 420 | 265 | The Albuterol learning-curve figure replaces several sentences describing the shape of training. |
| 9.12 Robustness | 460 | 180 | 280 | Table 4 to the supplement, four numbers kept in prose. I said when I wrote this that it goes first if the budget bites. |
| 9.8 JNK3 reproduction | 483 | 380 | 103 | Per-seed description that Table 1 already carries. |
| 9.5 Repeatability | 370 | 260 | 110 | The five pairs are in Table S2; the paper needs the verdict. |
| 7.6 Compute | 363 | 220 | 143 | Per-block wall clock is Table S8. |
| 7.7 JNK3 scoring server | 259 | 170 | 89 | The declared difference, not its history. |
| 5. Introduction | 724 | 600 | 124 | The six contributions are one sentence each; three run to two. |
| 6.1 to 6.6 Related work | 1,050 | 930 | 120 | Tightening, no theme or citation dropped. |
| 9.1, 9.2, 8.2, 8.3, 7.5, Abstract | 1,484 | 1,300 | 184 | Tightening. |
| **Total** | | | **~1,863** | |

**MEASURED, 27 December: the safe trim delivered 476 words, not 2,000 to 2,600.** The
estimate above was wrong and is left in place rather than quietly corrected. Compressing
prose that is already tight yields 10 to 15 per cent of a section, not a third, so the
table's targets were not reachable without cutting claims. The paper now stands at 11,980
words. The structural decision below therefore carries almost all of the roughly 4,000
words rather than about half of it.

## The decision, and it is mine to make

**Option A, recommended. Move the behavioural comparison's detail to the supplement and
keep its finding in the paper.** Sections 9.6 and 9.11 are 1,225 words between them. The
tables are already in the supplementary document as S12 and S13. Replace both with one
compressed subsection of about 250 words carrying what the finding actually is: that the
arms score within 0.08 of each other at the shipped settings while their best molecules
barely intersect, that the tuned REINFORCE lead comes with a collapse onto one scaffold on
Albuterol_similarity and a different scaffold per seed on JNK3, and that the scaffold count
reverses between objectives. **Saves about 975 words.** Introduction contribution 6 is
reworded to point at the supplement. The cost is that Criterion 4's "explains why the
results occurred" rests on a shorter passage, so the compression has to keep the mechanism
and drop only the per-measure values.

**Option B. Drop a results subsection entirely.** Cheaper to execute and worse: every
subsection in Section 9 is either a reproduction claim, an ablation, or a declared
diagnostic, and removing one removes a number from the paper rather than moving it.

**Option C. Accept 13 pages.** Not an option. The limit is binary.

Option A plus the safe trim reaches about 3,000 to 3,600 words against a requirement of
about 4,000. The remainder comes from the compile itself: the real page count may differ
from this estimate in either direction, and the first thing to do is measure it rather than
cut to an estimate.

## The order

1. Compile the current file on Overleaf and read the page count. Everything below is an
   estimate until that number exists.
2. Take the safe trim, which needs no decision.
3. Decide Option A or B.
4. Then write 7.2, then 10.1 and 10.2, then the Conclusion, then the Abstract.
5. Recompile and read the PDF rather than counting pages. The 21 December compile had
   numbers clipped off the page edge, which only reading the PDF found.
