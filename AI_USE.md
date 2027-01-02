# Generative AI use log

Required by the coursework brief, Section 14, in both the paper's Acknowledgements and
the README. Append entries as they happen. Do not reconstruct at the end.

The brief's required statement form:
"I used [tool name and version] ([publisher], [URL]) to [purpose]. I confirm that the
submitted work is my own and that every reported result comes from my own logged runs."

Agents, plugins and MCP servers are each disclosed separately by name, who built them,
where obtained, and which part of the work they did.

## Tools

- Claude, Opus family, most recently Claude Opus 5 (Anthropic, https://claude.ai)
  Used for: teaching the reinforcement learning theory behind the Methodology, drafting
  and revising the text of the paper, checking the draft against the marking criteria,
  and auditing the repository against the coursework brief.
  First used: 4 December 2026.
  TO CONFIRM BY CS: the exact model version of the earlier conversations in this
  project. Only the most recent sessions are recorded as Opus 5.

- Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code)
  Used for: the entries below, one per piece of work.
  First used: 14 December 2026.
  - 14 December 2026: installed ACEGEN on my Mac and checked it with two 256-molecule
    test runs (REINFORCE and A2C on Albuterol_similarity). These are not results.
  - 14 December 2026: recorded the ACEGEN commit in CLAUDE.md and README.md.
  - 14 December 2026: wrote src/mine/run_experiment.py, which runs ACEGEN and logs each
    run, and configs/reinforce_albuterol_pilot_s900.yaml, the pilot's settings.
  - 14 December 2026: found that ACEGEN's REINFORCE script never applies its random
    seed, and wrote src/mine/seeded_acegen.py to apply it without editing ACEGEN.
  - 14 December 2026: tested these scripts with runs of up to 1,280 molecules saved
    outside this repository. These are not results.
  - 14 December 2026: drafted the lab notebook entry for reinforce_albuterol_pilot_s900
    from the run's log and our conversation, including its interpretation.
  - 14 December 2026: found that A2C runs with the same seed also differed, because
    ACEGEN draws its mini-batches in background threads. Changed seeded_acegen.py to
    stop that, and wrote configs/a2c_albuterol_pilot_s900.yaml.
  - 15 December 2026: taught me experience replay, the resolution problem in the JNK3
    band, and the reproduction-target question; drafted docs/experimental_design.md
    sections 1, 2.1, 2.2, 4, 6, 8, 9, 10 and 12 and docs/reproduction_target.md from
    those decisions, and wrote this entry and the lab notebook entry design_settled.
    The four decisions themselves are mine. No experimental number in either document
    comes from anywhere but my own logged runs.
  - 15 December 2026: wrote scripts/make_configs.py, which generates the 91 committed
    config files from the protocol in the experimental design, scripts/run_sweep.py,
    which runs a block of them through run_experiment.py and skips any already logged,
    and scripts/select_tuned_config.py, which applies the pre-declared selection rule to
    the logged trials and writes the tuned configs. Also changed run_experiment.py to
    record trial_id in the run index. I run every experiment myself; these scripts only
    start runs and never produce a number.
  - 15 December 2026: fixed run_experiment.py, which refused any config in a subfolder of
    configs/. Found by my own smoke run, not by the assistant.

## Connectors (MCP servers)

Fill in version or access date, and the specific part of the work each did.

- OpenAlex (OpenAlex, https://openalex.org)
  Used for: finding papers citing ACEGEN, locating a documented limitation,
  verifying bibliographic records. Every entry of `docs/citation_audit.md` was retrieved
  through it.
  First used: 19 December 2026, recorded in `docs/lab_notebook.md` that evening.

- alphaXiv (alphaXiv, https://www.alphaxiv.org)
  Used for: full text of arXiv papers; reading the ACEGEN repository's configuration
  files to record published hyperparameters. On 15 December 2026 it read
  scripts/reinforce/reinforce.py, scripts/a2c/a2c.py and the three config_denovo.yaml
  files, which established what ACEGEN's experience replay actually does, that A2C has
  no replay branch, and that the shipped PPO config is labelled PPO+D. Those readings
  were of the repository's default branch, not of commit 1d3fb41.
  First used: 15 December 2026

- PubMed (US National Library of Medicine, https://pubmed.ncbi.nlm.nih.gov)
  Used for: retrieving the full text of Thomas et al. 2022 from PMC9531503 during the
  citation pass, which corrected two sentences citing it.
  First used: 27 December 2026.

- SciSpace (SciSpace, https://typeset.io)
  Used for: literature search for Related Work.
  TO CONFIRM BY CS: whether this was used at all. Nothing in this repository records a
  result that came from it. A tool listed but not used must be removed from this list.

- Lacuna Research (Tiptree Systems, https://lacuna.run)
  Used for: machine learning literature search on policy gradient tuning sensitivity.
  TO CONFIRM BY CS: as above.

## Plugins and skills

- Research Desk (community plugin, obtained from the Claude plugin directory)
  Skills used: citation-check, paper-critique, related-work, research-litnote,
  paper-compare.
  Used for: checking the bibliography's entries against their registries, critiquing
  complete drafts of the paper against a referee's checklist, and organising Related Work
  by theme from sources CS supplied. No citation entered the paper from these skills.
  First used: 27 December 2026.

- Claude Science (Anthropic, obtained from the Claude plugin directory)
  Skills used: sci-core-figure-style, sci-core-figure-review, sci-core-pdf-explore.
  Used for: the figure rules the scripts in `scripts/` were written and audited against,
  judging the figure set as a whole, and reading long PDFs. No figure was drawn by these
  skills; every figure comes from a script in this repository.
  First used: 29 December 2026.

## Collaboration statement

No collaboration. This is individual coursework: the coursework task, the experiments,
the analysis and the written materials are the author's own. Section 10 of `README.md`
carries the same statement, as the brief's Section 14 requires.

## Confirmation

I confirm that the submitted work is my own and that every reported result comes from
my own logged runs, including any run launched by an agent on my behalf.

## 16 December 2026, Claude (Anthropic), via Claude Code in the project thread

- Computed the five-seed means and the 95% stratified bootstrap intervals (10,000
  resamples over seeds) for the three Albuterol main conditions from
  results/run_index.csv, and the reproduction check against ACEGEN Table 1. The runs
  themselves are mine and the index is mine; the arithmetic over them was Claude's, in
  the Claude Science compute tools, and is reproducible from scripts in this repository.
- Drafted the block-level lab notebook entry for those 25 runs. The per-run notes are
  mine.
- Added the --keep-prefetch switch to src/mine/seeded_acegen.py, the matching `prefetch`
  key to src/mine/run_experiment.py, the diag_prefetch section to scripts/make_configs.py
  and the five configs it generates, and the section 12.4 addendum that declares the
  diagnostic and fixes how its outcome is read before the runs. I asked for this work and
  I run the experiments.
- Drafted sections 2.3, 2.4 and 12.5 of docs/experimental_design.md and the dated note at
  the end of section 10, at my request and from my own logged results. The decision not to
  revise the hypothesis itself was mine, taken on the argument that editing a threshold
  after seeing the data makes it unfalsifiable. Every number in those sections traces to a
  run_id in results/run_index.csv. The JNK3 predictions in 2.4 are predictions and are
  labelled as such; no JNK3 run exists.
- Built the `repeat_check` condition: six configs generated by scripts/make_configs.py and
  scripts/check_repeatability.py, which compares each pair of same-seed runs molecule by
  molecule and reports the first position at which they differ. I asked for it after being
  told that section 12.4's repeatability sentence had no logged evidence behind it. The
  comparison script was tested on synthetic pairs before it ran on any of my data; the
  runs themselves are mine.

- Drafted paper/paper.md: the fifteen required elements in the brief's order. Every number
  in it was read from results/run_index.csv and traces to a run_id. The sections that
  require my own judgement or my own retrieved citations (Related Work, the Methodology
  problem formulation, the Discussion, the Conclusion, the References) are deliberately
  left empty and marked with what blocks them, because drafting them from a model's memory
  would breach the AI-use terms I set for this project. The Abstract is a placeholder and
  will be rewritten last, from the final numbers.
- Rewrote README.md against the brief's eleven-item reproduction checklist, moved the
  verifier detail into docs/verify.md, and pinned requirements.txt to the library versions
  that results/run_index.csv records for every logged run.
- Fixed three reporting faults in scripts/run_sweep.py and one in
  src/mine/run_experiment.py, after a run failed on my machine and the sweep reported
  "5 of 6 completed" when only one run had been attempted. The sweep now reports how many
  runs it attempted and how many never started, no longer asserts that a crashed run was
  logged (a crash before the logging step leaves no row), and names any run_id it skips
  whose index row is not `complete`, so a failed run cannot be silently treated as done.
  run_experiment.py now fails with one readable line when ACEGEN is not at ACEGEN_DIR
  instead of raising a traceback. I found the fault by reading the output; Claude wrote
  the fixes.
- Wrote scripts/make_figures.py, which produces every figure in the paper from
  results/run_index.csv alone, with seeded stratified bootstrap intervals, and prints
  every value it plots together with the run_ids behind each cell. I asked for it. The
  three PDFs committed with it were generated by Claude running that script against my
  logged index; they contain no new measurement, and running the script again on my
  machine reproduces them exactly, because the resampling is seeded. Claude also drafted
  the three figure captions in paper/paper.md and rewrote README item 8 to describe the
  command.
- Wrote scripts/behavioural_overlap.py, the second comparison layer: whether the two
  algorithms find the same molecules at matched score. It measures the Jaccard overlap
  of each run's highest scoring molecules and of their Bemis-Murcko scaffolds, and
  compares between-arm overlap against seed-to-seed overlap within each arm. I asked for
  it. It has not been run against my data yet, so this repository contains no result
  from it. Claude wrote it without reading anything under results/raw/, which is a rule
  I set; the file layout it expects was taken from the repository's own code.

### 17 December 2026: diagnosing and fixing the ACEGEN import failure
- Tool: Claude Opus 5 (Anthropic, claude.ai/code).
- Purpose: diagnosed why the repeat_check runs failed with
  `ModuleNotFoundError: No module named 'acegen'` (a stale editable-install finder path
  after iCloud renamed the Desktop), added `PYTHONPATH` for the ACEGEN subprocess and a
  package check to `src/mine/run_experiment.py`, gave the spent run_id a retry suffix in
  `scripts/make_configs.py`, and made `scripts/check_repeatability.py` resolve each pair
  slot from the run index rather than assume the run_id.
- All results remain from runs I performed myself on my own machine.

### 17 December 2026: Results 9.5 and the compute update
- Tool: Claude Opus 5 (Anthropic, claude.ai/code).
- Purpose: wrote Results 9.5 and Table 5 from the output of `scripts/check_repeatability.py`
  on my own six logged runs, renumbered the compute table to Table 6, updated the run count
  and total wall clock to 71 runs and 22.66 h in the paper and the README, added the
  statement in Section 9 that one run failed and is retained, and wrote the dated notebook
  and design-document addenda.
- All reported values come from runs I performed myself and trace to run_ids in
  `results/run_index.csv`.

### 17 December 2026: completing the behavioural second layer
- Tool: Claude Opus 5 (Anthropic, claude.ai/code).
- Purpose: extended `scripts/behavioural_overlap.py` from two metrics to the five that
  section 9 of the experimental design declares, adding top-10 overlap, distinct scaffold
  counts and internal diversity summarised per arm, and the unique-generation rate by
  quarter of the budget, with a per-run output file.
- I run the script myself and every reported value traces to a run_id.

### 17 December 2026: Results 9.6, the behavioural comparison
- Tool: Claude Opus 5 (Anthropic, claude.ai/code).
- Purpose: wrote Results 9.6 and Tables 6 and 7 from the output of
  `scripts/behavioural_overlap.py` on my own ten logged default runs, added the sixth
  contribution and the sixth limitation, renumbered the compute section and table, and
  wrote the dated notebook entry and the README additions.
- All reported values come from runs I performed myself and trace to run_ids in
  `results/run_index.csv`.

### 17 December 2026: the tuned-condition behavioural tables
- Tool: Claude Opus 5 (Anthropic, claude.ai/code).
- Purpose: wrote Tables 8 and 9 and the surrounding factual text in Results 9.6 from the
  output of `scripts/behavioural_overlap.py --condition tuned` on my own five logged tuned
  runs per arm, extended contribution 6 and the introduction's summary sentence, and
  renumbered the compute table. The explanation of why the collapse occurs is not written
  and is mine to supply in the Discussion.
- All reported values come from runs I performed myself and trace to run_ids in
  `results/run_index.csv`.

- 18 December 2026, Claude (Anthropic, claude.ai project thread). Diagnosed two failures
  in the CX3 environment build by reading this repository's own `packages.txt` and
  `console.log` for a logged Albuterol run, rather than from memory: the missing `six`
  dependency and the Python patch mismatch. Wrote the cluster sections of `docs/hpc.md`,
  the 18 December entry in `docs/lab_notebook.md`, and the unique-scratch-folder change
  in `hpc/smoke.pbs`. No experimental number in this repository was produced by Claude;
  the 256-molecule warm-up was executed by Carl Sabbagh on the cluster and is recorded as
  non-reportable.
- 18 December 2026, Claude (Anthropic, claude.ai project thread). Wrote
  `scripts/submit_block.py`, the cluster counterpart of `run_sweep.py`, importing that
  script's filtering rather than duplicating it, plus its README row and the
  corresponding section of `docs/hpc.md`. Executed no run and produced no number.
- 18 December 2026, Claude (Anthropic, claude.ai project thread). Diagnosed the PBS
  `Exit_status = -3` requeue loop from `qstat -xf` output, wrote the two job-script fixes
  (`-r n` and the proven resource shape) and this lab notebook entry. Executed no run.
- 18 December 2026, Claude (Anthropic, claude.ai project thread). Wrote design addendum
  8.3 and the pilot entry in `docs/lab_notebook.md` from the two logged run_ids, including
  the remaining-compute arithmetic. Every number in them was read from
  `results/run_index.csv`. Executed no run.

## 19 December 2026, diagnosing the four failed JNK3 tuning runs

Tool: Claude (Anthropic), Claude Code in a Claude project, claude.ai/code.

Purpose. I gave Claude the four failed run_ids, the console-log tails, the PBS job logs
and the MolScore source lines it asked me to print from the cluster. Claude diagnosed the
cause (a port race in MolScore's `scoring_functions/base.py`, established from the node
and timing evidence and then confirmed in that source), cross-referenced every run's
logged port against its compute node to identify three further groups of surviving runs
that shared a scoring server, and wrote the lab notebook entry, this disclosure, the new
section of docs/hpc.md, the `SPENT_TUNING` table and retry configs in
scripts/make_configs.py, and the `--serial` chaining option in scripts/submit_block.py.

Claude executed no run and produced no experimental number. Every value quoted in the
notebook entry was read from results/run_index.csv, from the PBS logs or from the runs'
own console logs, all of which this machine wrote. The four retry runs are mine to launch.

## 19 December 2026, Related Work, References and the comparison with the literature

Tool: Claude (Anthropic), Claude Code in a Claude project, claude.ai/code.

Connector: OpenAlex MCP server (OurResearch, https://openalex.org), used for all
bibliographic retrieval. Twenty works were retrieved on 19 December 2026, each by DOI or
arXiv identifier where one was known and by title search otherwise, and the record
returned for each was read before it entered the bibliography.

Purpose. Claude drafted Section 6 (Related work) in six thematic subsections, Section 15
(References), Section 10.3 (Comparison with the literature), the paragraph in Section 8.2
that records why proximal policy optimization was excluded as a third arm, and
docs/citation_audit.md.

What the connector did and did not establish. The retrieval established that each work
exists and supplied its authors, year, venue, volume and pages. It did not establish that
any work says what the sentence citing it says it does. That check is mine, it has not
been performed for most entries, and docs/citation_audit.md is the list I work from. Until
those rows are ticked the sections above are drafted, not verified. Two entries are
flagged there for a further reason: Williams 1992 was retrieved earlier in this project
rather than through this connector and its Section 8.3 must be re-read, and four entries
were retrieved as arXiv records whose later peer-reviewed venue I must confirm.

Claude executed no run and produced no experimental number. Every number in Section 10.3
was taken from a table already in the paper and traces to a run_id in
results/run_index.csv. The judgement paragraph that closes Section 10.3 is marked in the
draft as mine to write and has deliberately been left unwritten.

## 19 December 2026, the two-column conversion and the page-count check

Tool: Claude (Anthropic), Claude Code in a Claude project, claude.ai/code. Tool used in
the conversion itself: pandoc (John MacFarlane, https://pandoc.org), already installed.

Claude wrote `scripts/to_ieee.sh`, `paper/ieee_template.tex` and
`docs/format_and_page_limit.md`, and raised unprompted that the paper is likely to exceed
the 12-page limit, which is a binary fail. No LaTeX distribution was available, so the
page count has NOT been measured; the figure in that document is an estimate and is
labelled as one. Compiling it, reading the count and deciding what moves to the
supplementary repository are mine.

### Supplementary split and page-count reduction, 19 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: after the two measured Overleaf compiles reported 13 and 11 pages, moved eight
tables and one figure from `paper/paper.md` into `docs/supplementary_tables.md`, rewrote
the affected Results passages so that no cross-reference dangles, renumbered the surviving
tables and figures, and trimmed repeated reporting-convention text from the captions. No
number was changed, added or removed; every value moved keeps the run_ids it had. The
page count itself is measured by Carl compiling the generated LaTeX on Overleaf, not by
this tool.

### JNK3 tuned block and a bootstrap reproducibility fix, 20-21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: selected the winning tuning configuration per arm with
`scripts/select_tuned_config.py`, diagnosed a PBS system hold that stalled the serial
chain, and found that `scripts/make_figures.py` printed two different bootstrap intervals
for the same quantity in a single run, because its Differences and equivalence blocks drew
from different generators. Claude wrote the fix (each difference computed once and reused)
and the two lab notebook entries. Every run was submitted and executed by me on Imperial's
CX3 cluster; every reported number comes from my own logged runs.

### Audit of the run index against the declared conditions, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: at my request, audited every condition declared in `docs/experimental_design.md`
against `results/run_index.csv` and against the configuration files, and found one
declared run of the whole study with no logged run_id: the same-seed repeatability pair on
the cluster that Section 8.2 names as the last step of the JNK3 gate. Claude wrote the four
configuration files, the Section 8.4 addendum that fixes the reading of the outcome before
the runs, and the conditional paragraph in Section 9.5. I submit and execute the runs.

### Criteria audit of what remains to run, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: at my request, audited the study against the five marking criteria to identify
any remaining run that would raise it, and in doing so found that
`scripts/behavioural_overlap.py` would have overwritten the committed Albuterol results if
it were run on JNK3, because its output names carry the condition but not the task. Claude
wrote that fix and the lab notebook entry. I run every analysis and every experiment.

### Results 9.11 and the JNK3 behavioural tables, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: after I ran `scripts/behavioural_overlap.py` on both JNK3 conditions and pushed
the four result files, Claude wrote Results 9.11, Tables S10 and S11, the extension to
contribution 6, and the corrections to Limitations item 6 and Results 9.6 that the JNK3
numbers made necessary. Claude also recomputed every mean and standard deviation it quoted
directly from the committed CSV files and corrected two of its own that were population
rather than sample standard deviations. The causal reading of the collapse is mine and is
not written in Results. Every number traces to a run_id in `results/run_index.csv`.

### LaTeX conversion defects, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: after I compiled the paper on Overleaf and reported 13 pages, Claude read the
compiled PDF and found three faults in `scripts/fix_tables_for_ieee.py`: tables typeset at
half width, the bottom rule emitted above the body rows, and captions left behind in the
running text when the floats moved. Claude rewrote that script and corrected three table
captions in the paper. I compile the document and verify the result.

### Section numbering and column overflow in the compiled paper, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: Claude read the compiled PDF and found that every heading was one level too deep,
so the document's section labels did not match the section numbers its own text
cross-references, and that two file paths overflowed their column and printed over the
adjacent one. Claude corrected `scripts/strip_for_ieee.py`, `paper/ieee_template.tex` and
added `scripts/fix_texttt_for_ieee.py`. I compile the document and check the result.

### Compiling the figures into the paper, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: Claude added the image references for the three figures to `paper/paper.md` and
wrote `scripts/fix_figures_for_ieee.py`, which wraps each image with its caption in an
IEEEtran float. The figures themselves are generated by `scripts/make_figures.py` from my
logged runs. I compile the document and read the page count.

### Clipped numbers and two unsound intervals, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: Claude read the compiled PDF, found that five display blocks of numbers were being
clipped at the column edge so that confidence-interval bounds were missing from the rendered
paper, and rewrote them as prose. In the same pass it found that one interval in Section 9.8
predated the bootstrap fix of 8edca289 and disagreed with Section 9.9, and that the
comparison stated in Section 9.4 had no entry in `scripts/make_figures.py` and so no audited
interval. Claude added that comparison to the script and corrected both values to the
script's output. I run the script and verify every number against the run index.

### The length pass, 21 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: Claude measured how far the paper stood over the 12-page limit from the compiled
PDF, tightened Related work, Limitations, the Introduction, Experimental design and parts
of Results without dropping a theme, citation, contribution or limitation, and merged the
two reproduction tables and the two condition tables so that each carries both objectives.
No reported value changed. I compile the document and check the result.

### The cluster repeatability pair, 22 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: I submitted and ran the four cluster runs. Claude then found that
`scripts/check_repeatability.py` had no entry for either new pair and would have ignored
them, added the two entries with their pre-stated expectations, and ran the check. Claude
replaced the conditional paragraph in Results 9.5 with the measured outcome, corrected the
pair count in Methodology 7.5 and the run_id count in 9.5, extended Table S2 with the two
cluster pairs, and updated Table S8 and the JNK3 compute paragraph for the four additional
runs. Claude also wrote the dated lab notebook entry for the block and filled the factual
lines of the four per-run stubs. Every number comes from `results/run_index.csv` and from
the script's own output; I ran the runs and I check the values.

### The tuned replay ablation, declared 22 December 2026

Claude Opus 5 (Anthropic, https://claude.ai/code), through Claude Code in this repository.
Purpose: at my request Claude re-read the marking bands and tabulated all 133 logged runs
against the declared conditions, and identified that the replay confound of Section 12.1
had been ablated only at ACEGEN's shipped settings and never in the tuned condition the
paper's headline comparison is drawn from. Claude extended `scripts/make_configs.py` to
derive the five ablation configurations from the tuned configurations they ablate, so that
exactly one key differs, wrote Section 12.6 of the experimental design fixing the reading
of all three outcomes before the runs, and added the two comparisons that reading names to
`scripts/make_figures.py`, appended last so that no existing interval shifted, which was
verified by diffing the script's output for both tasks. I run the five runs. No number
reaches the paper that is not in the run index.

## The behavioural layer on the tuned replay-off condition, 24 December 2026

Claude Opus 5, via Claude Code (Anthropic, https://claude.ai/code), in the project thread
for this coursework. I ran `scripts/behavioural_overlap.py` on the
`ablation_noreplay_tuned` condition myself and supplied its output. Claude read the
already-committed `results/behavioural_per_run[_tuned].csv` and
`results/behavioural_overlap[_tuned].csv` to recover the default and tuned values for
comparison, wrote the paragraph appended to Results 9.6, Table S12 in
`docs/supplementary_tables.md`, and the lab notebook entry for the day. Every value in
those three comes from the script's own output or from the committed CSVs; none was
estimated. The script itself was written earlier and is disclosed above.

## The JNK3 tuned replay ablation, declared 24 December 2026

Claude Opus 5, via Claude Code (Anthropic, https://claude.ai/code), in the project thread
for this coursework. Claude proposed extending the tuned replay ablation to JNK3, wrote
section 12.7 of `docs/experimental_design.md` with the reading of every outcome fixed
before the runs, and generalised the config generator in `scripts/make_configs.py` so the
five JNK3 configurations are derived from the tuned JNK3 configurations on disk and
exactly one key differs. I ran every one of the five runs myself and no number from them
is reported until it is in `results/run_index.csv`. The decision to run the condition was
mine.

## The JNK3 tuned replay ablation, reported 25 December 2026

Claude Opus 5, via Claude Code (Anthropic, https://claude.ai/code). I submitted and ran
the five runs on CX3 myself and pushed them. Claude read the five rows from
`results/run_index.csv`, requoted every JNK3 interval endpoint from
`scripts/make_figures.py` as section 12.7 said it would have to, added row four to Table 3
and the paragraph at the end of Results 9.9, updated the JNK3 compute figures and Table S8,
and wrote the notebook entry. No value in any of those was estimated; each is read from
the run index or printed by the figures script.

## The behavioural layer on the JNK3 tuned replay ablation, 25 December 2026

Claude Opus 5, via Claude Code (Anthropic, https://claude.ai/code). I ran the script on the
cluster and pushed its two output files. Claude read those files and the already-committed
JNK3 default and tuned equivalents, wrote the paragraph at the end of Results 9.11, Table
S13 in `docs/supplementary_tables.md` and the notebook entry. Every value is read from a
committed CSV; none was estimated.

## The JNK3 shipped-settings replay ablation, declared 25 December 2026

Claude Opus 5, via Claude Code (Anthropic, https://claude.ai/code). Claude found the gap by
tabulating `results/run_index.csv` by task and condition, proposed the condition, wrote
section 12.8 of `docs/experimental_design.md` with the reading of every outcome fixed before
the runs, and generalised the default-ablation block of `scripts/make_configs.py` over both
tasks so the two ablations differ in task and nothing else. I ran the five runs myself and
no number from them is reported until it is in `results/run_index.csv`.

- 2026-12-25, Claude (Anthropic, claude.ai/code): wrote `scripts/make_seed_figures.py`,
  which draws the per-seed, probability-of-improvement and performance-profile figures
  for both tasks from `results/run_index.csv`. No new runs, no new metric: the script
  calls `make_figures.load()` and plots the Top-10 AUC values already logged. Claude ran
  it and compared its cell means and intervals against `scripts/make_figures.py`; they
  agree to four decimals on both tasks. I have not yet inspected the figure files.

- 2026-12-25, Claude (Anthropic, claude.ai/code): wrote
  `scripts/make_learning_curves.py`, which extracts Top-10 AUC against budget for every
  reported run by calling moleval's own ScoreMetrics, and plots the curves. No new runs.
  The extraction has NOT been run: it needs ACEGEN's environment, which the agent's
  container does not have. I run it myself and check that every curve ends at the value
  already in `results/run_index.csv` before any of it reaches the paper.

- 2026-12-25, Claude (Anthropic, claude.ai/code): diagnosed a SyntaxError that stopped
  `scripts/make_figures.py` running on Python 3.11, fixed the two f-strings that caused
  it, and added `check_script_syntax` to `scripts/verify.py` so it cannot recur. No
  number or figure changed. I ran `verify.py` and `make_figures.py` myself afterwards.

- 2026-12-25, Claude (Anthropic, claude.ai/code): drew `figures/fig7_learning*.pdf` from
  the two extracted CSVs and checked that every curve's final point and interval equals
  the value already in the paper. I ran both extractions myself in ACEGEN's environment;
  Claude did not run them and cannot.

- 2026-12-26, Claude (Anthropic, claude.ai/code): read the five JNK3 shipped-settings
  ablation runs I had executed on CX3, applied the reading fixed in advance in design
  section 12.8, requoted the six JNK3 difference intervals that the new cell shifted, and
  wrote the result into Results 9.9, Table 3, Table S8 and the run completeness audit. It
  also diagnosed the Zscaler failure that had made the cluster unreachable. Every number
  comes from `scripts/make_figures.py` run on the logged index.

- 2026-12-26, Claude (Anthropic, claude.ai/code): wrote `scripts/metric_robustness.py`,
  which recomputes a budget-insensitive summary of every reported run from molecules
  already logged, and drafted Results 9.12, Table 4 and Table S14 from its output. It also
  wrote design section 12.9, which declares the analysis as post hoc. No run was executed
  and no reported number changed. The interpretation of the result is mine and is not yet
  written.

- 2026-12-26, Claude (Anthropic, claude.ai/code): compared `scripts/a2c/a2c.py`,
  `scripts/reinforce/reinforce.py` and their `config_denovo.yaml` files between tag `1.0`
  and commit `1d3fb41...` of `Acellera/acegen-open`, read from
  `raw.githubusercontent.com`, and drafted design section 12.10 and the revisions to
  Limitations items 2 and 3 from what the comparison showed. No run was executed and no
  reported number changed. I have not yet opened the two files myself.

- 2026-12-26, Claude (Anthropic, claude.ai/code): wrote design section 12.11, the
  `--legacy-priority` option of `src/mine/seeded_acegen.py` with its substitution counter
  and non-zero exit, the five `diag_legacy_priority` configs, and the write-up of the
  smoke run's outcome. I ran the smoke run myself on my own machine and pasted its output;
  Claude read that output and did not run anything. No index row was created and no
  reported number changed.

- 2026-12-27, Claude (Anthropic, claude.ai/code): measured the page-limit shortfall, wrote
  `docs/page_limit_cut_plan.md`, and applied the trim it calls safe to Limitations, Results
  9.4, 9.5, 9.8 and 9.12, Methodology 7.6 and the Introduction, moving Table 4 to the
  supplementary document. It also found and corrected four stale run totals by checking the
  paper against `results/run_index.csv`, and regenerated Tables S7 and S8 from that file. No
  run was executed. I have not yet re-read the trimmed sections.

- 2026-12-27, Claude (Anthropic, claude.ai/code), with the OpenAlex connector
  (OurResearch, openalex.org), the alphaXiv connector (alphaXiv, alphaxiv.org), the Lacuna
  Research connector (Tiptree Systems), the PubMed connector (NCBI, ncbi.nlm.nih.gov), web
  search, and the `research-desk:citation-check` skill: read every sentence of the paper
  that carries a reference against the source it cites. Seven sentences did not say what
  their source says and were corrected by the assistant, and four bibliography entries
  were corrected. The sources were read as follows: Thomas et al. 2022 in full from PubMed
  Central (PMC9531503); Gao et al. 2022 and Bou et al. 2024 in full from the PDFs in the
  project knowledge base; Adkins et al. 2024, Engstrom et al. 2020, Andrychowicz et al.
  2021, Henderson et al. 2018, Patterson et al. 2023 and Wong et al. 2019 through their
  OpenAlex records. No row of `docs/citation_audit.md` was ticked by the assistant.
  Retrieval by a tool is not verification, and check 3 of that document, that each source
  says what the citing sentence says it does, remains CS's own and is not recorded as done.

- 2026-12-27, Claude (Anthropic, claude.ai/code): compared the paper against the twenty
  band descriptors in `marking_bands_verbatim.md` and the fifteen failure modes in
  `paper_requirements_reference.md`, and applied the corrections that needed no judgement
  from me: nine table references disambiguated from this paper's own tables, one causal
  clause removed from Results, and three stale statements corrected. The assistant also
  extended `scripts/verify.py` with `check_reported_counts`, which derives the legal run
  counts and compute totals from `results/run_index.csv` and refuses any other number in
  the prose. It found two stale totals that a hand pass the same morning had missed.

## 2026-12-27, afternoon: figure accounting, README regeneration, supplementary builder

Claude Code (Anthropic, https://claude.ai/code), model Opus 5, in the coursework
repository.

The assistant regenerated README Section 7 from `results/run_index.csv` for both
machines, added the JNK3 cluster commands to Section 6, corrected four statements in
Section 9 that the December work had made untrue, catalogued nine previously
unreferenced figures as S3 to S11 in `docs/supplementary_tables.md`, extended
`scripts/verify.py` with figure accounting and with the README in its checked prose,
and wrote `scripts/make_supplementary.py` and `LICENCE_AND_ATTRIBUTION.md`.

Two things were found by code rather than by reading, and both are recorded as such:
two further stale run totals in the README, caught by the derived count check, and
the absence of the licence and attribution note, caught by the supplementary builder
refusing to produce a zip without it. The licence decision itself is left to CS and
is marked outstanding in that file.

`docs/drafts/option_a_compressed_behavioural.md` was prepared as a draft only. It has
not been applied to `paper/paper.md` and carries its own measured word saving rather
than the earlier estimate.

No run was executed, no reported number changed, and no row of
`docs/citation_audit.md` was ticked.

## 2026-12-29: statistical reporting check

Claude Code (Anthropic, https://claude.ai/code), model Opus 5, in the coursework
repository. The assistant checked the brief's reporting requirements and the Criterion 3
and 4 descriptors against what `scripts/make_figures.py` and `scripts/make_seed_figures.py`
compute, and amended Section 8.4 of the paper with the interval type, the unpaired
difference resampling and the bootstrap seed. No value was recomputed and no reported
number changed. The judgement about whether probability of improvement earns prose in a
paper at the page limit was left to CS.

## 2026-12-29, later: supplementary figure cross-references and Results 9.13

Claude Code (Anthropic, https://claude.ai/code), model Opus 5, in the coursework
repository, with alphaXiv (alphaXiv, https://www.alphaxiv.org) used once to read the full
text of arXiv:2108.13264.

The assistant found that nine of the eleven supplementary figures were referenced nowhere
in the paper's main text, added a reference to each from the section whose claim it
supports, wrote Results 9.13 reporting probability of improvement and performance profiles
with values requoted from `scripts/make_seed_figures.py`, amended the Related Work
paragraph on Agarwal et al. with the run-count range and interval form stated in that
paper, and made the caption of Figure S7 factual.

No run was executed and no previously reported value changed. The widened claim about
Agarwal et al. is recorded as unverified in `docs/citation_audit.md` and awaits CS opening
that paper himself. No reading of what the probability of improvement means for the
equivalence test was written; that paragraph remains his.

## 2026-12-29, afternoon: Lab 8 and reporting-paper compliance audit

Claude Code (Anthropic, https://claude.ai/code), model Opus 5, in the coursework repository,
with alphaXiv (alphaXiv, https://www.alphaxiv.org) used to read the full text of
arXiv:2304.01315 (Patterson et al.) and arXiv:1709.06560 (Henderson et al.).

The assistant read Lab 8 in full from the uploaded notebook, audited the paper against its
twelve sections and against the three reporting papers, wrote
`docs/lab8_compliance_audit.md`, added `scripts/make_settings_table.py` and Table S16,
amended Sections 8.3 and 8.4 and Limitations items 10 and 11, and corrected reference [18]
to the venue CS supplied from the module reading list.

No run was executed and no previously reported value changed. No claim about any of the
three papers was written without reading the supporting wording in this session, and every
clause added is recorded for CS to re-check in `docs/citation_audit.md`, where nothing is
ticked. The decisions the audit identifies as judgements, including whether to add per-cell
medians, whether to declare the missing calibration baseline, and the claim sentence itself,
were left to CS.

## 2026-12-29, late afternoon: the three Lab 8 decisions

Claude Code (Anthropic, https://claude.ai/code), model Opus 5, in the coursework repository.

CS delegated three judgement calls with the instruction to do what is best against the
criteria. The assistant added `scripts/make_cell_summary.py` and Table S17 (per-cell median,
worst and best seed), a sentence at the head of Section 9 recording that no reported cell
lost a run, and Limitations item 12 declaring the absence of a calibration baseline.

Two of the three were implemented in a different form from the one proposed, for reasons
recorded in the laboratory notebook, including a defect the assistant created and caught in
its own first version of the summary script, which recomputed intervals that then disagreed
with the paper's in the third and fourth decimal.

No run was executed and no previously reported value changed.

CS asked to see the compiled paper. The assistant installed a TeX Live distribution in its
own container, compiled `paper/build/paper.tex` to PDF there, read the page count from the
rendered document and inspected rendered pages for clipped or overprinted text. It then
corrected `scripts/fix_texttt_for_ieee.py`, whose pattern did not cover file paths
containing a vertical bar, which had been printing past the column edge. Tool: pdflatex
(TeX Live, https://tug.org/texlive/), for compilation and page counting only. No run was
executed, no reported value changed, and no prose of the paper was edited.

## 30 December 2026: the skills audit of the paper

Claude Opus 5, in Claude Code, was asked to audit the paper by running a set of published
skills in sequence and to report what each found. Nothing in this entry is a run, and no
reported experimental value changed. Each skill is named with its publisher and licence.

- `research-desk:paper-critique`, `research-desk:related-work`, `research-desk:llm-council`
  and `research-desk:citation-check` (Anthropic, research-desk plugin). Applied, in order,
  to the whole draft, to Section 6, to the reading of the JNK3 equivalence result, and to
  the twenty references.
- `claude-science:citation-check`, `claude-science:sci-core-figure-style`,
  `claude-science:sci-core-figure-review` and `claude-science:sci-core-pdf-explore`
  (Anthropic, claude-science plugin). Used for the retraction and correction check at
  Crossref, for judging the figure set as a whole, and for reading the compiled PDF.
- `paper-check` v2.3.0 (Lab Rat, Fatih Cagatay Akyon, MIT). Used only for its terms,
  notation and formula checks. Its terminology pass reported consistency and was wrong; the
  error is recorded in the findings file and was corrected.
- `scientific-critical-thinking` v1.5 (K-Dense Inc., MIT). Applied to Sections 9 to 11. Its
  figure-generation step, which sends a prompt to a third-party API, was not used.
- `using-deep-rl`, yzmir-deep-rl pack (tachyon-beep/skillpacks, **CC BY-SA 4.0**). Its
  `rl-evaluation.md` sheet supplied the ten evaluation faults the experimental design was
  checked against. Attribution is required by that licence and is given here. Its
  recommendations of ten to twenty seeds and of an interquartile mean across tasks were
  **not** adopted; the design is five seeds with per-task intervals and no such aggregate,
  and the paper's existing justification for that was left unchanged.

The audit produced nineteen findings, recorded outside the submitted paper. The fixes
applied from it on this date are factual and editorial: a misreported span in Section 9.9,
five acronyms expanded at first use, two confirmed DOIs added, one inverted sentence in
Section 9.9, two contributions reworded, a terminology collision on the word "baseline"
resolved in Section 8.2, a statement in Section 8.4 that scores come from the training
stream, and roughly fifty words in Section 6.3 introducing A2C. Every judgement that would
change what the paper claims was left to CS.

## 30 December 2026, afternoon: the four unwritten sections, the page cut, two marking passes

Claude Opus 5, in Claude Code, was asked by CS to write the sections that were still empty
and to bring the paper inside the page limit. Nothing in this entry is a run, and no
reported experimental value changed. Every number written into these sections was taken
from a value already in `results/run_index.csv` or already in the paper.

Written by the model, from evidence already in the repository, for CS to judge and revise:

- **Methodology 7.2, the problem formulation.** Four display equations in the module's
  notation, each explained in words. The replay mechanism described in it was read from the
  ACEGEN source at the pinned commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`, not from
  memory: the `TensorDictMaxValueWriter` ranked on each sequence's maximum reward, the ten
  sequences drawn per update, and the concatenation of their loss with the batch's.
- **Discussion 10.1, 10.2 and the closing reading of 10.4.** The candidate shapes were the
  model's; the evidence was already assembled and quoted in place in the draft. 10.1 names
  three surviving candidates and states that the cause is not identified. 10.2 attributes
  the REINFORCE lead to experience replay rather than to the algorithm, on the strength of
  the ablation in Table S28.
- **The Conclusion and the Abstract.** The Abstract was written last and holds no value not
  already in the body.

- **`anthropic-skills:bioe70077-strict-marker`** (written in this project for this
  coursework, no external publisher). Run twice: once on the sixteen-page build and once on
  the twelve-page build at commit `2ca66a89`. It scores against the verbatim band
  descriptors and reports its evidence; it launches no experiment and recomputes no value
  from `results/raw/`. Its findings on this date were the three stale cross-references
  listed below and the measurement that the rendered paper previously contained no display
  equations.

The page cut from eighteen pages to twelve removed no logged result. Five Results
subsections, the hyperparameter sweep, the scoring-server section, one figure and one table
moved to `docs/supplementary_tables.md`; the means and intervals that the paper's own claims
rest on were restored into the prose of Sections 9.4 and 9.9. Three cross-references left
pointing at objects that had moved, and were repaired. Every candidate cut was compiled and
measured rather than estimated.

`verify.py` passed on all 148 logged runs at each step, and gained one check on this date:
a point estimate stated outside its own confidence interval is refused. That check was
tested against a real defect in both directions before it was trusted.

### 30 December 2026, evening: the declared extension of design section 12.12

Claude Opus 5, Anthropic, https://claude.ai/code. Purpose: reading ACEGEN's source at the
pinned commit, writing a wrapper, and writing experiment configuration files.

Reading ACEGEN's `reinforce.py` and `a2c.py` at commit
`1d3fb4196252dc3ef9042ee73ac58c7c600a36b5` established that the experience replay in
`reinforce.py` is a hill climber (`TensorDictMaxValueWriter` ranked on reward, a
`PrioritizedSampler`, deduplication by action) and that `a2c.py` has none of it: its replay
buffer is an on-policy mini-batch sampler only, and no `experience_replay` flag exists in
its configuration or in any of the thirty-four A2C configuration files in this repository.
Claude wrote `docs/experimental_design.md` section 12.12 from that reading, which
pre-registers the experiment before any run of it, and `src/mine/a2c_with_replay.py`, which
adds that replay by patching the classes `a2c.py` imports and running ACEGEN's own file
unchanged through `runpy`, so no inherited file is edited. Claude also added the wrapper
switch to `src/mine/run_experiment.py` and wrote the ten configuration files for the
condition.

One defect in that wrapper was found and corrected before it consumed a run: the replay
priority had been copied from the ACEGEN 1.0 release rather than from the pinned commit, in
a form that raises under torchrl 0.11.1.

The wrapper has not yet completed a run. No result of this condition is reported anywhere
in the paper or the supplement at the time of writing, and none will be unless the runs are
logged in `results/run_index.csv` in the usual way.

**31 December 2026: the learning-curve y-axis.** Claude (Opus 5, Anthropic,
claude.ai/code) audited `scripts/make_learning_curves.py` against the six rules for a
learning curve in Lab 8 Part 2, at my request, and found that the figure's y-axis was
left to autoscale. Rule 4 asks for the whole range of the score, because an axis cut to
the data makes a small gap look larger than it is. Claude set the limits to the metric's
full range, as `scripts/make_seed_figures.py` already did, and regenerated
`figures/fig7_learning.pdf` and `figures/fig7_learning_jnk3.pdf`. No value changed: every
curve still ends at its `run_index.csv` value and the eight final means and intervals are
unchanged. No new runs were performed.

**31 December 2026: the Lab 8 figure audit.** Claude (Opus 5, Anthropic, claude.ai/code)
read Lab 8 Part 2's twelve sections in full at my request and audited the paper's figure
set against them. It found that four supplementary figures, the probability of
improvement and the performance profile on both objectives, were referenced nowhere in
the paper after the 30 December page cut removed the Results subsection that cited them,
and that the supplement still pointed at eight paper sections the same cut had deleted.
Claude added the figure pointers to Section 9.2, repointed the eight stale references to
the supplement's own sections, named the objective in the headline figure's own title,
and removed a bibliographic note and two duplicated values to keep the paper at twelve
pages. No run was performed and no reported value changed.

## 31 December 2026, afternoon: the figure-set audit and a second main-text figure

Claude Opus 5, via Claude Code, at Carl's instruction to check which figure types the study
uses and to prove the figure requirements are met. Claude read every drawing function in
`scripts/make_figures.py`, `scripts/make_seed_figures.py` and `scripts/make_learning_curves.py`
line by line, checked the fourteen figure PDFs for vector output with `pdfimages`, and checked
every axis label against the style rule that asks for units. Three defects were found and
fixed: `fig6_profile` was the only axis in the set without units on its x-axis; the per-seed
figure used a fixed height whatever its row count; and `README.md` still called
`fig7_learning.pdf` Figure 2 of the paper after the 30 December cut moved it to the supplement.

Claude then added a second main-text figure at Carl's instruction that text could be sacrificed
for figures: a new `draw_seeds` option restricts the per-seed plot to the two conditions the
JNK3 equivalence test compares, written to `figures/fig8_equivalence_jnk3.pdf` as Figure 2 and
`fig8_equivalence.pdf` as Figure S29. The four kept rows are drawn in the same order from a
generator freshly seeded at `BOOTSTRAP_SEED`, so every mean and interval is identical to the
unrestricted figure and to Table 1; this was confirmed against the printed output. The paper
was recompiled and measured at each step: it is twelve pages with zero overfull boxes, and the
space was paid for by compressing passages that restate Section 8.7, Table 1 and Table S8.
`scripts/verify.py` passes on 148 logged runs; it caught the new figure before it was cited in
the README, which is the check it was written for.

## 31 December 2026, later: the figure set checked against Lab 8 Part 2's own mechanics

Claude Opus 5, via Claude Code, after Carl asked whether the previous audit had been based on
Lab 8's stated reasons rather than on the brief's style rules alone. Claude re-read Lab 8 Part
2 from the notebook at `/mnt/project-files/uploads/hearth/65f73737-0c8d-406b-b666-3d927d993c2d`
and compared each section's "How it is made" paragraph with the corresponding script. The
previous audit had not done this and three requirements were unmet.

Section 2.2 specifies a median as well as a mean on the per-seed figure, because its own
interpretation question is how far low seeds pull one from the other. `scripts/make_seed_figures.py`
drew only the mean. It now draws the median as a vertical tick; a median needs no random draw,
so the bootstrap stream is untouched, and the four medians printed match Table S17's, which is
produced by a different script. Section 2.3 asks a results table to state its number of seeds,
which Table 1's caption did only for the published values. Section 2.8 marks the setting that
was used on the sensitivity figure; the selected configuration is the rightmost point by
construction, since `select_tuned_config.py` takes the highest mean, and it is now ringed and
noted. Section 2.7 asks for a median in the ablation table, which Table S28 now points at in
Table S17 rather than restating. A fifth stale cross-reference was found in the supplement,
still calling the learning curves Figure 2 of the paper.

The mean-to-median gap this surfaced is reported in Section 9.9: the tuned REINFORCE cell on
JNK3 has a mean 0.0646 below its median, where no other cell of Table 1 differs by more than
0.0170. Twelve pages, zero overfull boxes, `verify.py` passing on 148 logged runs.

## 31 December 2026, afternoon: the scale-of-reproduction section the brief asks for

Tool: Claude Code (Anthropic, claude.ai/code), Opus 5, run in a cloud session on this
repository.

What it did. Checked the paper against Section 8 of the coursework brief, which asks a
scaled reproduction to state what was reduced and why, to show the same budget was used on
both conditions, to show evidence that the reduced version still behaves meaningfully, and
to say how the scale limits the conclusions. The paper made the first, second and fourth
points in scattered places and never made the third. It added Section 8.8 to the paper and
Section S31 to the supplement, the latter tabulating the eight reported cells at 500
molecules and at the full budget, read from the learning-curve CSVs already written from
logged runs. No run was executed and no number was computed that was not already in
`results/raw/`.

It also moved the recorded reasons for excluding proximal policy optimization out of the
paper into Section S30, compressed restatement in Sections 8.2, 8.8, 9 and 9.9 and in the
Introduction, and reduced the heights of `fig1_headline` and the per-seed figures, to return
the paper to twelve pages. Every value in every figure was reprinted and compared against
the previous output before and after the height changes; none moved. Rendering the shorter
headline figure showed the "n = 5 seeds per cell" note running into the tuned A2C error bar,
which was fixed by giving the notes a clear strip below the data.

Checked by: `scripts/verify.py` (148 runs, all checks passed), `pdflatex` (12 pages, zero
overfull boxes), `pdfimages -list` (no raster images in any figure), and inspection of the
rendered figures at 150 dpi. Carl reviews every sentence and every figure himself.

## 31 December 2026: the two artefacts the brief's Section 7 asks for and the repository lacked

Tool: Claude Code (Anthropic, claude.ai/code), Opus 5.

Section 7 of the brief asks the paper to be drafted from an outline listing each section's
intended claims and the evidence behind each, and asks for a literature comparison table
with eight named columns. Neither existed. Claude wrote both.

`docs/claim_evidence_map.md`, 60 rows, pairs every claim with the object a reader goes to
and the rows of `results/run_index.csv` behind it, as `task | condition | algorithm`.
Declarations, citations and limits are marked as such. It was written from the paper's own
sentences, read section by section, not from a summary.

`scripts/check_claim_map.py` checks the map against the paper, the supplement and the index:
every number in a claim must appear in the paper, every section and supplementary object
named must exist, every run triple must exist in the index. It is wired into
`scripts/verify.py`. It was tested in both directions: with a wrong number, a wrong section
and a condition that does not exist, it reported all three; with the file removed, the
verifier reported the file missing.

`docs/literature_comparison.md` is the eight-column table over the nine papers the study is
positioned against. Every cell comes from `docs/citation_audit.md`, which records where each
claim was read. Nothing was written from memory of a paper, and the file states at the top
that no row of the audit is ticked, because opening each source is Carl's check.

## 31 December 2026: the disclosure's own placeholders, and the reproducibility audit

Tool: Claude Code (Anthropic, claude.ai/code), Opus 5.

Two checks against the brief's own text, read from the brief PDF in this session rather
than from a summary of it.

Section 14. The brief's example form asks for tool name and version, publisher, URL and
purpose, in the paper's Acknowledgements and in the README. This file carried twelve
unfilled placeholders, including `Claude <version>` and two tools with no stated purpose,
and neither the paper nor the README named a tool, a version or a URL inline. The
placeholders are now filled from dated evidence in this repository where it exists, the
paper and the README name both Claude tools with their versions and URLs, and what only
Carl can settle is marked TO CONFIRM BY CS rather than guessed.

Section 7's reproducibility audit, "could someone follow your README and regenerate your
key figure?". Claude cloned the repository fresh from GitHub at the pushed commit, set the
one variable the README now defines, and ran every command of Sections 4, 6 and 8 as
written. All nine figure and table commands ran, and the regenerated values matched Table 1
of the paper at every digit, interval endpoints included. Three defects were found and
fixed first: `$ACEGEN_DIR` was used in nine commands and defined nowhere, Section 6
introduced a second variable in prose, and Section 8 named a Figure 2 and a Figure 3 that
the paper no longer has.

## 31 December 2026: the compliance audit

Tool: Claude Code (Anthropic, claude.ai/code), Opus 5.

Claude wrote `docs/compliance_audit.md`, which lists every requirement this submission is
marked against with its status and a command or a file reference the reader can check for
themselves. Each row says whether it rests on a document read in that session or on an
earlier recorded pass, and a row that was not checked says so.

Every factual claim the audit makes was re-derived before it was committed, and four were
wrong on the first pass: the failure counts were given as 5 and 4 rather than 1 and 4, the
supplementary builder was named `build_supplementary.py` when the file is
`make_supplementary.py`, the Conclusion was given as 325 words rather than 322, and the
module notation as 30 occurrences rather than 41. They are corrected in the committed file.

## 31 December 2026, evening: the strict marking pass on the twelve-page build

Claude Opus 5 (Anthropic, https://claude.ai), through Claude Code 2.1.332 (Anthropic,
https://claude.com/claude-code), ran the `bioe70077-strict-marker` skill (built by me in
this project, not obtained from a directory) over the compiled PDF and the repository. It
read the brief PDF, `marking_bands_verbatim.md`, `paper_requirements_reference.md` and
`coursework_support_site_stages.md` from the knowledge base rather than from memory, and
re-derived every headline number by re-running `scripts/make_figures.py` on both
objectives. Three defects were found and corrected: the Abstract attributed to both arms a
JNK3 tuning effect that is REINFORCE's alone and gave it without its interval; Figure S29
was cited in no sentence of the paper or the supplement; and a sentence of Section 9.9
restated a standard deviation that Table 1 already prints. Each change was measured by
compiling a copy, not estimated. No score, interval or verdict moved.

### 31 December 2026 and 1 January 2027 - Claude Code, debugging the A2C replay wrapper

Tool: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5.

What it did. Diagnosed five pilot failures of `src/mine/a2c_with_replay.py` from the
tracebacks Carl Sabbagh pasted from his own terminal, and wrote the corrections: dropping
the replay buffer's two bookkeeping keys, comparing the fresh and replayed batches leaf by
leaf with nested keys included rather than by top-level key alone, printing every entry's
shape in both batches on the first mini-batch, and giving the replayed batch the
collector's `time` dimension name before the two are joined. It also added the check in
`run_experiment.py` that records a replay run as failed when its console log does not
report a non-zero count of gradient steps that a replayed batch entered, and tested that
check against four console logs, one real and three constructed, confirming it passes only
the non-zero case.

Every pilot was launched by Carl Sabbagh on his own machine. No number from any of them is
reported. The commits are 998edcde, 951b77ee and the one that carries this entry.

### 1 January 2027 - Claude Code, the time-dimension fix

Tool: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5.

Diagnosed the failure of `a2c_albuterol_addreplay_tuned_s101` from the traceback Carl
Sabbagh pasted. It read torchrl's own `advantages.py` at tag v0.11.1 from
https://raw.githubusercontent.com/pytorch/rl/v0.11.1/torchrl/objectives/value/advantages.py
and found that `ValueEstimatorBase._get_time_dim` reads the estimator's `time_dim`
attribute before falling back to the tensordict's dimension names, so the wrapper now sets
that attribute and names nothing. It also wrote the retry configuration
`a2c_albuterol_addreplay_tuned_s101b.yaml`. The failed run stays in the index. Carl
Sabbagh launched every run.

### 2 January 2027 - Claude Code, the added-replay write-up, the licence and the notebook notes

Tool: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5.

What it did, at Carl Sabbagh's instruction and with every number taken from
`results/run_index.csv` or from `scripts/make_figures.py`:

- Computed the added-replay cell and its two differences, and wrote the result up as Table
  S28's sixth row and Section S32 of `docs/supplementary_tables.md`, with the pointer to
  S32 in Section 9.4 of the paper. The new cell draws from a generator of its own so that
  no interval already in the paper moved; every one was checked to print unchanged.
- Added the dated section for design 12.12 to `docs/run_completeness_audit.md`.
- Wrote Limitations item 14 of the paper, the matching item of Section S25 and the
  claim-map row, declaring that the critic's value estimates were never logged, and made
  the two offsetting cuts that kept the paper at twelve pages.
- Ran the strict marking pass of 2 January on the compiled PDF and the repository, and
  fixed the two stale cross-references it found.
- Wrote the `LICENSE` file, MIT, at Carl Sabbagh's decision to take the recommended
  licence, and the note of it in `README.md` and `LICENCE_AND_ATTRIBUTION.md`.
- Wrote `scripts/fill_notebook_notes.py` and ran it, which completed the `Why` and
  `Problems` lines of the 148 per-run entries of `docs/lab_notebook.md` from the design
  document and the logged status. The preamble of that file records how. The dated
  narrative entries are Carl Sabbagh's own.

No run was launched from this session and no number was produced outside the two scripts
named above.

### 2 January 2027 - Claude Code, the mechanical registry pass on the references

Tool: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5,
with the `claude-science:citation-check` skill (Anthropic, claude-science plugin), the
Crossref REST API (Crossref, https://api.crossref.org), the OpenAlex connector (OurResearch,
https://openalex.org), the alphaXiv connector (alphaXiv, https://www.alphaxiv.org) for
reading files in a GitHub repository at a commit, and web search.

Resolved every identifier in Section 15 at its registry and recorded the outcome in the new
2 January section of `docs/citation_audit.md`: twelve DOIs at Crossref, five arXiv records at
OpenAlex, entry 18 at jmlr.org, entries 12 and 14 at iclr.cc, and entries 2 and 17 at GitHub,
with entry 2 confirmed at the pinned commit and its MIT licence read there. Crossref's
`update-to` and `updated-by` fields were read for all twelve DOIs: no entry is retracted or
under an expression of concern, and the one correction in the bibliography is the corrigendum
the paper already cites as entry 20. Two open points are written up there, one of them the
unconfirmed page range of entry 13.

**This pass is check 1 and part of check 2 of the project's three checks. It does not read
papers, so check 3, whether each source says what its sentence cites it for, is untouched and
remains Carl Sabbagh's. No row of `docs/citation_audit.md` was ticked by the assistant.**

### 2 January 2027 - Claude Code, the check 3 worksheet

Tool: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5.

Wrote `docs/citation_check_worksheet.md`: one block per reference with its link, where in the
source to look, and every sentence of the paper that cites it, extracted from the compiled
paper by a short script rather than typed, ordered by how much an error in each would cost.
The "where to look" lines restate what earlier sessions recorded in `docs/citation_audit.md`;
they assert nothing new about any source. **It ticks nothing. Check 3 is Carl Sabbagh's and
the worksheet only lays the work out.**

The extraction found that three references are cited as combined markers, `[1, 2]`, `[16, 17]`
and `[19, 20]`, which a search for a single marker does not find; all twenty are cited in the
prose. It also found that the "Where cited" column of `docs/citation_audit.md` predates the
consolidation of Section 6 from six subsections to four and so can send a reader to the wrong
section. Both are recorded in that file.

### 2 January 2027 - check 3 read by the assistant, ticks left to Carl Sabbagh

Tools: Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5,
with the PubMed MCP server (National Library of Medicine, https://pubmed.ncbi.nlm.nih.gov,
for the full texts of references 3, 4 and 5 and the abstract of 8), the OpenAlex connector
(OurResearch, https://openalex.org, for the records of 10, 12, 14, 15, 19 and 20), the
alphaXiv connector (alphaXiv, https://www.alphaxiv.org, for the full texts of references 7
and 11), the Lacuna Research connector (Tiptree Systems,
https://lacuna.tiptreesystems.com, for excerpts of reference 18 from arXiv:2304.01315), and
web search and fetch for the Williams 1992 record. References 1, 6, 13 and 16 were read from
PDFs already in the project's files. Content retrieved through PubMed is attributed to
PubMed; the DOIs of those articles are https://doi.org/10.1186/s13321-017-0235-x,
https://doi.org/10.1186/s13321-022-00646-z, https://doi.org/10.1186/s13321-024-00861-w and
https://doi.org/10.1021/jm9602928.

Purpose: to read each cited source and compare what it says against every sentence of the
compiled paper that cites it, which is check 3 of the citation audit. The outcome is written
up as a dated table in `docs/citation_audit.md`. Nineteen of the twenty were verified against
the source in that pass. Reference 9's body could not be read from here, because Springer
refuses both of its DOIs; Carl Sabbagh then supplied the PDF through the Imperial library
on the same day, and reading it found the one inaccurate citation of the twenty, now
corrected in Section 6.2. The correction is recorded in `docs/citation_audit.md` with the
source's own words beside it.

One change followed from the reading: Limitations item 11 now states that Patterson et al.
judge five runs insufficient for strong claims in almost all cases, which that source says
and the paper had not. The two candidate wordings were applied to a copy and compiled; the
longer one gave thirteen pages and was rejected.

**No row of `docs/citation_audit.md` was ticked by the assistant, and no citation was added.
The reading is the assistant's; confirming it, and signing for it, is Carl Sabbagh's.**

### 2 January 2027, the reverse citation sweep

Claude Code 2.1.332 (Anthropic, https://claude.com/claude-code), model Claude Opus 5
(Anthropic, https://claude.ai), was used to sweep the compiled paper in the direction
check 3 cannot run: every sentence resting on outside authority, checked for whether it
carries a citation marker. The sweep was mechanical (a regular-expression pass over
`paper/build/paper_stripped.md`) and the nine hits were read by hand. Three sentences
were changed as a result and are recorded in `docs/citation_audit.md`.

The alphaXiv MCP server (alphaXiv, https://www.alphaxiv.org) was used in that session to
read `scripts/reinforce/reinforce.py` and `acegen/script_helpers.py` from
github.com/Acellera/acegen-open, which confirmed that the seeding defect described in
Section 7.5 is still present on the repository's default branch. No citation was added
and no box in `docs/citation_audit.md` was ticked; the ticks are mine.

Later the same day, Claude Code was used to settle the direction of that change from the
ACEGEN clone's own history on my machine: commit 489bc64 of 24 July 2025 removed the inline
seeding from `scripts/reinforce/reinforce.py`. I ran the git commands myself and pasted the
output; the reading of it is Claude's and is recorded in `docs/citation_audit.md`.

Also on 2 January, I supplied the published AAAI PDF of reference [13] through the
Imperial College library, and Claude Code read its page footers to confirm the page range
`3207-3214`. No registry holds that range.

Also on 2 January, the alphaXiv MCP server was used to read the full text of arXiv:2005.12729,
arXiv:2006.05990 and arXiv:2412.07165, which are references [12], [14] and [15], so that
their claims were checked against the articles rather than against registry abstracts.

- 2 January 2027. Claude Opus 5 (Anthropic, https://claude.ai), via Claude Code 2.1.332,
  machine-checked every quoted phrase in `docs/citation_check_sheet.md` against the source's
  own text by literal string match, after extracting the supplied PDFs with `pdftotext` and
  fetching the open-access articles in full (arXiv:1704.07555, 1602.01783, 1707.06347,
  2005.12729, 2006.05990, 2412.07165, 2304.01315 through the alphaXiv connector;
  PMC9531503 and the GuacaMol article through the PubMed connector). Outcome written into
  `docs/citation_audit.md`: every quote confirmed except one that fails only on a typo in the
  Williams 1992 PDF's text layer ("emhance" for "enhance"), and [19] and [20], which stay
  abstract-only because the publisher refuses this session. No quote was taken from memory.
  Article metadata from PubMed: Thomas et al., Augmented Hill-Climb,
  [DOI](https://doi.org/10.1186/s13321-022-00646-z).

- 2 January 2027. Claude Opus 5 (Anthropic, https://claude.ai), via Claude Code 2.1.332,
  recorded CS's confirmation of check 3 of the citation audit in `docs/citation_audit.md`,
  filled `submission-v4` into Section 13 of the paper and row 13 of
  `docs/compliance_audit.md`, and made three corrections found while re-reading the twenty
  blocks a last time: the Augmented Hill-Climb caption quoted in Section 10.3 is the source's
  Figure 3 and not Figure 4 (the check sheet and audit said Figure 4); row 9 of the audit
  still described Williams as analysing the baseline, the wording corrected in the paper on
  2 January; and row 13 of the audit table had carried only four of its six cells since
  29 December, so the Opened and Checks columns were absent for Henderson. The confirmation
  itself is CS's and is quoted in his own words in the audit.

### 2 January 2027, evening. Strict marking pass and the corrections it produced

Tool: Claude Opus 5 (Anthropic, https://claude.ai), through Claude Code 2.1.332, with the
`bioe70077-strict-marker` skill I wrote for this coursework.

Purpose: to mark the tagged submission against the coursework brief, the verbatim band
descriptors, the requirements reference, Lab 8 Part 2's twelve reporting items and six
published papers of the same kind, and to apply the defects it found. The pass was run on a
fresh clone at the tag `submission-v4`, where it compiled the paper, rebuilt the
supplementary zip and ran `scripts/verify.py`.

What it changed: the Albuterol completed and failed counts in Section 8.6 and Table S7; the
attribution sentence in the Abstract, Section 10.2 and the Conclusion, so that they state the
interaction the ablation and its converse support rather than an attribution to the component
alone; the processor and cross-reference in Section S32; the figure and table list in README
section 8; and `check_reported_counts` in `scripts/verify.py`, which could not see a count
stated without the word "runs". Every reported number still comes from my own logged runs, and
the counts above were re-derived from `results/run_index.csv`.

### 2 January 2027, late evening. The three presentation items inside bands

Tool: Claude Opus 5 (Anthropic, https://claude.ai), through Claude Code 2.1.332.

Purpose: to apply the three improvements the strict marking pass had priced as presentation
judgements inside bands, each measured by compiling the paper rather than estimated.

What it changed: `scripts/fix_texttt_for_ieee.py`, so that a break after a separator in a
long monospace string costs nothing, a break inside a word is a last resort and no break
leaves a two-character widow; Section 13's sentence naming the supplementary folder, which
is what actually stopped the filename breaking inside a word; contribution 4 in Section 5,
which named two candidate explanations and now names the three that were tested; the second
paragraph of Section 10.2, so that the converse test rather than the removal separates the
two readings; Limitations item 2, Section S25 item 2 of the supplement and the limitations
list of README.md, each of which still said A2C's implementation has no experience-replay
branch at all, which the wrapper of Section S32 made untrue; five cuts in Sections 9.4, 9.8,
9.9 and 10.4 that paid for the additions, four of them sentences that interpreted a result
inside the Results; and the tag named in Section 13 and row 13 of `docs/compliance_audit.md`.

Every reported number still comes from my own logged runs. No run was launched for this
work, no number changed, and `scripts/verify.py` passes on all 154 logged runs.

### 2 January 2027, late evening. Lab 8 figure compliance and the paper's third figure

Claude Opus 5 (Anthropic, https://claude.ai/code), in Claude Code, at Carl Sabbagh's
request: read Lab 8 Part 2 in full from the uploaded notebook, checked each of its twelve
"How it is made" paragraphs against the script that produces the corresponding figure,
reported the two clauses the scripts did not meet, and applied the fixes. Added the
published means as dashed baselines to `scripts/make_learning_curves.py` (Lab 8 section
2.1) and the per-configuration tuning seeds to `figure_sensitivity` in
`scripts/make_figures.py` (Lab 8 section 2.8), in both cases reading the values from
constants already in the repository. Placed `figures/fig7_learning.pdf` in the paper as
Figure 2 with a caption, renumbered the JNK3 equivalence figure to Figure 3 and updated
every pointer to it in the paper, `docs/supplementary_tables.md`,
`docs/claim_evidence_map.md` and `README.md`. Wrote the 260 words of prose cuts that paid
for the figure's page space, each measured by compiling and reading page 13 rather than
estimated. Wrote the laboratory notebook entry for this work and this disclosure entry.
A script for a figure of the replay
experiments was also written and then removed unused, because Lab 8 asks for that
comparison as a table and the repository already gives it as Table S28.

Every number in the paper still comes from Carl Sabbagh's own logged runs. No figure or
interval changed value in this work, and the printed output of `scripts/make_figures.py`
was compared with the paper after each change to confirm it.

### 2 January 2027, night. Results renumbering and cross-reference repair

Claude Opus 5, via Claude Code in the repository. Renumbered the paper's Results
subsections to a contiguous sequence after the 30 December page cut (9.4 -> 9.3,
9.8 -> 9.4, 9.9 -> 9.5), rewrote every pointer to them in `paper/paper.md`,
`docs/claim_evidence_map.md`, `docs/supplementary_tables.md` and
`docs/compliance_audit.md`, and repaired twelve pointers in `README.md`,
`docs/hpc.md` and `docs/experimental_design.md` that named sections the page cut had
deleted. No number, interval, claim or citation was changed. The paper was recompiled
and `scripts/verify.py` re-run to confirm twelve pages, zero overfull boxes and 154
logged runs. Dated working notes were left with their original numbers.
