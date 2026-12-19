# Format and the page limit

The brief sets 6 to 12 pages, two columns, IEEE or equivalent. Fewer than 6 or more than
12 is in the 0-9 band and is binary: no other quality compensates for it. The paper is
written in Markdown, so the conversion and the count are a real task and they belong to
nobody until someone does them.

## The conversion

`bash scripts/to_ieee.sh` writes `paper/build/paper.tex` from `paper/paper.md`. It strips
the HTML drafting comments, which are notes to the author rather than paper content, and
renumbers the brief's element headings as plain LaTeX sections. `paper/ieee_template.tex`
is the IEEEtran wrapper pandoc fills.

No LaTeX distribution is installed on the machine this script was written on, so the
count has NOT been measured. Two routes to measure it:

1. Upload `paper/build/paper.tex` to Overleaf, pick an IEEE template, and read the count.
2. Install MacTeX locally and compile.

Known conversion issue to expect on the first compile: pandoc emits `longtable` for pipe
tables, and `longtable` cannot float inside IEEEtran's two columns. The template loads
`ltablex` as a first pass. Any table too wide for one column has to become a `table*`
spanning both, which is a manual edit per table.

## The length risk, stated before it is measured

As of 19 December, with the Discussion, the Conclusion, Methodology 7.2 and a rewritten
Abstract still to come, `paper/paper.md` holds 9,375 words of prose once the comments and
table rows are removed, plus 12 tables and 4 figures.

Two-column IEEE runs roughly 850 to 1,000 words to the page. That puts the prose alone at
about 10 pages, before the tables and figures, which on this layout typically take a
third of a column to a full column each. The paper is therefore likely to land over 12
pages, and three sections that will add to it have not been written.

This is an estimate and not a measurement, and it must not be treated as one. What it
changes is the order of work: the count should be measured before the Discussion is
written, not after, because the answer decides whether material moves to the
supplementary repository rather than whether it is cut after the fact.

## What moves first if the count is over

In this order, because each moves content without removing evidence from the record:

1. The per-configuration tuning table, Table 3, and its figure. The sweep is a selection
   step at tuning seeds, not a result, and Section 9.3 states its range in the text.
2. The four behavioural tables, 6 to 9. The claim rests on the ordering across three
   measures, which the text states; the full tables belong in the supplementary folder.
3. The two compute tables, 10 and 12. The brief requires compute to be reported, which a
   sentence with the totals satisfies; the per-condition breakdown can be supplementary.
4. The repeatability table, 5, whose three verdicts are each one sentence.

Nothing in this list removes a reported number from the record, because the supplementary
repository is itself a mandatory item and the run index carries every value. What must NOT
move is any table a criterion names directly: the reproduction tables, the tuned
comparison, the ablation, and the JNK3 table.

## Owner

The conversion script and template are written. Compiling, reading the count and deciding
what moves are CS's, and the decision should be taken before the Discussion is drafted.
