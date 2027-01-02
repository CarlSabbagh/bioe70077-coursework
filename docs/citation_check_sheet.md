# Citation check sheet, 2 January 2027

One block per reference. On the left, every sentence of the compiled paper that cites it.
On the right, the line from the source itself, read on 2 January. Your check is whether the
quote supports the sentence. You do not need to read the paper to do that, because for
nineteen of the twenty the claim lives in the abstract or a figure caption. [12], [14] and
[15] were read in full on 2 January, so their quotes come from the article text.

Ordered by cost of error: the references the paper leans on hardest come first. If you only
have twenty minutes, do [1], [18], [9], [6] and [13] and stop; those five carry 27 of the 59
citing sentences in the paper.

Tick the box when you are satisfied. The tick is yours, not mine.

## [1] Bou et al., ACEGEN, JCIM 2024

- [ ] I have checked this one

Link: https://doi.org/10.1021/acs.jcim.4c00895  
Where to look: The PDF is in the project files as `papers/ci4c00895.pdf`. Look at Table 1's caption, Table 2's Unique row and Table 4's first two columns.

**What the source says:**

- Table 1 caption: "Area Under the Curve (AUC) of the Top 10 Molecules ... Each algorithm was run 5 times with different seeds"
- Table 1: Albuterol_similarity REINFORCE 0.68, A2C 0.82; JNK3 REINFORCE 0.75, A2C 0.74; totals 13.67, 14.27, 14.65, 15.80, with PPO and PPOD on separate rows
- Table 2: Unique 22.28 (REINFORCE) against 18.38 (A2C). Table 4: total 13.21 +- 0.07 without experience replay against 13.67 +- 0.07 with it

**Your sentences that cite it:**

> ACEGEN [1, 2] provides those comparisons for a library of algorithms over the 23 objectives of the MolOpt benchmark, reporting a total Top-10 area under the curve of 13.67 for REINFORCE and 14.27 for A2C, each at its own shipped configuration.

> ACEGEN is the source paper of this study [1], a toolkit for generative drug design built on TorchRL, validated by benchmarking its algorithms against other published generative modelling algorithms; the version started from is recorded by commit hash in [2].

> These are the two remedies for REINFORCE that the module teaches and that Table 1 of [1] ranks above it; the second is excluded here for the two reasons in Section 8.2.

> Methodology ## 7.1 What is inherited and what is ours We used the ACEGEN implementation [1, 2] of REINFORCE and A2C unchanged, at commit 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5, except for two reproducibility fixes applied through a wrapper that does not edit any ACEGEN file.

> This is the metric Table 1 of [1] reports, as stated in that table's caption; the ACEGEN repository README [2] refers to a top-100 variant, and where the two disagree we follow the paper.

> Filled markers are our five-seed means with 95 per cent stratified bootstrap intervals over seeds; open markers at the shipped settings are the published means with their standard deviations, from Table 1 of [1].

> Every cell of ours is five seeds; published values are the mean and standard deviation over five seeds as reported in Table 1 of [1].

> The class must then be narrowed, because an explanation resting on the environment as a whole is excluded by our own results: REINFORCE reproduced on the same processor, in the same software environment, under the same scoring code, on both objectives, so whatever differs from the runs behind Table 1 of [1] acts on the A2C path and not on the shared one.

> Table 4 of [1] ablates the same component over all 23 objectives, reporting a total Top-10 AUC of 13.21 plus or minus 0.07 without experience replay against 13.67 plus or minus 0.07 with it and with no reward shaping or sequence likelihood penalty in either case, which is the configuration behind the REINFORCE row of Table 1 of [1].

> Table 2 of [1] reports the proportion of unique molecules summed over 23 objectives as 22.28 plus or minus 0.10 for REINFORCE and 18.38 plus or minus 0.50 for A2C [1], so the published results already show REINFORCE generating more distinct molecules than A2C while trailing it by 0.60 in total Top-10 AUC.

---

## [18] Patterson et al. 2024, Empirical Design in RL, JMLR 25(318)

- [ ] I have checked this one

Link: https://www.jmlr.org/papers/v25/23-0183.html  
Where to look: The citation line is on the JMLR page. For the claims, search the PDF for each quote.

**What the source says:**

- Two-stage tuning "provides an unbiased, confident estimate of performance for that chosen hyperparameter configuration"
- Its second drawback of two is that it "ignores uncertainty during hyperparameter selection"
- Pairing "allows us to account for sources of variation due to the environment or initialization"
- "the percentile bootstrap fails when too few samples are used"
- Calibration baselines "make your results easier for the non-expert to interpret"
- Its own key-insight list: "in almost all cases 5 runs is insufficient to make strong claims" (this is what Limitations item 11 now states)

**Your sentences that cite it:**

> Patterson et al. set out how to design reinforcement learning experiments, covering the statistical assumptions behind common performance measures and how to handle hyperparameters and experimenter bias [18]; the pre-registration in Section 10.4 answers the last of those.

> This is the two-stage procedure Patterson et al. describe, in which the selected configuration is re-evaluated on a new set of seeds, and which they state gives an unbiased estimate of performance for the configuration chosen [18].

> Patterson et al. recommend paired comparisons where they apply, because pairing removes a nuisance source of variation shared by the two arms at a given seed [18].

> Patterson et al. extend that to the design of the experiment itself, covering the statistical assumptions behind common performance measures and the handling of hyperparameters and experimenter bias [18].

> This is the second drawback Patterson et al. identify in two-stage tuning, that the procedure carries no account of the uncertainty in the selection itself [18], and Henderson et al. report the corresponding effect at this sample size directly [13].

> A percentile bootstrap over five values can place its endpoints only at the observed values, and Patterson et al. state that five runs is insufficient for strong claims in almost all cases [18], so every interval here summarises the spread of five runs rather than being a calibrated 95 per cent statement, and the equivalence verdict inherits that.

> No calibration baseline is reported: no run establishes what Top-10 AUC an untrained generator reaches, so a reader cannot place the absolute values on a scale of their own, and Patterson et al. argue for such baselines for that reason [18].

---

## [9] Williams 1992, REINFORCE

- [ ] I have checked this one

Link: doi:10.1007/BF00992696 (paywalled; you already have the PDF)  
Where to look: You already opened this one and sent me the PDF. Section 8.3 and Section 4.

**What the source says:**

- Section 8.3: "One important limitation of the analysis given here is that it offers no basis for choosing among various choices of reinforcement baseline in REINFORCE algorithms"
- Section 4: "the analytical results given here offer no basis for comparing various choices"
- THIS IS THE ONE THAT WAS WRONG. The sentence used to say he analysed the effect of subtracting a baseline. It now says he found no analytical basis for choosing one.

**Your sentences that cite it:**

> ## 6.2 Policy gradients and the two remedies Williams introduced the class of algorithms from which REINFORCE takes its name, whose defining update subtracts a reinforcement baseline b, and found no analytical basis for choosing one [9].

---

## [6] Gao et al. 2022, sample efficiency benchmark

- [ ] I have checked this one

Link: https://arxiv.org/abs/2206.12411  
Where to look: The PDF is in the project files as `papers/2206.12411v2.pdf`. Read the abstract and Section 5.

**What the source says:**

- "most 'state-of-the-art' methods fail to outperform their predecessors under a limited oracle budget allowing 10K queries"
- "the optimal set of hyper-parameters is always not the default ones suggested by a method's original paper"
- Its own metric: "the area under the curve (AUC) of the top-10 average performance versus oracle calls" (this is the second, independent source for Top-10)

**Your sentences that cite it:**

> Generative models narrow that search by proposing structures directly, and reinforcement learning over a pretrained generator is an established means of steering it towards a property of interest [3], and is one of several families of methods benchmarked for that purpose [6].

> That hazard is documented in both literatures this study joins: benchmarked generative methods reach their best scores at settings other than the defaults their own papers suggest [6], and reported algorithmic improvements in reinforcement learning may instead reflect a greater reliance on tuning [15].

> Gao et al. created the practical molecular optimization benchmark, which supplies this study's tasks, and reported that most methods described as state of the art fail to outperform their predecessors under a budget of 10,000 oracle queries [6]; that is the budget used here, and it is why Section 7.3 states that Top-10 AUC at a fixed budget measures how fast a high-scoring set is reached rather than converged performance.

> In generative chemistry, Gao et al. tuned most of the 25 methods in the benchmark that supplies this study's tasks and report that the best setting was in every case not the default suggested by a method's original paper [6].

> ## 7.3 Reward and the metric The reward is the score the MolScore implementation [5] of the MolOpt objective [6] assigns to each completed molecule.

---

## [13] Henderson et al. 2018, Deep RL that Matters

- [ ] I have checked this one

Link: https://ojs.aaai.org/index.php/AAAI/article/view/11694  
Where to look: You sent me this PDF. The seed-split experiment and the N<5 criticism.

**What the source says:**

- It splits ten seeds into two sets of five, averages each, and reports t = -9.0916, p = 0.0016 between the two averages
- Its own criticism targets results "averaged over only small number of trials (N < 5)", so five seeds sits on the right side of it
- Page footers: first page 3207, last page 3214, confirming the page range

**Your sentences that cite it:**

> Henderson et al. reported that non-determinism in benchmark environments, combined with the variance intrinsic to the methods, makes reported results difficult to interpret [13].

> Henderson et al. report that non-determinism in benchmark environments, combined with the variance intrinsic to the methods, makes published results difficult to interpret, and recommend tighter standardisation of experimental reporting [13].

> The A2C standard deviation on JNK3 is 0.0115, the smallest of any cell reported here, so within-condition variance of the kind [13] describes does not account for the shortfall.

> This is the second drawback Patterson et al. identify in two-stage tuning, that the procedure carries no account of the uncertainty in the selection itself [18], and Henderson et al. report the corresponding effect at this sample size directly [13].

---

## [15] Adkins et al. 2024, hyperparameters in RL

- [ ] I have checked this one

Link: https://doi.org/10.52202/079017-3964  
Where to look: Read the abstract.

**What the source says:**

- "The performance of modern reinforcement learning algorithms critically relies on tuning ever-increasing numbers of hyperparameters"
- "small changes in a hyperparameter can lead to drastic changes in performance, and different environments require very different hyperparameter settings to achieve state-of-the-art performance reported in the literature"
- "several algorithmic performance improvements may, in fact, be a result of an increased reliance on hyperparameter tuning"

**Your sentences that cite it:**

> That hazard is documented in both literatures this study joins: benchmarked generative methods reach their best scores at settings other than the defaults their own papers suggest [6], and reported algorithmic improvements in reinforcement learning may instead reflect a greater reliance on tuning [15].

> Adkins, Bowling and White stated that the performance of modern reinforcement learning algorithms relies on tuning increasing numbers of hyperparameters and that the field lacks a widely accepted way of characterising these interactions [15]; Section S26 of `docs/supplementary_tables.md` measures that quantity for the four hyperparameters the two implementations share.

> ## 6.4 Where this work sits Prior work has established that implementation details can account for most of a reported improvement in continuous control [12], that published algorithm descriptions and their implementations diverge [14], and that some reported algorithmic improvements may instead reflect an increased reliance on hyperparameter tuning [15].

> Adkins, Bowling and White state that small changes in a hyperparameter can produce large changes in performance and that different environments require markedly different settings to reach the performance reported in the literature [15].

> The direction of that result agrees with [15]; the magnitude relative to the quantity under study is what this study adds for this benchmark.

---

## [4] Thomas et al. 2022, Augmented Hill-Climb

- [ ] I have checked this one

Link: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9531503/  
Where to look: Read the abstract and the Fig. 3 caption.

**What the source says:**

- Fig. 3 caption (corrected 2 Jan; it is Figure 3, not Figure 4): AHC is "more efficient at optimizing docking score at all levels of sigma but undergoes increased mode collapse via a drop in uniqueness", with "mode collapse rescued by applying a diversity filter"
- The abstract lists the six strategies in the order Section 10.3 gives them

**Your sentences that cite it:**

> Thomas et al. benchmarked REINFORCE, REINVENT versions 1 and 2, hill-climbing and best-agent reminder across six tasks and proposed Augmented Hill-Climb [4]; that comparison matters here because the implementation of REINFORCE whose published result we reproduce carries an experience replay buffer over its highest-scoring molecules, a hill-climbing mechanism rather than a variance reduction, as Section 7.2 sets out, so the strategies that paper separates are not separated in the comparison we audit.

> Thomas et al. provide the mechanism that connects them, reporting that Augmented Hill-Climb optimises a docking score more efficiently than REINVENT at every value of the regularisation weight tested but undergoes increased mode collapse through a drop in uniqueness, which applying a diversity filter rescues [4].

> REINFORCE as shipped in this toolkit carries a hill-climbing replay over its hundred best molecules, so the collapse in Section S19 is the behaviour that family is known to produce [4], surfacing here only once the learning rate is raised by tuning.

---

## [5] Thomas et al., MolScore, J Cheminform 2024

- [ ] I have checked this one

Link: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11141043/  
Where to look: Read the abstract.

**What the source says:**

- "MolScore re-implements commonly used benchmarks in the field (such as GuacaMol, MOSES, and MolOpt)"
- The body names the legacy QSAR models used for DRD2, GSK3-beta and JNK3, which is the oracle both our tasks use

**Your sentences that cite it:**

> Thomas et al. built MolScore, which re-implements GuacaMol, MOSES and MolOpt within one scoring framework [5] and supplies the oracle for both tasks.

> ## 7.3 Reward and the metric The reward is the score the MolScore implementation [5] of the MolOpt objective [6] assigns to each completed molecule.

---

## [16] Agarwal et al. 2021, Statistical Precipice

- [ ] I have checked this one

Link: https://arxiv.org/abs/2108.13264  
Where to look: The PDF is in the project files. Read the abstract and Figure 6.

**What the source says:**

- "easily applicable with 3-10 runs per task" is the source's own phrase
- Figure 6 is "Validating 95% Stratified Bootstrap CIs for a varying number of runs" and finds "percentile CIs provide good interval estimates for as few as N = 10 runs"

**Your sentences that cite it:**

> Agarwal et al. argued that point estimates of aggregate performance ignore the uncertainty implied by a finite number of runs, and advocated interval estimates, performance profiles and more robust aggregate statistics, releasing the rliable library [16, 17].

---

## [17] rliable repository

- [ ] I have checked this one

Link: https://github.com/google-research/rliable  
Where to look: Check it exists and is the library the paper names.

**What the source says:**

- The implementation of [16]'s methods, cited together with it as [16, 17]

**Your sentences that cite it:**

> Agarwal et al. argued that point estimates of aggregate performance ignore the uncertainty implied by a finite number of runs, and advocated interval estimates, performance profiles and more robust aggregate statistics, releasing the rliable library [16, 17].

---

## [11] Schulman et al. 2017, PPO

- [ ] I have checked this one

Link: https://arxiv.org/abs/1707.06347  
Where to look: Read the abstract and the Section 3 heading.

**What the source says:**

- Section 3 is titled "Clipped Surrogate Objective"; the abstract says "optimizing a 'surrogate' objective function"
- Also: "A2C stands for advantage actor critic, and is a synchronous version of A3C"

**Your sentences that cite it:**

> Schulman et al. proposed proximal policy optimization, which limits the size of a policy update through a surrogate objective [11].

> A third arm, proximal policy optimization [11], was considered and excluded for two recorded reasons set out in Section S30 of `docs/supplementary_tables.md`: ACEGEN's shipped PPO configuration enables experience replay, which its own comment calls PPO+D, so it corresponds to a different published row; and its compute, counted there, had not been measured when the decision was taken.

---

## [12] Engstrom et al. 2020, Implementation Matters

- [ ] I have checked this one

Link: https://arxiv.org/abs/2005.12729  
Where to look: Read the abstract.

**What the source says:**

- "code-level optimizations: algorithm augmentations found only in implementations"
- these "are responsible for most of PPO's gain in cumulative reward over TRPO"

**Your sentences that cite it:**

> Engstrom et al. reported that code-level optimizations, meaning augmentations found only in implementations, are responsible for most of PPO's gain in cumulative reward over trust region policy optimization [12].

> ## 6.4 Where this work sits Prior work has established that implementation details can account for most of a reported improvement in continuous control [12], that published algorithm descriptions and their implementations diverge [14], and that some reported algorithmic improvements may instead reflect an increased reliance on hyperparameter tuning [15].

> Engstrom et al. report that code-level optimizations, meaning augmentations present only in implementations, are responsible for most of PPO's gain in cumulative reward over TRPO [12], and Andrychowicz et al. give as their motivation that such choices are usually not discussed, producing a discrepancy between published descriptions of algorithms and their implementations [14].

---

## [14] Andrychowicz et al. 2021, What Matters in On-Policy RL

- [ ] I have checked this one

Link: https://openreview.net/forum?id=nIAxjsniDzg (also arXiv:2006.05990)  
Where to look: Read the abstract.

**What the source says:**

- ">50 such 'choices'", "over 250'000 agents", "five continuous control environments"
- "discrepancy between published descriptions of algorithms and their implementations"

**Your sentences that cite it:**

> Andrychowicz et al. implemented more than fifty such choices in one framework and trained over 250,000 agents across five continuous control environments, motivated by the discrepancy between published descriptions of algorithms and their implementations [14].

> ## 6.4 Where this work sits Prior work has established that implementation details can account for most of a reported improvement in continuous control [12], that published algorithm descriptions and their implementations diverge [14], and that some reported algorithmic improvements may instead reflect an increased reliance on hyperparameter tuning [15].

> Engstrom et al. report that code-level optimizations, meaning augmentations present only in implementations, are responsible for most of PPO's gain in cumulative reward over TRPO [12], and Andrychowicz et al. give as their motivation that such choices are usually not discussed, producing a discrepancy between published descriptions of algorithms and their implementations [14].

---

## [2] acegen-open repository at commit 1d3fb41

- [ ] I have checked this one

Link: https://github.com/Acellera/acegen-open/tree/1d3fb4196252dc3ef9042ee73ac58c7c600a36b5  
Where to look: Check the LICENSE file and that the commit exists.

**What the source says:**

- MIT License, copyright line `www.compscience.org`, read at the pinned commit

**Your sentences that cite it:**

> ACEGEN [1, 2] provides those comparisons for a library of algorithms over the 23 objectives of the MolOpt benchmark, reporting a total Top-10 area under the curve of 13.67 for REINFORCE and 14.27 for A2C, each at its own shipped configuration.

> ACEGEN is the source paper of this study [1], a toolkit for generative drug design built on TorchRL, validated by benchmarking its algorithms against other published generative modelling algorithms; the version started from is recorded by commit hash in [2].

> Methodology ## 7.1 What is inherited and what is ours We used the ACEGEN implementation [1, 2] of REINFORCE and A2C unchanged, at commit 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5, except for two reproducibility fixes applied through a wrapper that does not edit any ACEGEN file.

> This is the metric Table 1 of [1] reports, as stated in that table's caption; the ACEGEN repository README [2] refers to a top-100 variant, and where the two disagree we follow the paper.

---

## [3] Olivecrona et al. 2017

- [ ] I have checked this one

Link: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5583141/  
Where to look: Read the abstract.

**What the source says:**

- "augmented episodic likelihood" is the abstract's own phrase; the DRD2 case study and the fine-tuning of a pre-trained RNN are in the body

**Your sentences that cite it:**

> Generative models narrow that search by proposing structures directly, and reinforcement learning over a pretrained generator is an established means of steering it towards a property of interest [3], and is one of several families of methods benchmarked for that purpose [6].

> Olivecrona et al. introduced the approach this study inherits, tuning a sequence-based generative model through an augmented episodic likelihood [3].

---

## [7] Brown et al., GuacaMol, JCIM 2019

- [ ] I have checked this one

Link: https://arxiv.org/abs/1811.09621  
Where to look: Read the abstract.

**What the source says:**

- "To standardize the assessment of both classical and neural models for de novo molecular design, we propose an evaluation framework, GuacaMol"

**Your sentences that cite it:**

> Brown et al. proposed GuacaMol to standardise the assessment of models for de novo design [7].

---

## [8] Bemis and Murcko 1996

- [ ] I have checked this one

Link: https://pubmed.ncbi.nlm.nih.gov/8709122/  
Where to look: Read the abstract.

**What the source says:**

- "group the atoms of each drug molecule into ring, linker, framework, and side chain atoms"

**Your sentences that cite it:**

> Scaffolds are counted in the sense of Bemis and Murcko [8].

> Section S19 of `docs/supplementary_tables.md` reports the opposite ordering on the quantity it measures: in the tuned condition on Albuterol_similarity, REINFORCE produced 3,001 plus or minus 289 valid unique molecules of a 10,000 budget against 9,402 to 9,522 for the same algorithm at its shipped settings, its unique-generation rate fell to 0.095 plus or minus 0.029 in the final quarter against A2C's 0.929 plus or minus 0.090, and every REINFORCE seed reached its top 100 on the same single Bemis-Murcko framework [8].

---

## [10] Mnih et al. 2016, A3C

- [ ] I have checked this one

Link: https://arxiv.org/abs/1602.01783  
Where to look: Read the abstract.

**What the source says:**

- "asynchronous variants of four standard reinforcement learning algorithms"
- "an asynchronous variant of actor-critic, surpasses the current state-of-the-art on the Atari domain"

**Your sentences that cite it:**

> Mnih et al. introduced asynchronous variants of four standard algorithms and reported that the asynchronous advantage actor-critic variant, A3C, surpassed the state of the art on Atari [10].

---

## [19] Wong et al. 2019, clinical trial success rates

- [ ] I have checked this one

Link: https://doi.org/10.1093/biostatistics/kxx069  
Where to look: Read the abstract.

**What the source says:**

- The aggregate success rates and the 3.4 per cent oncology figure are in the abstract, which is all Section 5 claims

**Your sentences that cite it:**

> Introduction Bringing a new drug to market requires searching a chemical space far larger than can be enumerated, and most candidates entering clinical development do not reach approval [19, 20].

---

## [20] Wong et al. 2019, corrigendum

- [ ] I have checked this one

Link: https://doi.org/10.1093/biostatistics/kxy072  
Where to look: Read the abstract.

**What the source says:**

- The correction to [19], cited together with it as [19, 20]

**Your sentences that cite it:**

> Introduction Bringing a new drug to market requires searching a chemical space far larger than can be enumerated, and most candidates entering clinical development do not reach approval [19, 20].

---
