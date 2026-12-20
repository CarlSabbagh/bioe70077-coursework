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

| # | Short form | Where cited | What the sentence claims it says | Opened | Checks 1-3 |
|---|---|---|---|---|---|
| 1 | Bou et al. 2024, ACEGEN | 5, 6.1, 7.3, 9.x, 10.3 | Source paper; a TorchRL toolkit benchmarked against published generative algorithms; Table 1 totals; Table 2 unique proportions | yes, 15 Dec | Table 1 confirmed by CS 15 Dec; Table 2 still to confirm |
| 2 | acegen-open repository | 5, 7.1, 7.3 | MIT licence; the commit the work was built from | yes | hash recorded in CLAUDE.md and README |
| 3 | Olivecrona et al. 2017, REINVENT | 5, 6.1 | Tunes a sequence generative model by augmented episodic likelihood; D2 case study | | |
| 4 | Thomas et al. 2022, Augmented Hill-Climb | 6.1, 10.3 | Benchmarks REINFORCE, REINVENT 1 and 2, hill-climbing and best-agent reminder on docking tasks | | |
| 5 | Thomas et al. 2024, MolScore | 6.2, 7.3 | Re-implements GuacaMol, MOSES and MolOpt in one scoring framework | | |
| 6 | Gao et al. 2022, PMO/MolOpt | 5, 6.2, 7.3 | 23 tasks, 25 algorithms, a 10,000-query budget; most state-of-the-art methods do not beat their predecessors under it | | |
| 7 | Brown et al. 2019, GuacaMol | 6.2 | A standardised benchmark covering distribution fidelity, novelty and optimisation | | |
| 8 | Bemis and Murcko 1996 | 6.2, 9.6, 10.3 | Ring, linker, framework and side-chain decomposition; 1,179 frameworks among 5,120 drugs | | |
| 9 | Williams 1992 | 6.3, 7.2 | Introduces REINFORCE; analyses the reinforcement baseline; Section 8.3 carries the competing prediction | retrieved 9 Dec in this project | RE-READ Section 8.3 before accepting the Section 6.3 sentence |
| 10 | Mnih et al. 2016, A3C | 6.3 | Asynchronous actor-critic surpassed the Atari state of the art on one multi-core CPU | | |
| 11 | Schulman et al. 2017, PPO | 6.3, 8.2 | A clipped surrogate objective permitting several epochs per sample | | CONFIRM whether to cite the arXiv preprint or a later version |
| 12 | Engstrom et al. 2020 | 6.4, 10.3 | Code-level optimizations account for most of PPO's gain over TRPO | | Retrieved as arXiv:2005.12729; an ICLR 2020 version is likely. Confirm the venue |
| 13 | Henderson et al. 2018 | 6.4, 10.3 | Non-determinism plus intrinsic variance makes deep RL results hard to interpret | | |
| 14 | Andrychowicz et al. 2020 | 6.4, 10.3 | Over 50 implementation choices, 250,000 agents, five environments; published descriptions and implementations diverge | | Retrieved as arXiv:2006.05990; confirm whether to cite the conference version |
| 15 | Adkins, Bowling and White 2024 | 6.5, 10.3 | Small hyperparameter changes produce large performance changes; no accepted way to characterise the interactions | | |
| 16 | Agarwal et al. 2021, rliable | 6.5, 8.4 | Point estimates ignore uncertainty from finite runs; recommends interval estimates and robust aggregates | | |
| 17 | rliable repository | 6.5, 8.4 | The library the bootstrap procedure follows | | |
| 18 | Patterson et al. 2023 | 6.5, 10.3 | How to design RL experiments: performance measures, variation, hyperparameters, experimenter bias | | Retrieved as arXiv:2304.01315 |
| 19 | Wong, Siah and Lo 2019 | 5 | Most candidates entering clinical development do not reach approval | | Cited qualitatively only. Its Tables 1 and 2 were corrected after publication, so no figure from it is quoted |
| 20 | Wong, Siah and Lo 2018, corrigendum | 5, 15 | The correction to Tables 1 and 2 of [19] | | |

## Sources named in the paper's own comments but NOT yet retrieved

None. Every citation point marked `[CITATION NEEDED]` in the draft has been closed.

## Rule for anything added later

No reference enters Section 15 without a row here, and no row is ticked by anyone but
CS. The AI disclosure records that the retrieval was done through the OpenAlex connector
and that the verification was not.
