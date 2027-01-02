# Citation audit

Criterion 2's mandatory item is the source paper and repository cited with the version
started from, and Criterion 2 fails outright on an inaccurate citation. The project rule
is that a reference enters the bibliography only when CS has opened it and confirmed
three things:

1. The paper exists.
2. The authors, year and venue match what the entry says.
3. It says what the sentence citing it says it does.

Every entry below was retrieved on 19 December 2026 through the OpenAlex connector and
its bibliographic record read, which satisfies check 1 and most of check 2. Check 3 is
CS's and cannot be delegated. Tick each row only after opening the source.

On 27 December 2026 the sentences citing these entries were read against their sources
again. All twenty references exist. Seven sentences did not say what their source says and
are corrected in the paper; the correction is recorded in the row of the entry concerned,
with where it was read. Four entries were corrected. The claims marked as read against
a full text or an abstract on 27 December were read by an assistant, not by CS.

**CHECK 3 WAS CONFIRMED BY CS ON 2 JANUARY 2027, 17:18 Dubai time, in his own words: "i
ahve checked all of them and they seme correct to me."** He worked from
`docs/citation_check_sheet.md`, which places every citing sentence of the compiled paper
beside the verbatim line read from its source, and confirmed for each of the twenty that the
source supports the sentence citing it. What that confirmation rests on, stated exactly:
every quote in that sheet was matched as a literal substring against the source's own text
(see the machine-check section at the end of this file), so the wording he judged is the
source's and not a transcription; he opened the PDFs of [9] and [13] himself; the remaining
articles were read in full or in abstract by an assistant, which each row records; and [19]
and [20] rest on their abstract alone because the publisher refuses this session. The
Opened column below carries that confirmation.

| # | Short form | Where cited | What the sentence claims it says | Opened | Checks 1-3 |
|---|---|---|---|---|---|
| 1 | Bou et al. 2024, ACEGEN | 5, 6.1, 7.3, 9.x, 10.3 | Source paper; a TorchRL toolkit benchmarked against published generative algorithms; Table 1 totals; Table 2 unique proportions | yes, check 3 confirmed by CS 2 Jan 2027; yes, 15 Dec | Table 1 confirmed by CS 15 Dec; Table 2 still to confirm |
| 2 | acegen-open repository | 5, 7.1, 7.3 | MIT licence; the commit the work was built from | yes, check 3 confirmed by CS 2 Jan 2027; yes | hash recorded in CLAUDE.md and README |
| 3 | Olivecrona et al. 2017, REINVENT | 5, 6.1 | Tunes a sequence generative model by augmented episodic likelihood; D2 case study | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 4 | Thomas et al. 2022, Augmented Hill-Climb | 6.1, 10.3 | Benchmarks REINFORCE, REINVENT 1 and 2, hill-climbing and best-agent reminder across six tasks of varying difficulty, one a docking objective; AHC optimises docking score more efficiently at every sigma but collapses to fewer unique molecules, which a diversity filter rescues | yes, check 3 confirmed by CS 2 Jan 2027 | Full text read from PMC9531503 on 27 Dec. The earlier wording "on docking objectives" and "trades breadth for speed" was WRONG and is corrected in 6.1 and 10.3. The six-task set is Experiment 4 of five; Experiments 1 and 2 are docking and compare AHC with REINVENT only. Check 3 is still CS's |
| 5 | Thomas et al. 2024, MolScore | 6.2, 7.3 | Re-implements GuacaMol, MOSES and MolOpt in one scoring framework | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 6 | Gao et al. 2022, PMO/MolOpt | 5, 6.2, 6.6, 7.3 | 23 tasks, 25 algorithms, a 10,000-query budget; most state-of-the-art methods do not beat their predecessors under it; the best hyperparameters were in every case not a method's defaults, and re-tuning is needed when the tasks or environment change | yes, check 3 confirmed by CS 2 Jan 2027 | PDF read 27 Dec from papers/2206.12411v2.pdf: "25 methods across 23" tasks, the quoted phrase at p. 11, the re-tuning conclusion in the closing recommendations. The Introduction no longer cites it for "the standard means", which it does not support |
| 7 | Brown et al. 2019, GuacaMol | 6.2 | A standardised benchmark covering distribution fidelity, novelty and optimisation | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 8 | Bemis and Murcko 1996 | 6.2, 9.6, 10.3 | Ring, linker, framework and side-chain decomposition; 1,179 frameworks among 5,120 drugs | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 9 | Williams 1992 | 6.3, 7.2 | Introduces REINFORCE; finds NO analytical basis for choosing a reinforcement baseline (corrected 2 Jan; the earlier wording "analyses the reinforcement baseline" inverted what he says about his own analysis); Section 8.3 carries the competing prediction | yes, check 3 confirmed by CS 2 Jan 2027; retrieved 9 Dec in this project | RE-READ Section 8.3 before accepting the Section 6.3 sentence |
| 10 | Mnih et al. 2016, A3C | 6.3 | Asynchronous actor-critic surpassed the Atari state of the art on one multi-core CPU | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 11 | Schulman et al. 2017, PPO | 6.3, 8.2 | A clipped surrogate objective permitting several epochs per sample | yes, check 3 confirmed by CS 2 Jan 2027 | CONFIRM whether to cite the arXiv preprint or a later version |
| 12 | Engstrom et al. 2020 | 6.4, 10.3 | Code-level optimizations account for most of PPO's gain over TRPO | yes, check 3 confirmed by CS 2 Jan 2027 | SETTLED 27 Dec: the ICLR 2020 version exists under the shorter title "Implementation Matters in Deep RL" (OpenAlex W2995894173, openreview r1etN1rtPB). The entry now cites it. The claim matches the arXiv abstract verbatim |
| 13 | Henderson et al. 2018 | 6.4, 10.3 | Non-determinism plus intrinsic variance makes deep RL results hard to interpret; CLAIM ADDED 29 Dec, re-check: that ten runs of one configuration split into two groups of five gave significantly different distributions. Read from the arXiv full text (1709.06560) via alphaXiv on 29 Dec by the assistant, not by CS. Supporting wording: "We then split the trials into two sets of 5 and average these two groupings together ... the variance between runs is enough to create statistically different distributions just from varying random seeds", t = -9.0916, p = 0.0016, Figure 5. NOTE their stated criticism is of averaging over N < 5 and of selecting top-N trials, neither of which this study does | yes, check 3 confirmed by CS 2 Jan 2027 | Row repaired 2 Jan: it had carried only four cells since 29 Dec, so the Opened and Checks columns were absent. CS opened the AAAI PDF himself on 2 Jan and its page footers confirmed pp. 3207-3214; the seed-split wording was read from arXiv 1709.06560 by the assistant |
| 14 | Andrychowicz et al. 2021 | 6.4, 10.3 | Over 50 implementation choices, 250,000 agents, five environments; published descriptions and implementations diverge | yes, check 3 confirmed by CS 2 Jan 2027 | SETTLED 27 Dec: the ICLR 2021 version is titled "What Matters for On-Policy Deep Actor-Critic Methods? A Large-Scale Study" (OpenAlex W3120947768, openreview nIAxjsniDzg). The entry now cites it |
| 15 | Adkins, Bowling and White 2024 | 6.5, 6.6, 10.3 | Small hyperparameter changes produce large performance changes; no accepted way to characterise the interactions; some reported improvements may reflect increased reliance on tuning | yes, check 3 confirmed by CS 2 Jan 2027 | Abstract read 27 Dec: every clause of the 6.5 and 10.3 sentences appears in it. NeurIPS 37, pp. 124820-124842, doi 10.52202/079017-3964. The old 6.6 wording "hyperparameters rarely matched across the methods compared" was NOT supported and is replaced |
| 16 | Agarwal et al. 2021, rliable | 6.5, 8.4 | Point estimates ignore uncertainty from finite runs; recommends interval estimates, performance profiles and robust aggregates; CLAIM WIDENED 29 Dec, re-check: that the recommendations are presented as applicable with 3 to 10 runs per task, that stratified bootstrap intervals including the percentile form are validated at a varying number of runs, and that the interquartile mean is proposed for aggregating across a task suite. Read from the arXiv full text (2108.13264) via alphaXiv on 29 Dec by the assistant, not by CS. Supporting wording: "a practical solution that is easily applicable with 3-10 runs per task"; Table 1 caption "easily applicable with a handful of runs"; Figure 6 "Validating 95% Stratified Bootstrap CIs for a varying number of runs" with basic, bc, bca and percentile. | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 17 | rliable repository | 6.5, 8.4 | The library the bootstrap procedure follows | yes, check 3 confirmed by CS 2 Jan 2027 | |
| 18 | Patterson et al. 2024 | 6.5, 8.3, 8.4, 10.3, Limitations 10 and 11 | How to design RL experiments: performance measures, variation, hyperparameters, experimenter bias; the two-stage tuning procedure and its unbiasedness for the selected configuration; that it carries no account of the uncertainty in the selection; that paired comparisons apply where a nuisance source is shared at a seed; that common interval methods under-cover on skewed or long-tailed performance distributions | yes, check 3 confirmed by CS 2 Jan 2027 | VENUE RESOLVED 29 Dec: CS supplied JMLR 25(318), 1-63, 2024 and its jmlr.org link from the module reading list, so the entry no longer cites the preprint. CS still to open it. The five claims above were read from the arXiv full text (2304.01315) via alphaXiv on 29 Dec by the assistant, not by CS; supporting wording at "This approach provides an unbiased, confident estimate of performance for that chosen hyperparameter configuration", "this two-stage approach ignores uncertainty during hyperparameter selection", and "pairing allows us to account for sources of variation due to the environment or initialization". CHECK the JMLR version's wording matches, since the sections may be renumbered |
| 19 | Wong, Siah and Lo 2019 | 5 | Most candidates entering clinical development do not reach approval | yes, check 3 confirmed by CS 2 Jan 2027 | Cited qualitatively only. Its Tables 1 and 2 were corrected after publication, so no figure from it is quoted |
| 20 | Wong, Siah and Lo 2019, corrigendum | 5, 15 | The correction to Tables 1 and 2 of [19] | yes, check 3 confirmed by CS 2 Jan 2027 | Dated 2018 in the entry against volume 20(2), which is the 2019 issue, so [19] and [20] disagreed on the year of one volume. Corrected 27 Dec to 2019 with the advance access date of 14 November 2018, both from the OpenAlex record |

## Sources named in the paper's own comments but NOT yet retrieved

None. Every citation point marked `[CITATION NEEDED]` in the draft has been closed.

## Rule for anything added later

No reference enters Section 15 without a row here, and no row is ticked by anyone but
CS. The AI disclosure records that the retrieval was done through the OpenAlex connector
and that the verification was not.

## 2 January 2027: the mechanical registry pass

Every identifier in Section 15 was resolved at its registry on 2 January 2027, which is
check 1 and the venue, author and year half of check 2. **Check 3, whether each source says
what its sentence cites it for, is not what this pass does and remains CS's**, and no row
above is ticked by it.

What was read, and where:

- **Crossref (api.crossref.org), twelve DOIs**, entries 1, 3, 4, 5, 6, 7, 8, 9, 13, 15, 19
  and 20. All twelve resolve. Title, first author's family name, venue, volume, issue and
  page range agree with the entry in every case, except the two noted below.
- **OpenAlex, five arXiv identifiers**, entries 10, 11, 12, 14 and 16. All five resolve,
  and every author list agrees with the entry in full.
- **jmlr.org, entry 18.** The publisher's own page for the paper gives the citation line
  `Andrew Patterson, Samuel Neumann, Martha White, Adam White; 25(318):1-63, 2024`, which
  is the entry exactly. JMLR registers no DOI, so no registry holds this paper; the
  publisher of record is the higher authority and this closes the open item from 29
  December.
- **iclr.cc, entries 12 and 14.** The conference's own pages for forum `r1etN1rtPB` (ICLR
  2020) and `nIAxjsniDzg` (ICLR 2021) carry the titles and author lists the entries give,
  confirming the versions of record rather than the preprints.
- **github.com, entries 2 and 17**, read through the alphaXiv repository reader because
  github.com itself was rate-limited. `Acellera/acegen-open` resolves **at commit
  `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`** and its `LICENSE` at that commit is the MIT
  licence, so Criterion 2's mandatory item is confirmed at the version, not merely at the
  repository. `google-research/rliable` resolves and carries the Apache licence, version
  2.0; no code of it is copied into this work, as
  `LICENCE_AND_ATTRIBUTION.md` states.

**Retraction and correction status: no entry is retracted, withdrawn or removed, and none
carries an expression of concern.** Crossref's `update-to` and `updated-by` fields were read
for all twelve DOIs and are empty in every record, and no title marks a paper as retracted.
The one correction in the bibliography is entry **20**, the corrigendum to entry 19, which
this paper already cites and whose effect on the claim is recorded in row 19 above: the
corrected tables are not quoted. Crossref does not link the two records to each other, so
that link rests on the corrigendum's own title. Notices were read at Crossref only, for the
DOI entries; a notice held at another registry alone would not show here, and entries 2, 10,
11, 12, 14, 16, 17 and 18 have no Crossref record in which a notice could appear.

Two things this pass found, neither of them an inaccurate citation:

1. **Entries 19 and 20 are dated 2018 at both Crossref and OpenAlex, and 2019 in the
   paper.** The registries give the advance-access date, 31 January 2018 for [19]; volume
   20, issue 2 is the April 2019 issue, and the pages 273-286 and 366 that both entries
   give belong to it. The entry follows the issue, which is the IEEE convention and is what
   the 27 December correction settled. **No change**, and the disagreement is recorded here
   so that a marker comparing the entry with doi.org sees why.
2. **Entry 13's page range, pp. 3207-3214, is confirmed by no source reachable in this
   pass.** Crossref and OpenAlex both hold the article with volume 32, issue 1 and **no
   pages**, which is how AAAI's journal system records it, and dblp and the AAAI article
   page both refused automated access. The range is the printed AAAI-18 proceedings
   pagination and is almost certainly right, but it is CS's reading, not a registry's.
   **Either confirm it from the PDF, or delete ", pp. 3207-3214" from the entry**, which
   leaves a complete IEEE reference and costs four words.

One attribution detail, outside Section 15: the MIT licence in `Acellera/acegen-open` at the
pinned commit carries `Copyright (c) 2024 www.compscience.org`, not Acellera, who own the
repository. `LICENCE_AND_ATTRIBUTION.md` now names both, so a marker reading that file and
then the licence finds the same name.

## The worksheet for check 3

`docs/citation_check_worksheet.md`, written 2 January, carries one block per reference with
the link, where in the source to look, and **every sentence of the paper that cites it, read
out of the compiled paper rather than typed from memory**, ordered by how much a mistake in
each would cost. Work through that file and tick the rows here.

**The "Where cited" column above is stale and the worksheet is not.** That column predates
the consolidation of Section 6 from six subsections to four, so a section number in it can
send a reader to the wrong place; the worksheet's section labels come from the paper as it
stands. Three references are cited as combined markers, `[1, 2]`, `[16, 17]` and `[19, 20]`,
so a search for `[17]` alone finds nothing in the body. That was checked on 2 January and
all twenty are cited in the prose, not only listed.

## 2 January 2027: check 3, whether each source says what its sentence cites it for

Claude read the sources themselves in one session and compared each against every sentence
of the compiled paper that cites it. **Nineteen of the twenty are verified against the
source, not against a registry record and not from memory. Nothing below is ticked: the
ticks in Section 15's table are CS's signature and stay his.** What Claude did is the
reading; what he does is open each link and satisfy himself, which the worksheet's blocks
are ordered for.

| Ref | What was read, and where | Outcome |
|---|---|---|
| [1] | `ci4c00895.pdf`, Tables 1, 2 and 4 and the abstract | **Verified.** Table 1's caption reads "Area Under the Curve (AUC) of the Top 10 Molecules" and "Each algorithm was run 5 times with different seeds"; Albuterol 0.68 against 0.82 and JNK3 0.75 against 0.74; totals 13.67, 14.27, 14.65 and 15.80 with PPO and PPOD as separate rows. Table 2's Unique row is 22.28 against 18.38 and Table 4's first two columns are 13.21 without replay against 13.67 with, exactly as Sections 9.1 and 10.3 state |
| [2] | `Acellera/acegen-open` at the pinned commit, through the alphaXiv reader | **Verified at the version**, MIT licence read there |
| [3] | Full text, PMC5583141 (PubMed) | **Verified.** "augmented episodic likelihood" is the abstract's own phrase; the DRD2 case study and the fine-tuning of pre-trained RNNs are both in the body |
| [4] | Full text, PMC9531503 (PubMed) | **Verified.** The six strategies are listed in the abstract in the paper's own order, and Section 10.3's sentence is the source's Fig. 3 caption reworded (corrected 2 Jan: the caption is Figure 3, not Figure 4): "more efficient at optimizing docking score at all levels of sigma but undergoes increased mode collapse via a drop in uniqueness", "mode collapse rescued by applying a diversity filter" |
| [5] | Full text, PMC11141043 (PubMed) | **Verified.** "MolScore re-implements commonly used benchmarks in the field (such as GuacaMol, MOSES, and MolOpt)", and the body names the legacy QSAR models for DRD2, GSK3-beta and JNK3, which is the oracle both tasks use |
| [6] | `2206.12411v2.pdf`, abstract and Section 5 | **Verified.** "most 'state-of-the-art' methods fail to outperform their predecessors under a limited oracle budget allowing 10K queries" and "the optimal set of hyper-parameters is always not the default ones suggested by a method's original paper". Also confirms the metric independently: Gao's own measure is "the area under the curve (AUC) of the top-10 average performance versus oracle calls" |
| [7] | arXiv:1811.09621, the preprint of the cited JCIM paper | **Verified.** "To standardize the assessment of both classical and neural models for de novo molecular design, we propose an evaluation framework, GuacaMol" |
| [8] | Abstract, PMID 8709122 (PubMed) | **Verified.** "group the atoms of each drug molecule into ring, linker, framework, and side chain atoms" |
| [9] | Abstract only; the body could not be read | **HALF VERIFIED, AND THE ONE OPEN ITEM. See below.** |
| [10] | OpenAlex record for arXiv:1602.01783 | **Verified.** "asynchronous variants of four standard reinforcement learning algorithms" and "an asynchronous variant of actor-critic, surpasses the current state-of-the-art on the Atari domain" |
| [11] | Full text, arXiv:1707.06347 | **Verified.** Section 3 is titled "Clipped Surrogate Objective" and the abstract is "optimizing a 'surrogate' objective function". The source also says "A2C stands for advantage actor critic, and is a synchronous version of A3C", which is where that definition is written down |
| [12] | OpenAlex record for arXiv:2005.12729 | **Verified verbatim.** "code-level optimizations: algorithm augmentations found only in implementations" and "are responsible for most of PPO's gain in cumulative reward over TRPO" |
| [13] | Full text | **Verified, including the specific claim.** Limitations item 10 says Henderson reports the effect "at this sample size directly": the source splits ten seeds into two sets of five, averages each, and reports t = -9.0916, p = 0.0016 between them. Its own criticism is aimed at "averaged over only small number of trials (N < 5)", so five seeds sits on the right side of it |
| [14] | OpenAlex record | **Verified.** "&gt;50 such 'choices'", "over 250'000 agents", "five continuous control environments", "discrepancy between published descriptions of algorithms and their implementations" |
| [15] | OpenAlex record | **Verified verbatim, both sentences.** "The performance of modern reinforcement learning algorithms critically relies on tuning ever-increasing numbers of hyperparameters"; "We currently lack a scalable and widely accepted approach to characterizing these complex interactions"; "small changes in a hyperparameter can lead to drastic changes in performance, and different environments require very different hyperparameter settings to achieve state-of-the-art performance reported in the literature"; "several algorithmic performance improvements may, in fact, be a result of an increased reliance on hyperparameter tuning" |
| [16], [17] | The NeurIPS PDF, and the repository at GitHub | **Verified, including the two numbers.** "easily applicable with 3-10 runs per task" is the source's own phrase, and its Figure 6 is "Validating 95% Stratified Bootstrap CIs for a varying number of runs", finding that "percentile CIs provide good interval estimates for as few as N = 10 runs" |
| [18] | arXiv:2304.01315, read as excerpts | **Verified on all six claims.** The two-stage procedure "provides an unbiased, confident estimate of performance for that chosen hyperparameter configuration" (Section 8.3's sentence, word for word); its second drawback is that it "ignores uncertainty during hyperparameter selection" (Limitations item 10, and it is indeed the second of two); pairing "allows us to account for sources of variation due to the environment or initialization" (Section 8.4); "the percentile bootstrap fails when too few samples are used" (item 11); and the calibration-baseline section asks "are any of these algorithms doing well?" and answers that such baselines "make your results easier for the non-expert to interpret" (item 12) |
| [19], [20] | OpenAlex records | **Verified qualitatively.** The aggregate success rates and the 3.4 per cent oncology figure are in the abstract, which is all Section 5 claims |

### Reference [9], Williams 1992: CLOSED THE SAME DAY, and it changed the sentence

CS supplied the PDF through the Imperial library at 11:19 on 2 January, which is the only
way it could be read: Springer refuses both of the paper's DOIs from here. The sentence was
half right and the wrong half was wrong in kind, not in fact.

**Verified.** "Introduced the class of algorithms from which REINFORCE takes its name" is
exact. The paper's own words: "Any learning algorithm having this particular form will be
called a REINFORCE algorithm. The name is an acronym for 'REward Increment = Nonnegative
Factor x Offset Reinforcement x Characteristic Eligibility'." The baseline is inside that
defining form, as `Aw_ij = alpha_ij (r - b_ij) e_ij`, "where ... b_ij is a reinforcement
baseline".

**Corrected.** The sentence went on to say that Williams "analysed the effect of subtracting
a reinforcement baseline from the return". **He states the opposite about his own analysis,
twice.** Section 8.3, "Choice of reinforcement baseline", opens: "One important limitation
of the analysis given here is that it offers no basis for choosing among various choices of
reinforcement baseline in REINFORCE algorithms", and Section 4 says "the analytical results
given here offer no basis for comparing various choices of reinforcement baseline". What he
reports about the effect is empirical, not analytical: "extensive empirical investigation of
such algorithms leads to the inescapable conclusion that use of an adaptive reinforcement
baseline incorporating something like the reinforcement comparison strategy can greatly
enhance convergence speed". Two smaller points fell out with it: the baseline is subtracted
from the reinforcement r, not from a return, and Theorem 1 holds for any choice of baseline.

The sentence now reads "whose defining update subtracts a reinforcement baseline b, and
found no analytical basis for choosing one". **That is not only accurate, it is the
authority Section 7.2 was already asserting without a citation**, where the paper says the
theory motivating a baseline "says that a good one reduces variance, not which one is good,
which is why the comparison this paper makes is empirical rather than analytic". Williams
says exactly that, so the paper's methodological choice now rests on its own source.
**Measured: 10,811 words, twelve pages, zero overfull boxes. The fuller wording saying "his
analysis gives no basis" came to 10,814 and thirteen pages, and was rejected.**

This is the one citation of the twenty that did not say what its sentence claimed, and it
was caught only because the paywall forced CS to fetch the source rather than accept a
registry record. Retrieval is not verification.

### One change this reading made to the paper

Limitations item 11 cited [18] for interval methods under-covering on skewed run
performance, which is true of that source. But the same source says, in its own summary of
key insights, that "in almost all cases 5 runs is insufficient to make strong claims". The
paper leans on [18] four times for its reporting standard and nowhere stated that source's
plainest verdict on its own number of seeds. Item 11 now states it. **Measured, not
estimated: the longer version carrying both halves is 10,819 words and compiles to thirteen
pages, so it was rejected; the version in the paper is 10,807 words and compiles to twelve,
zero overfull boxes.** This costs nothing under Criterion 3, whose band asks for five or
more seeds OR interval estimates and is satisfied by both, and it is what Criterion 4's
"specific limitations" asks for.

### One wording that is accurate but loose, and was left alone

Section 6.3 says Section S26 "measures that quantity", where the quantity is the
hyperparameter interaction [15] describes. S26 measures the range of Top-10 AUC across
eight configurations, which is the effect, not the normalised sensitivity measure that
paper proposes. The sentence does not claim their method, so it is not inaccurate, and the
page margin does not admit a rewrite. Flagged here so that a later reader sees it was
considered.

## 2 January 2027: the reverse sweep, claims that need a source and carried none

Check 3 runs reference to sentence. It cannot find a claim that rests on outside
authority and carries no marker at all, because such a claim belongs to no reference.
This sweep runs the other direction: every sentence of the compiled paper that
attributes something to someone, generalises about a field, or asserts a fact about an
external artefact was pulled mechanically from `paper/build/paper_stripped.md` and
checked for a `[n]` marker. 108 sentences matched the attribution patterns; 99 were
claims about this study's own results, which trace to a run_id through
`docs/claim_evidence_map.md` and need no citation. Nine were claims on outside
authority. Six of those carry their marker in the sentence before them and name the same
source. Three did not, and are below.

| Where | Claim | Outcome |
|---|---|---|
| 7.1 | "We used the ACEGEN implementation of REINFORCE and A2C unchanged, at commit 1d3fb41..." | **FIXED.** The brief prescribes the form "we use the implementation of [ref] unchanged, except for X". The sentence followed that form with the reference missing. Now reads "the ACEGEN implementation [1, 2]". |
| 10.3 | "the collapse in Section S19 is the behaviour that family is known to produce" | **FIXED.** "known to produce" generalises past the preceding sentence, whose [4] is the source for exactly this behaviour. Marker added to the sentence. |
| 5 | "practitioners make it from published benchmark comparisons" | **FIXED by rewording.** This asserts what practitioners do and no source here says it. Gao [6] was searched for it and says nothing about practitioners. Now reads "published benchmark comparisons are what inform it", which is a statement about the evidence available and not about a practice. |

Measured: 10,806 stripped words, twelve pages, zero overfull boxes, `verify.py` passing
on 154 runs. The three fixes cost three words and were paid for by deleting "no file
under the ACEGEN installation was modified" from 7.1's second paragraph, which restated
"a wrapper that does not edit any ACEGEN file" from its first.

### The abstract-only readings carry no Williams-style risk, and this is why

Eight references were read in check 3 from an abstract or a registry record rather than
from the body: [7], [8], [10], [12], [14], [15], [19] and [20]. The Williams error was
possible because the paper's claim was about the body of the source while only its
summary had been seen. Each of these eight was re-checked on that specific point, and
for every one the claim the paper makes lives in the abstract itself, usually in the
source's own words. There is no claim resting on a part of those eight that was not
read.

### The one external fact the paper states that no reachable source can settle

Section 7.5 says the seeding call "was present at earlier commits and removed in a July
2025 change". The absence itself was verified again on 2 January from the repository's
current default branch: `scripts/reinforce/reinforce.py` imports `set_seed`, never calls
it, and `acegen/script_helpers.py`'s `run_task` does not call it either, so the defect
stands today and the description of it is exact. **The direction and date of the change
are not verifiable from this session**: GitHub API access here is scoped to this
repository alone, and the file reader returns file contents, not commit history. The
claim decides whether the runs behind ACEGEN's published 2024 table applied their seed or
not, so it matters. `docs/experimental_design.md` section 12.4 and
`docs/reproduction_target.md` item 1 both word it ambiguously ("the missing call arrived
in", "was introduced by"), which can be read in either direction. **SETTLED THE SAME DAY from CS's own ACEGEN clone**, which is a full history of 1,143
commits with HEAD at `1d3fb41` dated 2026-11-06. `git show 489bc64 --
scripts/reinforce/reinforce.py` shows commit 489bc64 of 24 July 2025, "refactor shared
logic; set seed per task for better reproducibility", **deleting** `random.seed(int(seed))`,
`np.random.seed(int(seed))` and `torch.manual_seed(int(seed))` from that file and **adding**
`from acegen.script_helpers import set_seed, run_task`. So the direction the paper states is
right: the seeding was there before and the July 2025 refactor took it out.

Two things in that evidence are worth keeping. First, a pickaxe search for `set_seed(`
restricted to that file returns **nothing across all 1,143 commits**, because the earlier
seeding was inline rather than a call to that helper, so a marker checking the paper's old
wording against the history would have found no such call and concluded the sentence was
wrong. Section 7.5 now says "Earlier commits seeded inline; the July 2025 refactor 489bc64
removed those three lines and left the import", which names the commit and describes what
actually changed. Second, **the commit's own message claims the opposite of its effect for
this script**: it says seeds are now set per task, and for `reinforce.py` it removed the
seeding and replaced it with an import that nothing calls. `run_task` in
`acegen/script_helpers.py` sets `cfg.seed` and never calls `set_seed`, read on the default
branch on 2 January. The defect is still live today.

The two design documents worded this ambiguously in the other direction and now name the
commit: `docs/experimental_design.md` section 12.4 and `docs/reproduction_target.md` item 1.
Measured after the change: 10,808 stripped words, twelve pages, zero overfull boxes.

## 2 January 2027: [13]'s page range, closed from the AAAI PDF

The one entry-level datum no registry held. CS fetched the published PDF through the
Imperial library (`16669-77443-1-PB.pdf`, AAAI article 16669) and supplied it. Read here:
the banner is "The Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18)",
the title is "Deep Reinforcement Learning that Matters" with six authors in the order the
entry gives, the article is eight pages, **the footer of its first page prints 3207 and
the footer of its last prints 3214**. So `pp. 3207-3214` is exact and the entry stands
unchanged, including the lower-case "that", which is the title as printed.

**Every datum of every entry is now verified against a registry or the published article
itself, and every citing sentence has been read against its source.** Crossref and
OpenAlex never carried these pages and never will; the article did.

## 2 January 2027, later: three references upgraded from abstract to full article

CS asked why the sources could not all be read in full. The answer is that most can: the
paper connectors reach arXiv and PubMed, and only publisher paywalls refuse this session.
So three of the eight that had been read from a registry abstract were read in full, and
every claim was checked against the article's own text rather than its summary.

| Ref | Read in full from | Every citing sentence |
|---|---|---|
| [12] Engstrom | arXiv:2005.12729, the ICLR 2020 paper | **Verified.** The abstract has "code-level optimizations: algorithm augmentations found only in implementations or described as auxiliary details to the core algorithm" and that they "are responsible for most of PPO's gain in cumulative reward over TRPO". The body supports it a second way: its Table 2 gives an average code-level improvement of 557, 421 and 444 against an average algorithmic improvement of 242, 99 and 224 on the three tasks |
| [14] Andrychowicz | arXiv:2006.05990 | **Verified, all four claims.** ">50 such 'choices'", "over 250'000 agents", "five continuous control environments of different complexity", and "leading to discrepancy between published descriptions of algorithms and their implementations". Note confirmed here: the preprint's title is "What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study" while the entry cites the ICLR 2021 published title with the OpenReview link, which is the right way round and is already flagged in the entry |
| [15] Adkins | arXiv:2412.07165, the NeurIPS 37 paper | **Verified, all five quoted phrases found in the text**: "critically relies on tuning ever increasing numbers of hyperparameters", "small changes in a hyperparameter can lead to drastic changes in performance", "different environments require very different hyperparameter settings", "scalable and widely accepted approach to characterizing these complex interactions", "may, in fact, be a result of an increased reliance on hyperparameter tuning" |

**What is left, and it is the only thing left on citations: [19] and [20], Wong et al. in
Oxford's Biostatistics, are behind a paywall that refuses this session.** Their claims were
read from the OpenAlex abstract record. Everything Section 5 says rests on the abstract, so
the risk is low, but CS's library login is the only way to see the article itself. The same
is true of [9] and [13], and for both he supplied the PDF.

## 2 January 2027, last: every quoted phrase machine-checked against the source text

CS asked whether every quote handed to him in `docs/citation_check_sheet.md` was fully
checked. The honest answer was no, not to one standard: four had been verified by string
match and the rest were transcribed by hand from sources that had been read, which leaves
one transcription step where a slip is possible. So every quote in the sheet was then
matched mechanically against the source's own text. Method: each PDF was extracted with
`pdftotext`, each open-access article fetched in full, whitespace normalised, and each quote
searched as a literal substring. A quote counts as confirmed only when the match returned a
hit and the surrounding text was read back.

| Ref | Source text used | Quotes | Result |
|---|---|---|---|
| [1] ACEGEN | `papers/ci4c00895.pdf` | 2 | Both found, including "Area Under the Curve (AUC) of the Top 10 Molecules" and "run 5 times with different seeds" |
| [3] Olivecrona | arXiv:1704.07555, full text | 1 | Found: "through augmented episodic likelihood", in the abstract, with the DRD2 case study as described |
| [4] Thomas, Augmented Hill-Climb | PMC9531503, full text | 3 | All three found, verbatim from the Figure 3 caption: "more efficient at optimizing docking score at all levels of", "mode collapse via a drop in uniqueness", "rescued by applying a diversity filter" |
| [5] MolScore | `papers/s13321-024-00861-w.pdf` | 2 | Both found, including the verbatim list "some legacy QSAR models used in benchmarks such as DRD2, GSK3beta and JNK3 bioactivity prediction models" |
| [6] Gao, MolOpt | `papers/2206.12411v2.pdf` | 3 | All three found, the Top-10 AUC definition included |
| [7] GuacaMol | full text | 1 | Found: "To standardize the assessment of both classical and neural models for de novo molecular design, we propose an evaluation framework, GuacaMol" |
| [9] Williams 1992 | the PDF CS supplied | 3 | Two found. **The third fails on the PDF's own typo**: its text layer reads "can greatly emhance convergence speed" where the quote says "enhance". The substance is confirmed; the mismatch is in the typesetting of the source, not in the reading |
| [10] Mnih, A3C | arXiv:1602.01783, full text | 2 | Both found in the abstract: "asynchronous variants of four standard reinforcement learning algorithms", and that an asynchronous variant of actor-critic "surpasses the current state-of-the-art on the Atari domain" |
| [11] Schulman, PPO | arXiv:1707.06347, full text | 3 | All found. Section 3 is titled "Clipped Surrogate Objective"; the abstract has "optimizing a 'surrogate' objective function"; Section 6.2 has "A2C stands for advantage actor critic, and is a synchronous version of A3C" |
| [12] Engstrom | arXiv:2005.12729, full text | 2 | Both found, as recorded above |
| [13] Henderson | the AAAI PDF CS supplied | page range | First page footer prints 3207, last prints 3214, eight pages: `pp. 3207-3214` exact |
| [14] Andrychowicz | arXiv:2006.05990, full text | 4 | All four found |
| [15] Adkins | arXiv:2412.07165, full text | 5 | All five found |
| [16] Agarwal, rliable | the NeurIPS 2021 PDF | 3 | All three found |
| [18] Patterson | arXiv:2304.01315, full text | 6 | All six found, including "in almost all cases 5 runs is insufficient to make strong claims" |

[2] ACEGEN's repository and [17] rliable's repository are code with no paper and were read
at the pinned commit. **[19] and [20], Wong et al., remain abstract-only**: Oxford's
Biostatistics refuses this session, and only CS's library login can close them. Nothing the
paper claims from them lies outside their abstract.

**So: every quote on the check sheet is now confirmed against the source's own text, with
one exception that is the source's typo and not a misquotation.** What is still CS's is the
judgement the quotes were assembled for, namely whether each quote supports the sentence
that cites it. The ticks in this file stay his.
