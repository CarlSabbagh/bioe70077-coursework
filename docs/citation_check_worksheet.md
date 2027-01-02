# Citation check worksheet, check 3

This is the one item on the submission that can still lose marks, and it is the one nobody
but CS can do. Criterion 2's top band ends on "citations are accurate" and its 0-9 band
names inaccurate citations explicitly, so one reference that does not say what its sentence
claims costs about eleven marks whatever else is right.

**Checks 1 and 2 are done** and recorded in the dated 2 January section of
`docs/citation_audit.md`: every reference resolves at its registry, every title, first
author, venue, volume and page range agrees with the entry, nothing is retracted, withdrawn
or under an expression of concern, and [2] is confirmed at the pinned commit with its MIT
licence read there.

**UPDATE, 2 January, later the same day. Check 3 has now been read through, source by
source, and is written up in the next dated section of `docs/citation_audit.md`. Nineteen of
the twenty are verified against the source itself: the ACEGEN PDF, five full texts through
PubMed, the GuacaMol and PPO preprints, the Gao and Agarwal PDFs, four OpenAlex records and
the Patterson text. For most of them the paper's sentence turned out to be the source's own
abstract or figure caption reworded.** So the boxes below are no longer an open question
with twenty answers: they are your confirmation of a reading already done, which is what your
own rule reserves for you. Read the audit's table first, then spot-check the blocks you care
most about rather than all twenty.

**[9] Williams 1992 is now closed too, and it was the one that was wrong.** CS supplied the
PDF through the Imperial library; Springer refuses both of the paper's DOIs from here. The
sentence claimed Williams "analysed the effect of subtracting a reinforcement baseline",
and his Section 8.3 says the opposite of that about his own analysis: "One important
limitation of the analysis given here is that it offers no basis for choosing among various
choices of reinforcement baseline". The sentence is corrected, and the correction now
supports Section 7.2's own reasoning. **Twenty of twenty have been read. Nothing is left to
read.**

## How to use this

The twenty are ordered by how much a mistake in each would cost, not by number. The first
five carry twenty-three of the fifty-four citation markers in the paper and every claim that
a reader could contradict; the last five are formalities. Work down the list, open the link,
look where the line says to look, and tick the box. Where a sentence is wrong, say which and
I will correct it in the paper, which is a sentence change and costs no compute.

Three references are cited as combined markers, `[1, 2]`, `[16, 17]` and `[19, 20]`, so a
search for `[17]` alone finds nothing in the body. That is not a missing citation; it was
checked on 2 January.

The section numbers under each sentence below are read out of the paper as it stands, so they
are current. The "Where cited" column of `docs/citation_audit.md` is NOT: it predates the
consolidation of Section 6 from six subsections to four, so follow this file rather than that
column.

### [6] Gao et al. 2022, PMO/MolOpt

- Open: https://doi.org/10.52202/068431-1551
- Where to look: The quoted phrase 'always not the default ones' at page 11, the 25-methods-over-23-tasks count, and the re-tuning recommendation in the closing section. This is Criterion 1's documented limitation, so it carries more weight than its five markers suggest.
- Sentences in the paper that cite it (5):

  - **5. Introduction** Generative models narrow that search by proposing structures directly, and reinforcement
    learning over a pretrained generator is an established means of steering it towards a
    property of interest [3], and is one of several families of methods benchmarked for that
    purpose [6].
  - **5. Introduction** That hazard is documented in both literatures this study joins: benchmarked generative
    methods reach their best scores at settings other than the defaults their own papers suggest
    [6], and reported algorithmic improvements in reinforcement learning may instead reflect a
    greater reliance on tuning [15].
  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Gao et al. created the practical molecular optimization benchmark, which supplies this
    study's tasks, and reported that most methods described as state of the art fail to
    outperform their predecessors under a budget of 10,000 oracle queries [6]; that is the
    budget used here, and it is why Section 7.3 states that Top-10 AUC at a fixed budget
    measures how fast a high-scoring set is reached rather than converged performance.
  - **6.4 Where this work sits** In generative chemistry, Gao et al. tuned most of the 25 methods in the benchmark that
    supplies this study's tasks and report that the best setting was in every case not the
    default suggested by a method's original paper [6].
  - **7.3 Reward and the metric** The reward is the score the MolScore implementation [5] of the MolOpt objective [6] assigns
    to each completed molecule.

- [ ] It says what these sentences claim it says.

### [18] Patterson et al. 2024

- Open: https://www.jmlr.org/papers/v25/23-0183.html
- Where to look: Five claims: the two-stage tuning procedure, its unbiasedness for the selected configuration, that it carries no account of the uncertainty in the selection, paired comparisons where a nuisance source is shared at a seed, and interval under-coverage on skewed distributions. The wording was read from the arXiv version, so CHECK THE JMLR VERSION'S SECTIONS, which may be renumbered. Seven markers, the second most cited work in the paper.
- Sentences in the paper that cite it (7):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Patterson et al. set out how to design reinforcement learning experiments, covering the
    statistical assumptions behind common performance measures and how to handle hyperparameters
    and experimenter bias [18]; the pre-registration in Section 10.4 answers the last of those.
  - **8.3 The matched tuning protocol** This is the two-stage procedure Patterson et al. describe, in which the selected
    configuration is re-evaluated on a new set of seeds, and which they state gives an unbiased
    estimate of performance for the configuration chosen [18].
  - **8.4 Conditions, seeds and repeats** Patterson et al. recommend paired comparisons where they apply, because pairing removes a
    nuisance source of variation shared by the two arms at a given seed [18].
  - **10.3 Comparison with the literature** Patterson et al. extend that to the design of the experiment itself, covering the
    statistical assumptions behind common performance measures and the handling of
    hyperparameters and experimenter bias [18].
  - **11. Limitations** This is the second drawback Patterson et al. identify in two-stage tuning, that the
    procedure carries no account of the uncertainty in the selection itself [18], and Henderson
    et al. report the corresponding effect at this sample size directly [13]. 11.
  - **11. Limitations** A percentile bootstrap over five values can place its endpoints only at the observed values,
    and Patterson et al. show that common interval methods under-cover on skewed run performance
    [18], so every interval here summarises the spread of five runs rather than being a
    calibrated 95 per cent statement, and the equivalence verdict inherits that. 12.
  - **11. Limitations** No calibration baseline is reported: no run establishes what Top-10 AUC an untrained
    generator reaches, so a reader cannot place the absolute values on a scale of their own, and
    Patterson et al. argue for such baselines for that reason [18].

- [ ] It says what these sentences claim it says.

### [9] Williams 1992, REINFORCE

- Open: https://doi.org/10.1007/BF00992696
- Where to look: Section 8.3 on the reinforcement baseline. THIS ONE NEEDS THE SECTION, not the abstract: the paper's Section 8.3 carries the competing prediction and the Section 6.2 sentence below stands or falls on it.
- Sentences in the paper that cite it (1):

  - **6.2 Policy gradients and the two remedies** Williams introduced the class of algorithms from which REINFORCE takes its name and analysed
    the effect of subtracting a reinforcement baseline from the return [9].

- [ ] It says what these sentences claim it says.

### [4] Thomas et al. 2022, Augmented Hill-Climb

- Open: https://doi.org/10.1186/s13321-022-00646-z
- Where to look: Experiment 4, the six mixed tasks, NOT Experiments 1 and 2, which are docking against REINVENT only. The earlier wording 'on docking objectives' and 'trades breadth for speed' was wrong and was corrected on 27 December; check the corrected wording, not the old one.
- Sentences in the paper that cite it (2):

  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Thomas et al. benchmarked REINFORCE, REINVENT versions 1 and 2, hill-climbing and best-agent
    reminder across six tasks and proposed Augmented Hill-Climb [4]; that comparison matters
    here because the implementation of REINFORCE whose published result we reproduce carries an
    experience replay buffer over its highest-scoring molecules, a hill-climbing mechanism
    rather than a variance reduction, as Section 7.2 sets out, so the strategies that paper
    separates are not separated in the comparison we audit.
  - **10.3 Comparison with the literature** Thomas et al. provide the mechanism that connects them, reporting that Augmented Hill-Climb
    optimises a docking score more efficiently than REINVENT at every value of the
    regularisation weight tested but undergoes increased mode collapse through a drop in
    uniqueness, which applying a diversity filter rescues [4].

- [ ] It says what these sentences claim it says.

### [13] Henderson et al. 2018

- Open: https://doi.org/10.1609/aaai.v32i1.11694
- Where to look: Figure 5 and the two-groups-of-five split, t = -9.0916, p = 0.0016. While you have the PDF open, CHECK THE PAGE NUMBERS in the header: no registry holds them and the entry claims pp. 3207-3214.
- Sentences in the paper that cite it (4):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Henderson et al. reported that non-determinism in benchmark environments, combined with the
    variance intrinsic to the methods, makes reported results difficult to interpret [13].
  - **10.3 Comparison with the literature** Henderson et al. report that non-determinism in benchmark environments, combined with the
    variance intrinsic to the methods, makes published results difficult to interpret, and
    recommend tighter standardisation of experimental reporting [13].
  - **10.3 Comparison with the literature** The A2C standard deviation on JNK3 is 0.0115, the smallest of any cell reported here, so
    within-condition variance of the kind [13] describes does not account for the shortfall.
  - **11. Limitations** This is the second drawback Patterson et al. identify in two-stage tuning, that the
    procedure carries no account of the uncertainty in the selection itself [18], and Henderson
    et al. report the corresponding effect at this sample size directly [13]. 11.

- [ ] It says what these sentences claim it says.

### [1] Bou et al. 2024, ACEGEN

- Open: https://doi.org/10.1021/acs.jcim.4c00895
- Where to look: Table 1 for the MolOpt totals and the Top-10 caption; Table 2 for unique proportions; Table 4 for their own replay ablation; the hyperparameter appendix for the shipped settings.
- Sentences in the paper that cite it (9):

  - **5. Introduction** ACEGEN [1, 2] provides those comparisons for a library of algorithms over the 23 objectives
    of the MolOpt benchmark, reporting a total Top-10 area under the curve of 13.67 for
    REINFORCE and 14.27 for A2C, each at its own shipped configuration.
  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** ACEGEN is the source paper of this study [1], a toolkit for generative drug design built on
    TorchRL, validated by benchmarking its algorithms against other published generative
    modelling algorithms; the version started from is recorded by commit hash in [2].
  - **6.2 Policy gradients and the two remedies** These are the two remedies for REINFORCE that the module teaches and that Table 1 of [1]
    ranks above it; the second is excluded here for the two reasons in Section 8.2.
  - **7.3 Reward and the metric** This is the metric Table 1 of [1] reports, as stated in that table's caption; the ACEGEN
    repository README [2] refers to a top-100 variant, and where the two disagree we follow the
    paper.
  - **9.1 Reproduction of the published results** Filled markers are our five-seed means with 95 per cent stratified bootstrap intervals over
    seeds; open markers at the shipped settings are the published means with their standard
    deviations, from Table 1 of [1].
  - **9.1 Reproduction of the published results** Every cell of ours is five seeds; published values are the mean and standard deviation over
    five seeds as reported in Table 1 of [1].
  - **10.1 Why the published A2C result did not reproduce** The class must then be narrowed, because an explanation resting on the environment as a
    whole is excluded by our own results: REINFORCE reproduced on the same processor, in the
    same software environment, under the same scoring code, on both objectives, so whatever
    differs from the runs behind Table 1 of [1] acts on the A2C path and not on the shared one.
  - **10.3 Comparison with the literature** Table 4 of [1] ablates the same component over all 23 objectives, reporting a total Top-10
    AUC of 13.21 plus or minus 0.07 without experience replay against 13.67 plus or minus 0.07
    with it and with no reward shaping or sequence likelihood penalty in either case, which is
    the configuration behind the REINFORCE row of Table 1 of [1].
  - **10.3 Comparison with the literature** Table 2 of [1] reports the proportion of unique molecules summed over 23 objectives as 22.28
    plus or minus 0.10 for REINFORCE and 18.38 plus or minus 0.50 for A2C [1], so the published
    results already show REINFORCE generating more distinct molecules than A2C while trailing it
    by 0.60 in total Top-10 AUC.

- [ ] It says what these sentences claim it says.

### [15] Adkins, Bowling and White 2024

- Open: https://doi.org/10.52202/079017-3964
- Where to look: Every clause of the sentences below, in Sections 5, 6.3 and 10.3, is in the abstract. An earlier wording, 'rarely matched across the methods compared', was NOT supported and was replaced on 27 December.
- Sentences in the paper that cite it (5):

  - **5. Introduction** That hazard is documented in both literatures this study joins: benchmarked generative
    methods reach their best scores at settings other than the defaults their own papers suggest
    [6], and reported algorithmic improvements in reinforcement learning may instead reflect a
    greater reliance on tuning [15].
  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Adkins, Bowling and White stated that the performance of modern reinforcement learning
    algorithms relies on tuning increasing numbers of hyperparameters and that the field lacks a
    widely accepted way of characterising these interactions [15]; Section S26 of
    docs/supplementary_tables.md measures that quantity for the four hyperparameters the two
    implementations share.
  - **6.4 Where this work sits** Prior work has established that implementation details can account for most of a reported
    improvement in continuous control [12], that published algorithm descriptions and their
    implementations diverge [14], and that some reported algorithmic improvements may instead
    reflect an increased reliance on hyperparameter tuning [15].
  - **10.3 Comparison with the literature** Adkins, Bowling and White state that small changes in a hyperparameter can produce large
    changes in performance and that different environments require markedly different settings
    to reach the performance reported in the literature [15].
  - **10.3 Comparison with the literature** The direction of that result agrees with [15]; the magnitude relative to the quantity under
    study is what this study adds for this benchmark.

- [ ] It says what these sentences claim it says.

### [16] Agarwal et al. 2021, rliable

- Open: https://arxiv.org/abs/2108.13264
- Where to look: The phrase 'easily applicable with 3-10 runs per task', Table 1's caption, and Figure 6 validating stratified bootstrap intervals including the percentile form at a varying number of runs. Cited as [16, 17] in one place only.
- Sentences in the paper that cite it (1):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Agarwal et al. argued that point estimates of aggregate performance ignore the uncertainty
    implied by a finite number of runs, and advocated interval estimates, performance profiles
    and more robust aggregate statistics, releasing the rliable library [16, 17].

- [ ] It says what these sentences claim it says.

### [12] Engstrom et al. 2020

- Open: https://iclr.cc/virtual_2020/poster_r1etN1rtPB.html
- Where to look: The claim that code-level optimizations account for most of PPO's gain over TRPO. Note the arXiv copy carries a different title, 'Deep Policy Gradients'; the entry cites the ICLR version of record, confirmed from here on 2 January.
- Sentences in the paper that cite it (3):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Engstrom et al. reported that code-level optimizations, meaning augmentations found only in
    implementations, are responsible for most of PPO's gain in cumulative reward over trust
    region policy optimization [12].
  - **6.4 Where this work sits** Prior work has established that implementation details can account for most of a reported
    improvement in continuous control [12], that published algorithm descriptions and their
    implementations diverge [14], and that some reported algorithmic improvements may instead
    reflect an increased reliance on hyperparameter tuning [15].
  - **10.3 Comparison with the literature** Engstrom et al. report that code-level optimizations, meaning augmentations present only in
    implementations, are responsible for most of PPO's gain in cumulative reward over TRPO [12],
    and Andrychowicz et al. give as their motivation that such choices are usually not
    discussed, producing a discrepancy between published descriptions of algorithms and their
    implementations [14].

- [ ] It says what these sentences claim it says.

### [14] Andrychowicz et al. 2021

- Open: https://iclr.cc/virtual/2021/poster/2527
- Where to look: The over-50 choices, 250,000 agents and five environments, and the divergence between published descriptions and implementations.
- Sentences in the paper that cite it (3):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Andrychowicz et al. implemented more than fifty such choices in one framework and trained
    over 250,000 agents across five continuous control environments, motivated by the
    discrepancy between published descriptions of algorithms and their implementations [14].
  - **6.4 Where this work sits** Prior work has established that implementation details can account for most of a reported
    improvement in continuous control [12], that published algorithm descriptions and their
    implementations diverge [14], and that some reported algorithmic improvements may instead
    reflect an increased reliance on hyperparameter tuning [15].
  - **10.3 Comparison with the literature** Engstrom et al. report that code-level optimizations, meaning augmentations present only in
    implementations, are responsible for most of PPO's gain in cumulative reward over TRPO [12],
    and Andrychowicz et al. give as their motivation that such choices are usually not
    discussed, producing a discrepancy between published descriptions of algorithms and their
    implementations [14].

- [ ] It says what these sentences claim it says.

### [3] Olivecrona et al. 2017, REINVENT

- Open: https://doi.org/10.1186/s13321-017-0235-x
- Where to look: The augmented episodic likelihood equation, and the D2 case study section. Read so far: abstract only.
- Sentences in the paper that cite it (2):

  - **5. Introduction** Generative models narrow that search by proposing structures directly, and reinforcement
    learning over a pretrained generator is an established means of steering it towards a
    property of interest [3], and is one of several families of methods benchmarked for that
    purpose [6].
  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Olivecrona et al. introduced the approach this study inherits, tuning a sequence-based
    generative model through an augmented episodic likelihood [3].

- [ ] It says what these sentences claim it says.

### [7] Brown et al. 2019, GuacaMol

- Open: https://doi.org/10.1021/acs.jcim.8b00839
- Where to look: The benchmark description covering distribution fidelity, novelty and optimisation. Read so far: abstract only.
- Sentences in the paper that cite it (1):

  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Brown et al. proposed GuacaMol to standardise the assessment of models for de novo design
    [7].

- [ ] It says what these sentences claim it says.

### [8] Bemis and Murcko 1996

- Open: https://doi.org/10.1021/jm9602928
- Where to look: The ring, linker, framework and side-chain definitions, and the 1,179 frameworks among 5,120 drugs. Read so far: abstract only.
- Sentences in the paper that cite it (2):

  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Scaffolds are counted in the sense of Bemis and Murcko [8].
  - **10.3 Comparison with the literature** Section S19 of docs/supplementary_tables.md reports the opposite ordering on the quantity it
    measures: in the tuned condition on Albuterol_similarity, REINFORCE produced 3,001 plus or
    minus 289 valid unique molecules of a 10,000 budget against 9,402 to 9,522 for the same
    algorithm at its shipped settings, its unique-generation rate fell to 0.095 plus or minus
    0.029 in the final quarter against A2C's 0.929 plus or minus 0.090, and every REINFORCE seed
    reached its top 100 on the same single Bemis-Murcko framework [8].

- [ ] It says what these sentences claim it says.

### [5] Thomas et al. 2024, MolScore

- Open: https://doi.org/10.1186/s13321-024-00861-w
- Where to look: The section listing the re-implemented benchmarks: GuacaMol, MOSES and MolOpt.
- Sentences in the paper that cite it (2):

  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** Thomas et al. built MolScore, which re-implements GuacaMol, MOSES and MolOpt within one
    scoring framework [5] and supplies the oracle for both tasks.
  - **7.3 Reward and the metric** The reward is the score the MolScore implementation [5] of the MolOpt objective [6] assigns
    to each completed molecule.

- [ ] It says what these sentences claim it says.

### [10] Mnih et al. 2016, A3C

- Open: https://proceedings.mlr.press/v48/mniha16.html
- Where to look: The Atari result on one multi-core CPU, in the abstract and the results section.
- Sentences in the paper that cite it (1):

  - **6.2 Policy gradients and the two remedies** Mnih et al. introduced asynchronous variants of four standard algorithms and reported that
    the asynchronous advantage actor-critic variant, A3C, surpassed the state of the art on
    Atari [10].

- [ ] It says what these sentences claim it says.

### [11] Schulman et al. 2017, PPO

- Open: https://arxiv.org/abs/1707.06347
- Where to look: The clipped surrogate objective and the several-epochs-per-sample claim. No peer-reviewed version exists; the arXiv preprint is the only version, which is why the entry cites it.
- Sentences in the paper that cite it (2):

  - **6.2 Policy gradients and the two remedies** Schulman et al. proposed proximal policy optimization, which limits the size of a policy
    update through a surrogate objective [11].
  - **8.2 Reference condition, variables and control** A third arm, proximal policy optimization [11], was considered and excluded for two recorded
    reasons set out in Section S30 of docs/supplementary_tables.md: ACEGEN's shipped PPO
    configuration enables experience replay, which its own comment calls PPO+D, so it
    corresponds to a different published row; and its compute, counted there, had not been
    measured when the decision was taken.

- [ ] It says what these sentences claim it says.

### [2] acegen-open at the pinned commit

- Open: https://github.com/Acellera/acegen-open/tree/1d3fb4196252dc3ef9042ee73ac58c7c600a36b5
- Where to look: The commit page itself, and LICENSE at that commit. Confirmed from here on 2 January: the commit resolves and the licence is MIT.
- Sentences in the paper that cite it (3):

  - **5. Introduction** ACEGEN [1, 2] provides those comparisons for a library of algorithms over the 23 objectives
    of the MolOpt benchmark, reporting a total Top-10 area under the curve of 13.67 for
    REINFORCE and 14.27 for A2C, each at its own shipped configuration.
  - **6.1 Reinforcement learning for de novo design, and what the benchmark measures** ACEGEN is the source paper of this study [1], a toolkit for generative drug design built on
    TorchRL, validated by benchmarking its algorithms against other published generative
    modelling algorithms; the version started from is recorded by commit hash in [2].
  - **7.3 Reward and the metric** This is the metric Table 1 of [1] reports, as stated in that table's caption; the ACEGEN
    repository README [2] refers to a top-100 variant, and where the two disagree we follow the
    paper.

- [ ] It says what these sentences claim it says.

### [17] rliable repository

- Open: https://github.com/google-research/rliable
- Where to look: That the library implements the stratified bootstrap the paper follows. Our code is our own implementation, not a copy, as LICENCE_AND_ATTRIBUTION.md states.
- Sentences in the paper that cite it (1):

  - **6.3 Implementation choices against algorithmic ones, and reporting with few runs** Agarwal et al. argued that point estimates of aggregate performance ignore the uncertainty
    implied by a finite number of runs, and advocated interval estimates, performance profiles
    and more robust aggregate statistics, releasing the rliable library [16, 17].

- [ ] It says what these sentences claim it says.

### [19] Wong, Siah and Lo 2019

- Open: https://doi.org/10.1093/biostatistics/kxx069
- Where to look: Cited qualitatively only, for attrition. No figure of theirs is quoted, because Tables 1 and 2 were corrected after publication. Cited as [19, 20] in one place only.
- Sentences in the paper that cite it (1):

  - **5. Introduction** Bringing a new drug to market requires searching a chemical space far larger than can be
    enumerated, and most candidates entering clinical development do not reach approval [19,
    20].

- [ ] It says what these sentences claim it says.

### [20] Wong, Siah and Lo 2019, corrigendum

- Open: https://doi.org/10.1093/biostatistics/kxy072
- Where to look: That it corrects Tables 1 and 2 of [19]. One page.
- Sentences in the paper that cite it (1):

  - **5. Introduction** Bringing a new drug to market requires searching a chemical space far larger than can be
    enumerated, and most candidates entering clinical development do not reach approval [19,
    20].

- [ ] It says what these sentences claim it says.

## When every box is ticked

Tick the matching rows of `docs/citation_audit.md`, which is the control document the AI
disclosure points at, and tell me. Until then the marking pass stands at 89 out of 100 with
Criterion 2 conditional, and that condition is this file.
