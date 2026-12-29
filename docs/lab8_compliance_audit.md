# The paper against Lab 8, Lecture 8 and the three reporting papers

Written 29 December 2026 at CS's request: go through the Lab 8 material in detail, analyse
every claim the module makes about how results are reported, and assess the paper against
each one.

**Sources used, and one correction to the premise.** The analysis material is Lab 8,
*From Tools to Analysis*, read in full from the uploaded notebook (58 cells, twelve sections
in Part 2). **Lecture 8 is DDPG**, and it supplies the method Lab 8 experiments on, not the
reporting standard; nothing in it bears on how this paper reports results. The reporting
standard is Lab 8 Part 2 and the three papers CS named. Where this document quotes the lab,
the words are the lab's own.

The lab's closing instruction is the reason this audit exists, verbatim: *"Your coursework
paper needs the same figures and tables, made in the same way from your own runs."*

---

## 1. The twelve Lab 8 items against this paper

| Lab 8 item | What the lab asks for | This paper | Verdict |
|---|---|---|---|
| Table 1, settings | Every setting, one column per source, marked where it differs from the source paper | **Table S16, built 29 Dec** by `scripts/make_settings_table.py` from the committed configs | **Was missing. Now done.** |
| Figure 1, learning curves | Mean over seeds, 95% band, x-axis in environment steps, baselines dashed, caption says which band | Figures S10, S11: Top-10 AUC against molecule budget, 95% bootstrap bands. Caption now states the band level | Done, except baselines (below) |
| Figure 2, every seed | One dot per seed, median, 95% interval of the mean, failures visible | Figures S4, S5 | Done |
| Table 2, results | n, mean with interval, IQM with interval, worst and best seed | Tables 1 and 2 carry n, mean, SD and interval. No IQM, no worst/best | Partly; see section 3 |
| Figure 3, aggregate scores | Median, IQM, mean, optimality gap, each with interval | None | Not done, deliberately; see section 3 |
| Figure 4, performance profile | Fraction of runs above each threshold, bootstrap band | Figures S8, S9, reported in 9.13 | Done |
| Figure 5, probability of improvement | All pairs, ties half, 0.5 reference, interval not crossing 0.5 is evidence | Figures S6, S7, reported in 9.13. `probability_of_improvement` counts ties as a half and the figure draws 0.5 labelled "no difference" | Done, matches the lab's definition exactly |
| Table 3, ablation | Full and ablated, mean, interval, **median**, **count of failed runs**, change in the mean with interval | Table 3 has mean, SD, interval and the change with its interval. No median column, no failure count | Partly; see section 4 |
| Figure 6, sensitivity | One setting varied, every seed shown, failures marked, means joined with intervals, **the value used marked** | Figures 2 and S2 vary four settings jointly rather than one at a time, which is a different design | Different by design; see section 4 |
| Figure 7, value estimates | Does the critic overestimate | Not possible without new runs; see section 5 | Not done, reason stated |
| Figure 8, behaviour | What the agent does, a chosen case, caption says how it was chosen | Sections 9.6 and 9.11 give the behavioural comparison numerically; no example molecule is shown | Not done; see section 4 |
| Table 4, reproducibility | Software and versions, processor, seeds, experience per run, time per run | `results/run_index.csv` for all 148 runs, summarised in Tables S7 and S8 | Done, and beyond what the lab asks |
| 2.12 the claim | "what was compared, under which conditions, by how much, and with what uncertainty, and no more than the evidence shows" | The Abstract is a draft at 297 words and the Conclusion is an empty section | **Open, and it is CS's** |

---

## 2. What the lab says that supports this paper's thesis

Two sentences of the lab are worth citing to a marker, because they state the paper's
premise as module teaching rather than as the student's opinion.

- On settings, Task 1.2: *"A setting chosen for one problem does not carry over to another,
  so a paper must report the value that it used."* The lab then shows a three-source
  settings table in which most values differ and says *"none of the three is wrong"*. That
  is this paper's argument about ACEGEN's two shipped configurations, in the module's own
  words.
- On scaled studies, Task 1.2: *"This is a scaled study, and a paper must say so, with the
  reasons, as the coursework brief asks."* This paper is a scaled study in the same sense,
  two objectives of twenty-three, and Section 8 says so.

---

## 3. The aggregate statistics, and why four of them are absent

Lab 8 reports the median, the IQM, the mean and the optimality gap together, following
Agarwal et al. Three are genuinely not applicable here and one is a judgement.

- **Optimality gap** is the average shortfall from a best possible score. Lab 8's score has
  a known ceiling of 14 days. Top-10 AUC has no comparable ceiling that is meaningful
  across objectives, so the quantity would have to be invented.
- **IQM across tasks** is excluded by design, declared in Section 8.4 and in the design
  document before any result: over two tasks and five seeds it discards four of ten runs.
  Agarwal et al. propose it for aggregating across a task suite, which two tasks are not.
- **IQM over the five seeds of one cell**, which is what Lab 8's Table 2 computes, is a
  different quantity and is not excluded by that reasoning. Over five values it averages the
  middle three. It would be honest to add, and it is cheap, but it adds a third summary to
  tables that already carry a mean, an SD and an interval.
- **Median** per cell is likewise cheap and is the one the lab leans on hardest, because its
  worked example is a method whose mean and median separate when seeds fail. **No run in
  this study failed in that sense**, so the mean and median cannot separate for that reason
  here. That weakens the case for adding it, but does not remove it.

**Recommendation to CS, his call:** add the per-cell median and the worst and best seed to
Tables 1 and 2 only. They are three columns of existing numbers, they answer Lab 8's Table 2
exactly, and they cost no prose. Leave the IQM and the optimality gap out, with the reasons
above, which Section 8.4 already carries for the IQM.

---

## 4. The three Lab 8 items this paper answers differently, and whether that is defensible

**The ablation table's median and failure count.** Lab 8 includes both because its ablation
removes exploration noise and three of twenty seeds then score zero. Nothing in this study
fails that way: every ablation run completed and produced molecules. The failure count would
be a column of zeros. Adding it would nonetheless answer the lab's question explicitly
rather than leaving a reader to infer it. Cheap. CS's call.

**The sensitivity figure.** Lab 8 varies one setting across five values with ten seeds each
and marks the value used. This study varies four settings jointly, eight configurations, two
seeds each, because the question is what a matched tuning budget does, not what one
hyperparameter does. That is a deliberate difference and Section 8.3 states it. The honest
gap is that **this design cannot attribute the tuning effect to any single hyperparameter**,
which Limitations item 4 says. It would be worth one added clause in 9.3 pointing out that
the lab's one-at-a-time form and this joint form answer different questions, so a reader
does not read the latter as the former.

**The behaviour figure.** Lab 8 shows one patient's doses and says *"a caption must say how
it was chosen"*. The counterpart here would be the scaffold that all five tuned
Albuterol seeds collapsed onto, drawn from molecules already logged. It needs no compute.
It would be strong qualitative evidence for the mechanism the Discussion rests on. It costs
a figure in a paper over the page limit, and chemistry drawing was not in the figure
pipeline. **Recommendation: worth doing only if the page count allows after the cut.**

---

## 5. The one Lab 8 item that cannot be answered

Figure 7 asks whether the critic overestimates the return, comparing the critic's estimate
with the realised discounted return. A2C has a critic and REINFORCE does not, so the
comparison exists for one arm only; and this paper's unexplained finding is **an A2C
shortfall on both objectives**, which is exactly the kind of thing a critic diagnostic
speaks to.

It cannot be done. The critic's value estimates were never logged: `run_index.csv` and
`results/raw/` hold scores and molecules, not value predictions. Producing them means
instrumenting the wrapper and re-running the A2C cells, which is new compute, and compute
is closed at 148 runs. **This is the most interesting thing Lab 8 asks for that this study
cannot supply**, and the honest form is to name it as further work rather than to attempt a
proxy. It should be one sentence in the Conclusion's future work.

---

## 6. The three papers, item by item

### Agarwal et al. 2021 (read in full, 29 December)

| Their recommendation | This paper |
|---|---|
| Interval estimates rather than point estimates | Every cell and every difference carries one |
| Performance profiles | Figures S8, S9, reported in 9.13 |
| Probability of improvement | Figures S6, S7, reported in 9.13 |
| IQM for aggregating across a task suite | Excluded with its reason, two tasks |
| Stated applicability: *"a practical solution that is easily applicable with 3-10 runs per task"* | Five seeds sits inside that range, and Related Work now says so |
| Their Figure 6 validates stratified bootstrap intervals including the percentile form across run counts | The percentile form is what Section 8.4 now names |

### Patterson et al. 2024 (read in full, 29 December; venue resolved from CS's own reading list)

| Their point | This paper |
|---|---|
| Two-stage tuning gives *"an unbiased, confident estimate of performance for that chosen hyperparameter configuration"* | This is the protocol of Section 8.3, now cited there |
| But it *"ignores uncertainty during hyperparameter selection"*, so a configuration chosen on few seeds may not be best on others | **This is precisely the JNK3 result.** Limitations item 10 now names it and cites them |
| Untuned baselines falsely elevate a new method | This is the paper's motivation, and 6.6 carries it |
| Paired comparisons reduce variability | Does not apply here, and 8.4 now says why rather than calling the unpaired form merely conservative |
| Separate seeds for agent and environment | Not done. The scoring function is deterministic, so there is no environment stochasticity to separate |
| Common interval methods under-cover on skewed or long-tailed distributions | **New Limitations item 11**, which the paper previously did not acknowledge at all |
| Calibration baselines, such as a random agent | **Open gap.** See section 7 |

### Henderson et al. 2018 (read in full, 29 December)

| Their point | This paper |
|---|---|
| *"the variance between runs is enough to create statistically different distributions just from varying random seeds"*, ten runs split into two groups of five, t = -9.0916, p = 0.0016 | Now cited in Limitations item 10 as the measured counterpart of the widest cell here |
| Their criticism targets averaging over **N < 5** and selecting top-N trials | This study runs N = 5, reports every run including the failed one, and selects nothing. It is on the right side of both criticisms, which is worth knowing |
| *"there can be no specific number of trials specified as a recommendation"* | So no reviewer can call five wrong on their authority |
| Non-determinism plus intrinsic variance makes results hard to interpret | Already in 6.4 and 10.3, verbatim-checked on 27 December |

---

## 7. The one real gap all three papers share, and it needs CS

Lab 8 draws **two dashed baselines** on its learning curves, a random policy and a fixed
rule, and Patterson et al. argue for **calibration baselines** so a reader can place the
numbers on a scale. This paper has none. Every figure compares REINFORCE with A2C and with
ACEGEN's published values, and nothing says what Top-10 AUC an untrained or random generator
reaches on these two objectives.

The pretrained GRU prior is the natural calibration baseline and it is already in the
repository, used unchanged by every run. **Scoring the prior without training is a run**,
however short, and compute is closed. The options are therefore: declare the absence in
Limitations, or take a published value if one exists and cite it. Neither is mine to decide,
and the first is free.

---

## 8. What was changed in the repository today as a result

All of it factual, none of it touching Section 2, Section 10's judgements, the design, the
margin or any reported number. `scripts/verify.py` passes on 148 runs.

1. `scripts/make_settings_table.py` and **Table S16**, the settings-provenance table, which
   Lab 8 teaches first and which did not exist. Generated from the committed configs, so it
   cannot drift. It shows that of seventeen settings only `total_smiles` and `model` carry
   the same value in both arms as shipped.
2. Section 8.3 now cites Patterson et al. for the two-stage procedure and its unbiasedness,
   and points at Table S16.
3. Section 8.4's account of the unpaired difference interval now gives the real reason, with
   Patterson's condition for when pairing applies.
4. Limitations item 10 now connects the JNK3 instability to Patterson's named drawback and
   to Henderson's two-groups-of-five result.
5. **New Limitations item 11** on interval coverage at five seeds, which the paper did not
   acknowledge.
6. Reference [18] is now the JMLR version, 25(318), 1-63, 2024, from the reading list CS
   supplied, in place of the preprint. The claim rows for [13] and [18] in
   `docs/citation_audit.md` record every clause added today and **are not ticked**.
7. Figure S10 and S11's caption now states the band level, which Lab 8 requires of a caption.

## 9. What is left, in the order it should be done

**CS's, and cheap:**
- Decide on the per-cell median and the worst and best seed in Tables 1 and 2 (section 3).
- Decide on the failure-count column in Table 3 (section 4).
- Decide whether to declare the missing calibration baseline in Limitations (section 7).

**CS's, and not cheap:**
- The claim sentence of Lab 8 section 2.12, which is the Abstract and the Conclusion. The
  Conclusion is an empty section and a missing mandatory element is the lowest band.
- The page limit, which every addition above makes worse: the paper stands at 13,106
  stripped words.

**Blocked on CS and unchanged by this audit:** Methodology 7.2, Discussion 10.1, 10.2 and
the 10.3 reading, and opening the twenty references.
