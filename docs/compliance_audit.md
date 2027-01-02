# Compliance audit

Every requirement this submission is marked against, with its status and a check anyone can
run. It exists so that the work can be checked rather than taken on trust.

**Read this column first: "How to check it yourself".** Where it gives a command, run the
command. Where it names a file and a line, open the file. Nothing below asks to be believed.

**What was read for this audit, and when.** The coursework brief PDF, Sections 7, 8, 9 and
14, was read from
`/mnt/project-files/coursework/Coursework Brief - Research Paper 2026-27 Version 1.0-1.pdf`
on 31 December 2026 and the rows below quote it. The marking bands, the paper requirements
reference and the support site's stages were read in the passes recorded in
`docs/lab8_compliance_audit.md` and in the project's own notes; where a row rests on one of
those earlier passes rather than on the document being open now, it says so. A row that was
not checked says it was not checked.

Last run of every automated check: 31 December 2026, commit `7bda030c`.

---

## 1. The binary hard fails

A hard fail marks its whole criterion in the 0-9 band whatever else is true, so these come
first.

| Requirement | Status | How to check it yourself |
|---|---|---|
| 6 to 12 pages, everything included | **PASS, 12** | `bash scripts/to_ieee.sh && cd paper/build && pdflatex -interaction=nonstopmode paper.tex && pdfinfo paper.pdf \| grep Pages` |
| No overfull lines, nothing clipped | **PASS, 0** | `grep -c Overfull paper/build/paper.log` |
| All fifteen elements, in order, none empty | **PASS** | `grep -n "^## [0-9]" paper/paper.md` gives 1 to 15 in order; open each |
| Source paper, repository and **version** cited | **PASS** | `grep -c 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5 paper/paper.md` gives 2 |
| A usable supplementary folder | **PASS** | `$PY scripts/make_supplementary.py` builds the zip and refuses on a missing Part 5 item, the `LICENSE` file included since 2 January |
| A reachable online repository | **PASS** | the link in element 2 resolves without a login |
| Author name, CID, repository link on page one | **PASS** | element 2 of `paper/paper.md` |
| Two columns, single spaced, about 10 point | **PASS** | `paper/build/paper.tex` uses the IEEE conference class |

---

## 2. The fifteen elements (brief Section 9)

| # | Element | What the brief requires | Status |
|---|---|---|---|
| 1 | Title | Specific, naming the method and the contribution | PASS |
| 2 | Author information | Name, CID, working repository link | PASS |
| 3 | Abstract | 150 to 250 words, problem to conclusion | PASS, **248 words**, no citations |
| 4 | Keywords | 4 to 6 terms | PASS, **6** |
| 5 | Introduction | Problem, coursework task, numbered contributions, one-sentence finding | PASS, **6 contributions** |
| 6 | Related Work | Structured by theme, situating the work | PASS, six themes in 6.1 to 6.4 |
| 7 | Methodology | The formulation in full, inherited work kept distinct | PASS, 7.1 to 7.6; 7.1 is the separation |
| 8 | Experimental Design | Baseline, variables, protocol, seeds, hyperparameters, hardware | PASS, 8.1 to 8.8 |
| 9 | Results | Objective, every object referenced, uncertainty on every comparison | PASS |
| 10 | Discussion | Interpretation, literature, alternative explanations | PASS, 10.1 to 10.4 |
| 11 | Limitations | What the study does not establish | PASS, 13 items |
| 12 | Conclusion | Restatement, nothing new | PASS, 322 words |
| 13 | Code and data availability | Repository and the **commit, tag or release matching the submission** | **FILLED, 2 January 2027.** Section 13 names the annotated tag `submission-v7`, which CS pushes at the commit carrying this fill, the ticked citation audit and the corrections of both 2 January marking passes. The fill was held until CS confirmed check 3 of the citation audit (he did so on 2 January at 17:18 Dubai), so that one tag names the finished snapshot instead of three naming drafts. History: `submission-v1` at 78194b37 still held the placeholder, `submission-v2` at 804407fa predates the citation-audit work, `submission-v3` at feaae0f1 predates the Williams correction, `submission-v4` at 163f8da8 predates the corrected Albuterol completed and failed counts and the corrected attribution claim, `submission-v5` at f3bfe47e predates the converse test entering the contributions list and Section 10.2, the correction of Limitations item 2, and the two filenames that broke mid-token in the compiled PDF. `submission-v6` at 222f8a20 predates the Lab 8 figure pass of 2 January: the published baselines added to the learning curves, the per-seed points added to the sensitivity figure, and the learning curves entering the paper as Figure 2. A tag cannot sit inside the snapshot it names unless it is made after the line is written, so any later change to the paper needs a further tag and the same one-word edit here and in Section 13. **This row is a pass once the tag is pushed and `git show submission-v7:paper/paper.md` names v7** |
| 14 | Acknowledgements | The generative AI acknowledgement | PASS, with tool, version, publisher and URL inline since 31 December |
| 15 | References | Full, accurate, consistent, none fabricated or unchecked | **Entries retrieved and corrected; NOT ticked. See section 7 below** |

Check the order yourself: `grep -n "^## [0-9]" paper/paper.md`.

---

## 3. Brief Section 7, "Run and record"

The brief lists six things to keep for every experiment. Every one is enforced by a script,
not by habit.

| Requirement | Status | How to check it yourself |
|---|---|---|
| A configuration file, not flags used once | PASS, 148 of 148 | `$PY scripts/verify.py` fails if any logged run has no config |
| A unique identifier | PASS | the `run_id` column of `results/run_index.csv` |
| The seed used | PASS | the `seed` column |
| Logs and raw results, not only summary plots | PASS, 148 directories | `ls results/raw/ \| wc -l` |
| Software versions, hardware, compute time | PASS | the `torch`, `torchrl`, `tensordict`, `rdkit`, `python`, `acegen_version`, `hardware` and `wall_clock_s` columns |
| A short note per experiment, including what did not work | YES | `docs/lab_notebook.md` has a dated stub per run, written by the harness in the same operation that appends the index row. The `Why` and `Problems` lines of the 148 per-run entries were completed on 2 January by `scripts/fill_notebook_notes.py` from `docs/experimental_design.md` and the logged status, as the file's preamble records, so no placeholder remains. The dated narrative entries are CS's own |

Every run executed is reported, failures included: `grep -c failed results/run_index.csv`
gives 1 on Albuterol_similarity and 4 on JNK3, five in all, every one in the tuning or
repeatability conditions, so no reported cell lost a run.

---

## 4. Brief Section 7, the rest

| Requirement, in the brief's words | Status | Where |
|---|---|---|
| "Move from topic to coursework task to hypothesis before running experiments" | PASS | `docs/experimental_design.md` section 2, dated before the first main run |
| "If no experiment could, even in principle, falsify your coursework task" | PASS | the hypothesis is falsifiable and **was falsified in its premise**, which the paper reports rather than revises |
| "Record your findings in a comparison table (method, environment, contribution, baseline, metrics, strengths, limitations and relevance)" | **PASS since 31 December** | `docs/literature_comparison.md`, nine papers, the eight columns the brief names |
| The Methodology's fourteen required items | PASS | Sections 7.2 to 7.6; the formulation, states, actions, reward, discount, policy and value function, architecture, objective, update, exploration, assumptions, hyperparameters, compute and known limitations |
| "explain every equation in words" | PASS | four display equations in 7.2, each followed by its reading |
| "Follow the module's notation" | PASS | the module's symbols appear 41 times across the Methodology |
| "reproduce the qualitative behaviour reported in the paper, and explain any difference" | PARTIAL BY DESIGN | two cells reproduce, two do not, and Section 10.1 explains how far the difference can be explained and states plainly that the cause is not identified |
| "Give every condition the same training budget, evaluation protocol and hyperparameter-tuning effort, or report any difference" | PASS | Section 8.3; `check_matched_budgets` in `scripts/verify.py` enforces it |
| "Fix and record your random seeds" | PASS | seeds 101 to 105, disjoint from the tuning seeds; the bootstrap seed is 20261216 and is stated in Section 8.4 |
| "consider at least one alternative explanation" | PASS | Section 10.1 names four and **tests** the one that could be tested |
| "state plainly what the evidence does and does not establish" | PASS | Sections 9.9, 10.1, 10.4 and the whole of Section 11 |
| "A result 'consistent with' a claim does not prove it" | PASS | the phrase appears once, used correctly |
| Figures: uncertainty, baseline in the same object, units, legible, self-contained captions, vector, generated by script, every one referenced | PASS | `docs/lab8_compliance_audit.md` and section 6 below |
| "Draft from an outline listing, for each section, your intended claims and the evidence behind each" | **PASS since 31 December** | `docs/claim_evidence_map.md`, 60 rows, checked on every `verify.py` run |
| "Check that the contributions listed in the introduction match what the results and discussion show" | PASS | the six contributions map to Sections 9.1, 8.3, 10.2, 9.4, 10.4 and Sections S19 and S20 |
| "could someone follow your README and regenerate your key figure?" | **PASS, measured on 31 December** | section 5 below |

---

## 5. The reproducibility audit, run rather than asserted

On 31 December the repository was cloned fresh from GitHub at the pushed commit, into an
empty directory, and the README's own commands were run as written.

| Step | Result |
|---|---|
| `git clone -b <branch> <url>` | clone succeeded |
| `export PY=...` then `$PY scripts/verify.py` | 148 runs checked, all checks passed |
| The nine figure and table commands of README Section 8 | all nine ran |
| The regenerated values against Table 1 of the paper | **identical at every digit, interval endpoints included** |

Three defects were found while walking it and fixed before the walk succeeded: `$ACEGEN_DIR`
was used in nine commands and defined nowhere, Section 6 introduced a second variable in
prose rather than as a command, and Section 8 named a Figure 2 and a Figure 3 the paper no
longer has.

---

## 6. The module's own reporting standard

Lecture 8 Section 5 and Lab 8 Part 2 were audited item by item on 29 and 31 December. The
audit is `docs/lab8_compliance_audit.md`; it is not repeated here. In summary: the settings
table, learning curves, per-seed figures with the median, the results table with n, the
performance profile, probability of improvement with its 0.5 line, the ablation table, the
sensitivity figure with the selected setting ringed, and the reproducibility table are all
present. Two items are declared absences with reasons in the paper: aggregate scores across
a task suite, which two tasks do not support, and value estimates, which were never logged.
One gap stands and is declared: **no calibration baseline run**, Limitations item 12.

---

## 7. What is not done, and whose it is

Nothing below can be closed by anyone but Carl.

| Item | Why it matters | Risk if left |
|---|---|---|
| The twenty references in `docs/citation_audit.md`: confirm the reading, none ticked | Checks 1 and 2 were settled at the registries on 2 January. Check 3 was then read source by source the same day and is written up as a dated table in that file: **nineteen of the twenty are verified against the source itself**, and for most the citing sentence is the source's own abstract or figure caption reworded. **Reference [9] was read too, from the PDF CS supplied through the Imperial library, and it was the one inaccurate citation of the twenty: the sentence claimed Williams analysed the effect of a reinforcement baseline, and his Section 8.3 says his analysis "offers no basis for choosing among various choices of reinforcement baseline". Corrected, at twelve pages.** Twenty of twenty are now verified against the source. What remains is CS signing for the reading | Criterion 2's 0-9 band names inaccurate citations, so one wrong reference costs about eleven marks |
| The submission tag, element 13 | A branch head is not a version | A hard fail on the version requirement |
| Whether the submission system accepts the supplementary zip | Untested at about 108 MB | A failed upload at the deadline |
| Two TO CONFIRM lines in `AI_USE.md` | The model version of the earlier chat sessions, and whether SciSpace and Lacuna were used at all | A tool listed but unused is as much a defect as one used but unlisted |
| Looking at the figure PDFs himself | They are his figures and his viva | Criterion 5 |

---

## 8. The stopping rule

This audit is re-run only when the paper changes, a source not yet read becomes available,
or an artefact that could not be checked becomes checkable. An audit that finds nothing new
says so in one line rather than inventing work.

What has been checked here cannot be checked again more thoroughly by reading the same
documents a further time. What remains is in section 7, and it is Carl's.
