# Literature comparison table

Section 7 of the coursework brief asks for a comparison table built while reading, with one
row per related paper and columns for method, environment, contribution, baseline, metrics,
strengths, limitations and relevance. This is that table. Section 10.3 of the paper argues
the comparison in prose, as element 10 requires; the table is the working record behind it,
kept because a reader checking the paper's positioning should see what each paper was taken
to say and where that was read.

**Source rule.** Every cell comes from `docs/citation_audit.md`, which records what was
retrieved, where it was read and in whose hands the reading was. Nothing here is written
from memory of a paper. **No row of the citation audit is ticked**: retrieval is not
verification, and opening each source to confirm it says what the citing sentence claims is
Carl's, not an assistant's. Read every cell below as "what the audit records", not as "what
has been verified".

**Scope.** The nine papers the study is positioned against. The other eleven references are
cited for a single fact each and are not comparison points.

| # | Paper | Method | Environment | Contribution | Baseline | Metrics | Strengths | Limitations | Relevance to this study |
|---|---|---|---|---|---|---|---|---|---|
| [1] | Bou et al. 2024, ACEGEN | A TorchRL toolkit with a library of RL algorithms over a pretrained SMILES generator | 23 MolOpt objectives, 10,000-molecule budget | Benchmarks REINFORCE, A2C, PPO, PPOD, AHC and REINVENT in one codebase | Each algorithm against the others, each at its own shipped configuration | Top-10 AUC summed over 23 objectives; Table 2 unique proportions | One codebase, one budget, published configs and an open repository | Each algorithm is run at its own defaults, and the commit behind the published table is not identified | The source paper. This study re-runs two of its cells and asks whether the ranking holds when the configurations are matched |
| [6] | Gao et al. 2022, PMO/MolOpt | A benchmark comparing generative optimisation methods under a fixed query budget | 23 tasks, 25 algorithms, 10,000 queries | Shows most recent methods do not beat their predecessors under a budget, and that defaults are never the best settings | Each method against its own published form | Top-k AUC under a query budget | Tunes most of the methods it compares, which few benchmarks do | Does not isolate why a method improves, and tunes each method over its own space | The documented limitation this study's motivation rests on: if defaults are never best, a ranking taken at defaults is not a ranking of algorithms |
| [4] | Thomas et al. 2022, Augmented Hill-Climb | A hill-climbing variant of REINVENT's augmented likelihood | Six tasks of varying difficulty, one a docking objective, plus two docking experiments | Shows AHC optimises a docking score more efficiently at every sigma but collapses to fewer unique molecules | REINFORCE, REINVENT 1 and 2, hill-climbing, best-agent reminder | Docking score, unique molecules, a diversity filter's effect | Compares several algorithms in one setting and reports the cost of its gain | No general breadth-for-speed trade is claimed, and the six-task set is one experiment of five | The closest published comparison of REINFORCE-family algorithms on molecules, and the source of the hill-climbing mechanism this study ablates |
| [12] | Engstrom et al. 2020 | Ablation of code-level optimizations in PPO against TRPO | Continuous-control benchmarks | Attributes most of PPO's reported gain over TRPO to code-level optimizations, not the algorithm | PPO as published, TRPO as published, and each stripped of code-level choices | Episodic return | Isolates the mechanism by ablating one component at a time | Covers one algorithm pair in one domain | The genre this study belongs to, and the form its own replay ablation takes: a reported algorithmic advantage traced to a component |
| [14] | Andrychowicz et al. 2021 | A large-scale study of implementation choices in on-policy RL | Five continuous-control environments, 250,000 agents | Measures over 50 implementation choices and shows published descriptions and implementations diverge | Each choice against the alternatives, at a matched budget | Episodic return across choices | The widest matched comparison of implementation choices available | The scale is far beyond one student's compute, and the domain is control, not molecules | Sets the standard this study is measured against on matching, and shows that a paper's text and its code can differ, which is why this study records a commit |
| [13] | Henderson et al. 2018 | Reproducibility study of deep policy-gradient methods | Continuous-control benchmarks | Shows non-determinism and intrinsic variance make results hard to interpret; ten runs split into two groups of five differed significantly | Each algorithm against itself across seeds and codebases | Episodic return, with variance across seeds | Quantifies seed variance rather than asserting it | Its criticism targets averaging over fewer than five runs and selecting top-N trials | The measured counterpart of this study's widest cell, and the reason five seeds and reporting every run are the design, not a convenience |
| [16] | Agarwal et al. 2021, rliable | Statistical reporting for RL with few runs | Benchmark suites, Atari among them | Recommends interval estimates, performance profiles and robust aggregates over point estimates | Point estimates as usually reported | Stratified bootstrap intervals, performance profiles, probability of improvement, interquartile mean | Validates the percentile stratified bootstrap at a varying number of runs | The interquartile mean is for aggregating across a task suite, which two tasks are not | The uncertainty method this study uses, and its authors' own statement that the recommendations apply with three to ten runs per task |
| [18] | Patterson et al. 2024 | A guide to empirical design in RL | Not an experiment; a methodology | Sets out performance measures, sources of variation, hyperparameter procedures and experimenter bias | Not applicable | Not applicable | States the two-stage tuning procedure and its unbiasedness for the configuration chosen | Also states that the procedure carries no account of the uncertainty in the selection | Endorses this study's protocol and names the pitfall its widest cell instantiates, so it is cited on both sides |
| [15] | Adkins, Bowling and White 2024 | A study of hyperparameter sensitivity in RL | RL benchmarks | Shows small hyperparameter changes produce large performance changes, and that some reported improvements may reflect increased reliance on tuning | Methods against themselves across hyperparameters | Performance across hyperparameter settings | Puts a measured claim under an argument usually made informally | States that no accepted way of characterising the interactions exists | The second documented limitation behind this study's motivation, and the literature's name for its sensitivity result |

## What the table shows about this study's position

Three of the nine papers run a controlled audit of a reported improvement ([12], [14],
[13]), and this study is one of those in form. Two establish the limitation that motivates it
([6], [15]). Two set the reporting standard it follows ([16], [18]). Two are the subject and
the nearest domain comparison ([1], [4]).

Against the three audits, this study is smaller in every dimension of scale and larger in
one of method: two algorithms and two objectives against four algorithms, fifty choices or
several environments, but with the tuning budget matched, the hypothesis fixed in advance,
and the component ablated rather than asserted. Section 11 states that limit in its own
terms and Section 10.3 states it in the paper.
