# A2C's published advantage over REINFORCE does not reproduce in generative molecular design, and matched tuning puts REINFORCE ahead on one of two objectives

<!--
ELEMENT ORDER. The fifteen numbered sections below are the fifteen required elements
in the order the brief sets, which is itself assessed under Criterion 5. Do not reorder
them, and do not merge Results and Discussion even though Dr Janan's own papers do: the
brief requires them separate.

STATUS, 16 December 2026. Sections marked BLOCKED are deliberately empty. Each names
what blocks it and what unblocks it. They are not oversights and must not be filled
from memory, from an unopened citation, or with theory that has not been explained
back. Every number in the filled sections traces to a run_id in results/run_index.csv.

FORMAT. 6 to 12 pages, two columns, single spaced, about 10 point, IEEE template or
equivalent. This Markdown draft is for getting the content and the order right; it is
not the submitted artefact.
-->

## 1. Title

A2C's published advantage over REINFORCE does not reproduce in generative molecular
design, and matched tuning puts REINFORCE ahead on one of two objectives.

<!-- Names the method (matched tuning, A2C, REINFORCE), the application (generative
molecular design) and the contribution. CHANGED 30 December. The earlier title,
"Matched hyperparameter tuning removes the published advantage of A2C over REINFORCE",
named a cause the Results do not support: Section 9.1 gives the difference at the shipped
settings as -0.0039 (95 per cent CI -0.0384 to +0.0354), with A2C at 0.6863 against a
published 0.82, so the advantage was already absent before any tuning, because A2C did not
reproduce. The revisit that this comment asked for once JNK3 existed is also done: the
second clause is now qualified to one of the two objectives, since the tuned JNK3
difference is -0.0546 (95 per cent CI -0.1736 to +0.0692) and establishes nothing. -->

## 2. Author information

Carl Sabbagh. CID: 02396135.
Code repository: https://github.com/CarlSabbagh/bioe70077-coursework

<!-- TWO ACTIONS FOR CS, both hard-fail adjacent. (1) The CID. (2) The repository has
been PUBLIC since 21 December, which satisfies "a working link to the online code
repository" for element 2, but the marking page also says not to publish, post or submit
the paper anywhere before it has been marked, and paper/paper.md is in that public
repository. CS decides: make it private until marking and add the markers as
collaborators, or keep it public. The supplementary zip alone does not satisfy
element 2. -->

## 3. Abstract

<!-- REWRITTEN 30 December, last, as the brief's order requires, once the Discussion and
the Conclusion existed. The brief asks for 150 to 250 words carrying the problem, the task,
the method, the contribution, the setting, the headline quantitative result and the
conclusion, with no citations. Measured at 248 words. Failure mode 7 is a claim the results
do not support: every number below appears in Section 9 with a run_id behind it, and the
closing claim is the one Section 10.2 defends and no stronger. -->

Reinforcement learning steers generative models of molecules towards desirable properties,
and published benchmarks rank the available algorithms at each algorithm's own default
settings, which differ between algorithms, so a reported difference may reflect the settings
rather than the algorithms. We asked whether the advantage that Advantage Actor-Critic (A2C)
holds over REINFORCE in the published ACEGEN benchmark survives an identical tuning budget
over the four hyperparameters their implementations share. Using ACEGEN unchanged except
for two declared reproducibility fixes, we drew eight configurations once under a recorded
sampler seed and applied the same eight to both arms, on two objectives of the MolOpt
benchmark chosen so that one carries the largest published difference between the arms and
the other none: 148 logged runs at a fixed budget of 10,000 scored molecules, five seeds per
condition, with 95 per cent stratified bootstrap intervals. REINFORCE reproduced its published value on both
objectives and A2C reproduced neither, falling short by 0.1337 and 0.0569, so the published
gap of 0.14 was absent at -0.0039 (-0.0384 to 0.0354). Matched tuning did not narrow a gap
but reversed one, leaving REINFORCE ahead by 0.2048 (0.1526 to 0.2548); on the control
objective it moved the arms by 0.0044. An ablation attributes that lead to REINFORCE's
experience replay, worth 0.2698 (0.2177 to 0.3297), not to the algorithm. Within one arm
the tuning span exceeds the published between-arm difference by a factor of 1.8 to 2.9, so
a single-setting ranking on this benchmark is not stable under equal budgets.

## 4. Keywords

Reinforcement learning; de novo molecular design; hyperparameter tuning; REINFORCE;
advantage actor-critic; reproducibility.

<!-- Six terms: the technique, the application domain, the key method, the two algorithms
compared, and the property the study turns on. -->

## 5. Introduction

<!-- STRUCTURE, following the funnel Dr Janan uses in his own papers: broad stake, then
the modality, then the task, then the gap. The two opening citations were retrieved on
19 December and are now in place. The attrition claim is deliberately qualitative: the
source's own success-rate tables were corrected after publication, so no figure from it
is quoted. CS must still open [19], [20], [3] and [6] and confirm each says what the
sentence citing it says. -->

Bringing a new drug to market requires searching a chemical space far larger than can be
enumerated, and most candidates entering clinical development do not reach approval
[19, 20]. Generative models narrow that search by proposing structures directly, and
reinforcement learning over a pretrained generator is an established means of steering it
towards a property of interest [3], and is one of several families of methods benchmarked
for that purpose [6]. The choice of learning algorithm is therefore a practical
decision, and practitioners make it from published benchmark comparisons.

ACEGEN [1, 2] provides those comparisons for a library of algorithms over the 23
objectives of the MolOpt benchmark, reporting a total Top-10 area under the curve of 13.67
for REINFORCE and 14.27 for A2C, each at its own shipped configuration. Those
configurations are not matched: at the commit we build from, REINFORCE collects 128
molecules per batch and A2C 16, Adam's epsilon differs by two orders of magnitude, and
REINFORCE carries an experience replay buffer where A2C has no such component. Of the
four hyperparameters the two configurations share, only the learning rate and the weight
decay are equal at that commit, both at 0.0001 and 0.0 respectively. A difference measured
between two algorithms at two different sets of settings cannot be attributed to the
algorithms alone. That hazard is documented in both literatures this study joins:
benchmarked generative methods reach their best scores at settings other than the defaults
their own papers suggest [6], and reported algorithmic improvements in reinforcement
learning may instead reflect a greater reliance on tuning [15]. Section 6.4 gives both.

The coursework task is therefore the following question. Under an identical tuning
budget over the hyperparameters the two implementations share, does the published
Top-10 AUC advantage of A2C over REINFORCE persist? The hypothesis, stated in full in
Section 8 and fixed before any main run, was that the gap on Albuterol_similarity would
narrow to 0.07 or less while the gap on the JNK3 control task stayed within 0.07 of
zero. That hypothesis is not revised below. Its premise did not survive the reproduction:
A2C fell short of its own published value on both objectives while REINFORCE reproduced on
both, so no published advantage was present at the published settings for matched tuning
to narrow. What follows therefore reports a failed reproduction of that advantage together
with the matched-tuning comparison the hypothesis asked for.

Our contributions are:

1. A reproduction of ACEGEN's published results on two objectives, Albuterol_similarity
   and JNK3, at five seeds each with interval estimates, in which the REINFORCE cell
   reproduces on both and the A2C cell does not, with every difference quantified.
2. A matched tuning protocol for two algorithms whose shipped configurations differ, in
   which the set of tuned hyperparameters is not chosen but forced, because only four
   hyperparameters appear in both implementations, and the same eight configurations,
   drawn once under a recorded sampler seed, are applied to both arms.
3. A measurement of the sensitivity of both algorithms to those four hyperparameters,
   showing that Top-10 AUC varies by 0.4016 across eight configurations for REINFORCE and
   0.2476 for A2C, so the span a single arm covers under tuning exceeds the published
   difference between the arms by a factor of between 1.8 and 2.9.
4. Declared experiments that test, rather than speculate about, the two candidate
   explanations available on our hardware: an ablation removing REINFORCE's experience
   replay, performed at the shipped settings and again in the tuned condition on each
   objective, and a diagnostic restoring the asynchronous batch collection our
   reproducibility fix removed.
5. A pre-registered prediction, committed before any JNK3 run, distinguishing a
   task-specific cause of the A2C shortfall from one that is not specific to the
   objective, and its execution. The control task returned the pattern assigned in advance
   to the objective-independent class, and Section 10.1 records what the reproduction of
   REINFORCE in the same environment rules out.
6. A behavioural comparison showing what the score does not: where the arms are not
   separable by Top-10 AUC their highest-scoring molecules agree with each other less than
   seeds of either arm agree among themselves, and where REINFORCE leads by 0.2048 under
   matched tuning all five of its seeds reach their top 100 on a single scaffold, while on
   JNK3 the same collapse sends each seed to a different chemistry.

In summary, the published advantage of A2C over REINFORCE on Albuterol_similarity was not
present in our runs at the published settings; after matched tuning REINFORCE led by
0.2048 (95 per cent CI 0.1526 to 0.2548) on that objective; and on the JNK3 control
REINFORCE again reproduced its published value while A2C again fell short of its own, by
0.0569.

<!-- FAILURE MODE 10 CHECK, re-run 19 December after the JNK3 default condition landed.
Contributions 1 to 4 and 6 are delivered by the Results below. Contribution 5 is now
delivered too: the prediction was committed in Section 10.4 before any JNK3 run and the
control was executed, so it is no longer worded as a prediction alone. What contribution 5
does NOT claim is that the environmental cause is identified; the pre-registration
distinguishes between two classes of explanation and nothing here names the mechanism
inside the surviving class. Section 11 item 3 keeps that open. The matched-tuning half of
the hypothesis is still tested on Albuterol_similarity alone, which is Section 11
item 10. -->

## 6. Related work

<!-- Organised BY THEME, not by paper, which is what Criterion 2's 70 per cent band asks
for, and closing on the position of this work, which is what failure mode 8 penalises the
absence of. Every reference below was retrieved through the OpenAlex connector on 19
December 2026 and its bibliographic record read. Each sentence cites a source for a claim
taken from that record's title or abstract, except where marked. CS MUST STILL OPEN EACH
ONE and confirm the three things the project rules require: that the paper exists, that
authors, year and venue match, and that it says what the sentence cites it for. Until
that is done this section is drafted, not verified. The audit list is in
docs/citation_audit.md. -->

### 6.1 Reinforcement learning for de novo design, and what the benchmark measures

Generative models of molecules written as simplified molecular-input line-entry system
(SMILES) strings are tuned towards a design objective by reinforcement learning.
Olivecrona et al. introduced the approach this study inherits, tuning a sequence-based
generative model through an augmented episodic likelihood [3]. Thomas et al. benchmarked
REINFORCE, REINVENT versions 1 and 2, hill-climbing and best-agent reminder across six
tasks and proposed Augmented Hill-Climb [4]; that comparison matters here because the
implementation of REINFORCE whose published result we reproduce carries an experience
replay buffer over its highest-scoring molecules, a hill-climbing mechanism rather than a
variance reduction, as Section 7.2 sets out, so the strategies that paper separates are not
separated in the comparison we audit. ACEGEN is the source paper of this study [1], a
toolkit for generative drug design built on TorchRL, validated by benchmarking its
algorithms against other published generative modelling algorithms; the version started
from is recorded by commit hash in [2].

Because the numbers reproduced here come from a benchmark, what the benchmark measures sets
the limits of the claim. Brown et al. proposed GuacaMol to standardise the assessment of
models for de novo design [7]. Gao et al. created the practical molecular optimization
benchmark, which supplies this study's tasks, and reported that most methods described as
state of the art fail to outperform their predecessors under a budget of 10,000 oracle
queries [6]; that is the budget used here, and it is why Section 7.3 states that Top-10 AUC
at a fixed budget measures how fast a high-scoring set is reached rather than converged
performance. Thomas et al. built MolScore, which re-implements GuacaMol, MOSES and MolOpt
within one scoring framework [5] and supplies the oracle for both tasks. Scaffolds are
counted in the sense of Bemis and Murcko [8].

### 6.2 Policy gradients and the two remedies

Williams introduced the class of algorithms from which REINFORCE takes its name and
analysed the effect of subtracting a reinforcement baseline from the return [9]. Mnih et
al. introduced asynchronous variants of four standard algorithms and reported that the
asynchronous advantage actor-critic variant, A3C, surpassed the state of the art on Atari
[10]. A2C, the synchronous variant, is the second arm compared here: its critic supplies the
learned state-dependent baseline b, formulated in Section 7.2, in place of the b = 0 that
ACEGEN's REINFORCE implementation uses. Schulman et al. proposed proximal policy
optimization, which limits the size of a policy update through a surrogate objective [11].
These are the two remedies for REINFORCE that the module teaches and that Table 1 of [1]
ranks above it; the second is excluded here for the two reasons in Section 8.2.

### 6.3 Implementation choices against algorithmic ones, and reporting with few runs

The closest ancestor of this study's question is work asking whether a published
improvement belongs to the algorithm or to its implementation. Engstrom et al. reported
that code-level optimizations, meaning augmentations found only in implementations, are
responsible for most of PPO's gain in cumulative reward over trust region policy
optimization [12]. Andrychowicz et al. implemented more than fifty such choices in one
framework and trained over 250,000 agents across five continuous control environments,
motivated by the discrepancy between published descriptions of algorithms and their
implementations [14]. Henderson et al. reported that non-determinism in benchmark
environments, combined with the variance intrinsic to the methods, makes reported results
difficult to interpret [13]. This study applies that question to generative chemistry rather
than continuous control, with two differences: the implementations compared here were not
written as competing claims but ship inside one toolkit, which is why the difference in
their shipped settings was available to be matched at all, and the discrepancy reported here
is between a published number and a re-run of the code that produced it, which is closer to
Henderson's reproducibility problem than to Engstrom's attribution problem.

Adkins, Bowling and White stated that the performance of modern reinforcement learning
algorithms relies on tuning increasing numbers of hyperparameters and that the field lacks a
widely accepted way of characterising these interactions [15]; Section S26 of `docs/supplementary_tables.md` measures that quantity for the four hyperparameters the two implementations share. Agarwal et al. argued
that point estimates of aggregate performance ignore the uncertainty implied by a finite
number of runs, and advocated interval estimates, performance profiles and more robust
aggregate statistics, releasing the rliable library [16, 17]. Their recommendations are
presented as applicable with three to ten runs per task, and they validate stratified
bootstrap intervals, the percentile form among them, at a varying number of runs, so the
five seeds per condition reported here sit inside the range those tools are offered for.
This study follows them in the form stated in Section 8.4 and departs in one respect that
Section 8.4 justifies: it does not aggregate the two tasks into an interquartile mean, a
statistic proposed for aggregating across a task suite. Patterson et al. set out how to
design reinforcement learning experiments, covering the statistical assumptions behind
common performance measures and how to handle hyperparameters and experimenter bias [18];
the pre-registration in Section 10.4 answers the last of those.

### 6.4 Where this work sits

Prior work has established that implementation details can account for most of a reported
improvement in continuous control [12], that published algorithm descriptions and their
implementations diverge [14], and that some reported algorithmic improvements may instead
reflect an increased reliance on hyperparameter tuning [15]. In generative chemistry, Gao
et al. tuned most of the 25 methods in the benchmark that supplies this study's tasks and
report that the best setting was in every case not the default suggested by a method's
original paper [6]. No such re-tuning has been reported for the reinforcement learning
algorithms ACEGEN compares, where the published comparison that motivates this study ranks
three algorithms whose shipped settings differ in every hyperparameter they share, and whose
REINFORCE and A2C rows differ in two of those four and in whether experience replay is used.
This study asks whether that ranking survives when those settings are matched under an equal
tuning budget, on a pair of objectives chosen so that one carries the largest published
difference and one carries none.

## 7. Methodology

### 7.1 What is inherited and what is ours

We used the ACEGEN implementation of REINFORCE and A2C unchanged, at commit
1d3fb4196252dc3ef9042ee73ac58c7c600a36b5, except for two reproducibility fixes applied
through a wrapper that does not edit any ACEGEN file. Both are described in Section 7.5
and both are declared in the Limitations.

Our own contribution is the experimental apparatus and the protocol: the matched tuning
protocol, the configuration generator that writes one committed configuration file per run,
the run index and lab notebook that record every run executed, the selection script, the
repeatability check, and the analysis that produces the intervals reported here. Our code
is confined to `src/mine/` and `scripts/`, no file under the ACEGEN installation was
modified, and the harness refuses to start a run if `git status` reports that installation
as dirty.

### 7.2 Problem formulation

A molecule is generated one token at a time, so each run is a sequence of decisions. We
write $s_t$ for the state at step $t$, the tokens of the partial SMILES string emitted so
far together with the recurrent state of the network that produced them; $a_t$ for the
action, the next token drawn from the vocabulary; and $r_t$ for the reward. A molecule is
one episode, which ends when the end-of-sequence token is drawn or the maximum length is
reached. The reward is zero at every step but the last, where it is the score Section 7.3
describes. The discount is written $\gamma$ and the return from a step is the discounted sum
of the rewards after it,

$$
G_t = r_{t+1} + \gamma\, r_{t+2} + \gamma^2 r_{t+3} + \cdots
$$

which says that the value of a decision is everything that follows it, with later rewards
counting less as $\gamma$ falls below one. Because the only non-zero reward arrives at the
end of the episode, every step of one molecule shares a single outcome, and the problem is
better described as a bandit over complete sequences than as a control problem with
intermediate credit assignment. The two arms treat that fact differently in their updates
rather than in the environment.

The policy is written $\pi(a_t \mid s_t, \theta)$, the probability of each next token given
the string so far, where $\theta$ collects every weight of the network. Both arms use the
same architecture, a pretrained prior inherited unchanged: a 256-dimensional embedding of
the token, three gated recurrent unit (GRU) layers of 512 hidden units, layer
normalisation, and a linear head producing one logit per vocabulary token, from which a
masked categorical distribution draws the next token. The prior is common to every run
reported here, so no comparison in this paper is between different architectures.

**REINFORCE.** The objective is the expected return, written $J(\theta)$, and the policy
gradient of Lecture 6 is

$$
\nabla_\theta J(\theta) = \mathbb{E}\!\left[\textstyle\sum_t G_t \,
\nabla_\theta \ln \pi(a_t \mid s_t, \theta)\right],
$$

which says that each action taken is made more likely in proportion to the return that
followed it. Subtracting a number $b$ that does not depend on the action leaves this
expectation unchanged, because the probabilities sum to one and so their gradients sum to
zero, giving the update

$$
\theta \leftarrow \theta + \alpha\,(G_t - b)\,
\nabla_\theta \ln \pi(a_t \mid s_t, \theta),
$$

in which $\alpha$ is the step size and $b$ is the baseline. The baseline changes the
variance of the estimate without changing its expected direction, which is why the module
teaches it as a remedy.

**ACEGEN's REINFORCE sets $b = 0$.** Its loss at the commit we build from is the negative
product of the summed log-probability of a sequence and that sequence's summed reward,
which with a terminal-only reward is the update above with $b = 0$ and $\gamma = 1$, applied
to the whole sequence rather than to each step. The score is non-negative, so every sampled
molecule is pushed up and a good molecule only more than a poor one, rather than a poor one
being pushed down. This is the baseline-free case against which A2C's learned baseline is
the comparison.

**A2C.** The critic is a second network, separate from the actor at ACEGEN's shipped
setting, that reads the same state and predicts one number, $V(s)$, the return it expects
from that state. The advantage of a step is its return minus that prediction,

$$
A_t = G_t - V(s_t),
$$

which says that a step is judged against what was normal from where it started rather than
against a fixed number, so the critic supplies a state-dependent baseline in place of
$b = 0$. ACEGEN forms $A_t$ by generalised advantage estimation with $\gamma = 0.999$ and
$\lambda = 0.99$, and normalises it across the batch; at $\lambda = 1$ this reduces to the
expression above. The quantity minimised is the sum of four terms: the policy objective
weighted by $A_t$, the critic's squared error at a coefficient of 0.5, an entropy bonus at
0.05 that rewards a less certain policy, and a Kullback-Leibler (KL) penalty at 0.001
against the pretrained prior. Gradients are clipped to a norm of 0.5.

**Exploration.** Both arms explore by sampling from the policy rather than by any separate
rule. REINFORCE adds its experience replay buffer: it holds 100 molecules ranked by score,
with a writer that keeps the highest-ranked, so it retains the best-scoring molecules found
so far rather than the most recent. Ten are drawn per update with probability proportional
to that score, their loss is concatenated with the batch's and the two are averaged, so a
molecule already known to score well is pushed up again in the same gradient step. As
Section 6.1 notes, that is a hill-climbing mechanism rather than a variance reduction, and
Section 9.4 measures what it is worth. A2C has no such component, and its entropy bonus
works in the opposite direction.

**Assumptions, and limitations known in advance.** Both updates assume the batch they are
computed on was drawn from the current policy. That holds for the sampled batch and not for
the replay batch, to which ACEGEN applies no importance-sampling correction, so REINFORCE as
shipped is not strictly on-policy. The critic assumes the value of a state can be learned
from the same data that trains the actor, which with a terminal-only reward means predicting
a single end-of-sequence score from a partial string. The policy gradient is unbiased only
in expectation, so both arms depend on the batch being large enough for the estimate to be
usable, and the two arms do not agree on that size: 128 molecules per batch against 16 as
shipped. Finally, the theory that motivates a baseline says that a good one reduces
variance, not which one is good, which is why the comparison this paper makes is empirical
rather than analytic.

### 7.3 Reward and the metric

The reward is the score the MolScore implementation [5] of the MolOpt objective [6]
assigns to each completed molecule. On Albuterol_similarity the score is a similarity to albuterol,
and the objective awards the maximum to any molecule at a similarity of 0.75 or above,
so a score of 1.0 indicates a molecule at or above that threshold rather than the
rediscovery of albuterol itself.

The reported metric is the area under the curve of the mean score of the top 10
molecules, abbreviated Top-10 AUC, evaluated over a fixed budget of 10,000 scored
molecules. This is the metric Table 1 of [1] reports, as stated in that table's
caption; the ACEGEN repository README [2] refers to a top-100 variant, and where the two
disagree we follow the paper. Because the budget is fixed and the curve is cumulative,
Top-10 AUC on this objective measures how quickly a high-scoring set is reached rather
than the quality eventually reached.

### 7.4 Hyperparameters

Every hyperparameter of every run is recorded in the configuration file for that run,
under `configs/`, and the harness records in the run index each value that departs from
ACEGEN's shipped configuration. The four hyperparameters tuned, and the reason that set
is forced rather than chosen, are given in Section 8.

### 7.5 Two reproducibility fixes, both declared

First, ACEGEN's `reinforce.py` imports a seeding helper at the commit we build from but
never calls it, so a REINFORCE run could not be repeated from its recorded seed. Our
wrapper applies the seed without editing ACEGEN. The call was present at earlier commits
and removed in a July 2025 change, so it does not affect the 2024 published results and
does not explain the published difference between the two algorithms.

Second, ACEGEN builds A2C's batch buffer with prefetching, which prepares training
batches in background threads. Those threads and the molecule generation draw from the
same pseudorandom stream, so the order of draws depends on timing and same-seed runs
diverged. Our wrapper constructs the buffer without prefetching. This has one
consequence that must be declared: with prefetching, A2C trains twice on the first
batch, and without it every batch is used once.

Both fixes are verified rather than asserted: condition `repeat_check` runs five pairs at
one seed, compared molecule by molecule in generation order, including A2C with ACEGEN's
prefetching restored as a negative control, two of them repeated on the cluster.

### 7.6 Computational requirements, and the one hardware difference

The two tasks were run on two machines, and the difference is declared here rather than
left to be inferred from the run index. Every Albuterol_similarity run was trained on an
Apple M4 CPU with 16 GB of memory under macOS 15.6. Every JNK3 run was trained on Imperial
College London's CX3 cluster, on an x86_64 node under Red Hat Enterprise Linux 8.10, with
four CPU cores and 16 GB of memory per job. The second machine was necessary because JNK3's
scoring model requires package versions with no build for the first processor. No graphics
processing unit was used for either task, which was a decision and not a constraint;
Section S23 of `docs/supplementary_tables.md` gives the pilot evidence behind it. Within
each task both algorithms ran on identical hardware, so no comparison between the arms is
confounded by the machine, and no claim here compares wall clock across the two tasks.
Sections 8.6 and 9.8 report each task's compute with its machine named, and the limitation
that follows is Section 11 item 8.

The software versions recorded for every run are identical on both machines: torch 2.11.0,
torchrl 0.11.1, tensordict 0.11.0, rdkit 2026.9.1 and Python 3.11.15, with ACEGEN 1.1 at
the commit given in Section 7.1. The harness refuses to start a run whose installed
versions differ from those its configuration records.

## 8. Experimental design

### 8.1 The hypothesis

Under matched tuning budgets, the Top-10 AUC gap between A2C and REINFORCE on
Albuterol_similarity narrows by at least half relative to the published 0.14, that is to
0.07 or less, while the gap on JNK3 stays within 0.07 of zero.

This statement was committed before any main or tuning run and is not revised in the light
of the results. Section 10 reports that its premise did not hold.

### 8.2 Reference condition, variables and control

The reference condition is each algorithm at ACEGEN's own shipped configuration, which is
also the reproduction of the published result; the two are not run twice. The independent
variables are the algorithm and the tuning condition, with two levels each. The dependent
variable is Top-10 AUC at a budget of 10,000 scored molecules. The control task is JNK3,
chosen because the published difference between the two algorithms there is -0.01: a
difference opened on the control by matched tuning would indicate that the protocol
manufactures differences rather than revealing them.

A third arm, proximal policy optimization [11], was considered and excluded for two
recorded reasons. The shipped PPO configuration sets `experience_replay: True`, a flag whose
own comment in the source reads "If True, the algorithm is PPO+D", with a replay batch size
of 24 and a buffer of 100, so running it corresponds to the published PPOD row rather than
the published PPO row, and which configuration produced the PPO row is not established from
the repository. A third arm would also add about 20 main runs and 32 matched tuning runs,
whose wall clock on this hardware had not been measured when the decision was taken. The
exclusion is a limit on scope, not a result.

### 8.3 The matched tuning protocol

Exactly four hyperparameters appear in both shipped configurations: the learning rate,
Adam's epsilon, the weight decay, and the number of molecules collected per batch. The set
of tuned hyperparameters is therefore not chosen but forced, because no larger set can be
matched across the two arms. Eight configurations were drawn once by stratified random
search over a Latin hypercube under sampler seed 7, recorded in
`configs/tuning/draw_seed7.yaml`, and applied to both arms. Each was evaluated at two
tuning seeds, 201 and 202, disjoint from the five seeds reported, and the configuration
with the higher mean was selected; selection on the reported seeds would bias that choice
upwards. This is the two-stage procedure Patterson et al. describe, in which the selected
configuration is re-evaluated on a new set of seeds, and which they state gives an unbiased
estimate of performance for the configuration chosen [18]. Table S16 of
`docs/supplementary_tables.md` lists every setting of every reported condition beside the
shipped value it came from.

One derived setting follows from tuning the batch size: ACEGEN ships A2C with its
mini-batch size equal to its batch size, so we let the mini-batch size track it, because
holding it fixed while the batch size rose would have introduced mini-batching as a second
simultaneous change. Parity holds
over the shared hyperparameters only: A2C's entropy coefficient, KL coefficient, discount
factor, advantage-estimation parameter, critic coefficient and gradient-clipping threshold
remained at their shipped values, because REINFORCE's implementation has no counterpart for
any of them.

### 8.4 Conditions, seeds and repeats

Five seeds, 101 to 105, were used for every reported condition. Uncertainty is a 95 per
cent stratified bootstrap percentile confidence interval over seeds, resampling with
replacement 10,000 times, following the rliable library. The interval on a difference is
formed by resampling each condition's seeds independently rather than as matched pairs.
Patterson et al. recommend paired comparisons where they apply, because pairing removes a
nuisance source of variation shared by the two arms at a given seed [18]. No such source
exists here: the scoring function is deterministic and identical for both arms, and the two
implementations draw different numbers of random values at the same seed, REINFORCE
collecting 128 molecules per batch as shipped and A2C 16, so a seed does not index a common
condition across the arms. The unpaired interval is the one this design admits and the
wider of the two. Every score is computed from the molecules a run generates while it is
training; no held-out evaluation set exists, because the scoring oracle is the design
objective itself, and the budget, the oracle and this arrangement are identical for both
arms. The bootstrap generator is seeded at 20261216, recorded in
`scripts/make_figures.py`, so every interval here reproduces to the digit. The two tasks
are reported separately and not aggregated into an interquartile mean, which over two tasks
and five seeds would discard four of ten runs. Figures S4 and S5 of
`docs/supplementary_tables.md` plot every reported run as a point beside its condition's
mean and interval.

Six conditions sit outside the headline comparison and are declared as such: an ablation
that removes REINFORCE's experience replay at otherwise default settings on each of the two
objectives, the same ablation in the tuned condition on each, a diagnostic that restores
ACEGEN's prefetching for A2C at otherwise default settings, and the repeatability check of
Section 7.5. None appears in any score table. The two tuned ablations and the JNK3
shipped-settings ablation were declared, with the reading of every outcome fixed, in
sections 12.6, 12.7 and 12.8 of `docs/experimental_design.md`, and committed before their
runs existed.

### 8.5 Logging

Every run is defined by a committed configuration file, carries a unique run identifier,
records its seed, and writes raw outputs and full logs. One row per run is appended to
`results/run_index.csv`, with software versions, hardware and wall-clock time, and a dated
entry keyed by the same identifier is appended to the lab notebook in the same operation.
Every run executed is reported, including any that failed. No number in this paper appears
unless it traces to a row in that index.

### 8.6 Compute

All 76 logged Albuterol_similarity runs took 24.66 hours of processor time in total on one
Apple M4 CPU, of which 75 completed and one failed; the failed run is counted in the total.
Median per-run times ranged from 125.6 s for the REINFORCE ablation block to 5740.8 s for
the REINFORCE tuned block. A2C is slower than REINFORCE at the same molecule budget,
because ACEGEN ships A2C at 16 molecules per batch against REINFORCE's 128, so an equal
molecule budget is not an equal wall clock. The tuned block is excluded from per-run timing
claims: the same configuration took 290.2 s per run in the REINFORCE tuning sweep and a
median of 5740.8 s in the tuned block at identical settings, and within that block single
runs of each arm differ from their neighbours by factors of about five and twenty. One run
of the tuning sweep is excluded on the same grounds, at 1083.0 s and 158.9 s on identical
settings. Scores in the tuned block agree with the same configurations at the tuning seeds.
The per-block and per-run values are Table S7 of `docs/supplementary_tables.md`.

### 8.7 JNK3

The JNK3 half was executed after the Albuterol_similarity half, on the cluster described in
Section 7.6, because its scoring model requires package versions with no build for the
processor used locally. Seventy-two JNK3 runs have been executed: two pilot runs at a seed
outside every reported set, the five-seed default and tuned conditions for both algorithms,
the tuning sweep, the two replay ablations of Section 9.4 and a repeatability pair. The
default condition is reported in Section 9.8, the tuned condition and the equivalence test
in Section 9.9, and the sweep in Section S26 and Figures S1 and S2 there. Four tuning runs failed for the reason given in Section S24 and were resubmitted under new run_ids, so every one of the eight sampled
configurations has both of its tuning seeds and the selection rule of Section 8.3 admits a
winner, and the ten runs of the tuned condition were chained one at a time on the scheduler.
The JNK3 predictions committed in advance are reported in Section 10.4.

## 9. Results

All values below are Top-10 AUC at a budget of 10,000 scored molecules, reported as the
mean over five seeds plus or minus one standard deviation, with a 95 per cent stratified
bootstrap confidence interval over seeds in brackets. Differences are reported with the
bootstrap interval on the difference, and Table S17 of `docs/supplementary_tables.md` adds
the median and the worst and best run of every cell. Seventy-six runs
were executed on Albuterol_similarity and all are logged in `results/run_index.csv`;
seventy-five completed. Every run of every reported condition completed, the five failures
in the index belonging to the tuning and repeatability conditions, which supply no reported
value; each is retained with status `failed`, its cause is in the laboratory notebook, and
its retry carries a separate run_id.

Six further analyses are in `docs/supplementary_tables.md` rather than here, for the page
limit, each cited below where its claim is used: repeatability (S18), the
behavioural comparison at matched score on each objective (S19, S20), the recomputation of
every comparison under the repository's top-100 convention, which changed no conclusion
(S21), probability of improvement, which is 0.000 for exactly the two conditions whose Top-10 AUC
difference excludes zero, so a statistic using no means agrees with the headline (S22), and
the hyperparameter sensitivity sweep (S26).

### 9.1 Reproduction of the published results

Table 1 compares our default condition with the published values on both objectives and
gives the tuned condition beside them; Figure 1 shows both conditions against those values
on Albuterol_similarity. The Albuterol_similarity rows are discussed here and in Section
9.2, and the JNK3 rows in Sections 9.8 and 9.9.

![](figures/fig1_headline.pdf)

**Figure 1. A2C's published result does not reproduce on Albuterol_similarity, and
matched tuning puts REINFORCE ahead.** Top-10 AUC
(dimensionless) for both algorithms at ACEGEN's shipped settings and after the matched
tuning protocol of Section 8.3. Filled markers are our five-seed means with 95 per cent
stratified bootstrap intervals over seeds; open markers at the shipped settings are the
published means with their standard deviations, from Table 1 of [1]. Circles are
REINFORCE, squares are A2C. Higher is better. Generated by `scripts/make_figures.py`
from `results/run_index.csv`.

**Table 1. Reproduction of ACEGEN's published results, and both tuning conditions, on
both objectives.** Top-10 AUC, reported as stated at the head of Section 9; published
values are the mean and standard deviation over five seeds as reported in Table 1 of [1].
A cell counts as reproduced when the published mean falls inside our default interval, a
rule fixed before the runs in `docs/reproduction_target.md`; by that rule the two REINFORCE
cells reproduce and the two A2C cells do not. The default condition is
ACEGEN's shipped configuration and is the reproduction; the tuned condition uses the
configuration selected for each arm by the protocol of Section 8.3, at tuning seeds
disjoint from those reported here, which gives each arm the same number of trials, the same
tuned hyperparameters, the same per-trial budget and the same sampler seed.

| Objective | Algorithm | Published | Ours, default | Difference | Ours, tuned |
|---|---|---|---|---|---|
| Albuterol_similarity | REINFORCE | 0.68 plus or minus 0.03 | 0.6903 plus or minus 0.0318 [0.6629, 0.7133] | +0.0103 | 0.9187 plus or minus 0.0173 [0.9057, 0.9330] |
| Albuterol_similarity | A2C | 0.82 plus or minus 0.04 | 0.6863 plus or minus 0.0352 [0.6616, 0.7162] | -0.1337 | 0.7139 plus or minus 0.0633 [0.6645, 0.7634] |
| JNK3 | REINFORCE | 0.75 plus or minus 0.03 | 0.7616 plus or minus 0.0286 [0.7434, 0.7873] | +0.0116 | 0.7660 plus or minus 0.1539 [0.6468, 0.8852] |
| JNK3 | A2C | 0.74 plus or minus 0.06 | 0.6831 plus or minus 0.0115 [0.6735, 0.6906] | -0.0569 | 0.7114 plus or minus 0.0282 [0.6878, 0.7320] |

The published difference between the two algorithms on this objective is +0.14 in A2C's
favour; in our default condition it is -0.0039 (95 per cent CI -0.0384 to +0.0354).

### 9.2 The effect of matched tuning

Matched tuning raised REINFORCE by 0.2285 (95 per cent CI +0.2015 to +0.2584) and A2C by
0.0276 (-0.0291 to +0.0844). The difference between the arms is -0.0039 (-0.0384 to
+0.0354) at the shipped settings and -0.2048 (-0.2548 to -0.1526) after matched tuning.
Figures S27 and S11 of `docs/supplementary_tables.md` give the same measurement against
molecule budget for the four cells of each objective, Figures S6 and S7 the probability of
improvement and Figures S8 and S9 the performance profiles.

### 9.4 Ablation: experience replay

Table S28 of `docs/supplementary_tables.md` gives the four ablations and the diagnostic
with their intervals, drawn as Figures S10 and S3 there; every value is stated below. Each
condition differs from its reference in exactly one respect, and none enters Table 1.

With ACEGEN's prefetching restored for A2C, which raised its mean to 0.7155 plus or minus
0.0578, and REINFORCE at its default settings, the difference between the arms is +0.0252
(95 per cent CI -0.0258 to +0.0770).

Removing experience replay from the tuned REINFORCE configuration lowered the mean from
0.9187 to 0.6490 plus or minus 0.0703 [0.5940, 0.6997], a difference of 0.2698 (95 per cent
CI 0.2177 to 0.3297), larger than the 0.2048 (0.1526 to 0.2548) difference between the arms
it would have to carry. With replay removed the arms
differ by -0.0650 (-0.1426 to +0.0066), which does not exclude zero, so they are not
separable in the tuned condition once replay is removed, as they are not separable in the
default condition, where the difference is -0.0039 (-0.0384 to +0.0354). The same component
contributed 0.0752 (0.0427 to 0.1058) at the shipped settings, where it lowered the mean to
0.6151 plus or minus 0.0236, against 0.2698 at the tuned settings, a factor of 3.6 between two conditions whose only relevant change is the selected
learning rate, 7.53e-4 against a shipped 1e-4.

Section 12.6 of the experimental design fixed the reading of this condition before the runs
were executed, and the outcome falls between the first two readings it states: the interval
on the contribution of replay excludes zero, while the mean with replay removed falls
0.0155 below 0.6645, the lower bound of the tuned A2C interval, rather than inside it. The claim
supported is therefore that the REINFORCE lead under matched tuning does not survive the
removal of experience replay, and not that A2C leads once it is removed.

### 9.8 JNK3: reproduction at the shipped settings

<!-- The Results are currently ordered by finding, with Albuterol first, because the
JNK3 half arrived later. Once the JNK3 tuned condition has been run, Section 9 is to be
reorganised by task in one pass, so that each task's reproduction, tuning and behavioural
results sit together. Deferring that avoids renumbering every table twice. -->

Seventy-two runs were executed on JNK3 and all are logged in `results/run_index.csv`;
sixty-eight completed. The four that failed are all in the tuning sweep, named in the run
index, each having lost the MolScore scoring server it was querying part way through its
budget by the mechanism in Section S24 of `docs/supplementary_tables.md`. They are retained
with status `failed` and no value reported here depends on them.

The lower half of Table 1 gives the default condition on JNK3 against the published values,
and Figure S12 of `docs/supplementary_tables.md` draws it. The published difference between
the two algorithms on this objective is -0.01; in our default condition it is -0.0785 (95
per cent CI -0.1045 to -0.0580). Section 2 states the JNK3 equivalence claim under matched
tuning, so the test of it is Section 9.9.

The 72 logged JNK3 runs took 68.05 hours in total on CX3, with four cores and 16 GB per
job, the four failures counted in the total, with median per-run times from 1552.0 s to
7780.9 s broken down per block in Table S8 of `docs/supplementary_tables.md`. It is not
compared with the Albuterol_similarity compute, because the two tasks ran on different
machines, and no ratio of A2C to REINFORCE wall clock is computed from it, because two of
the five A2C default runs shared one scoring server and the first of them is the median A2C
default run.

### 9.9 JNK3 under matched tuning, and the equivalence test

The selection rule of Section 8.3 chose configuration t07 for REINFORCE and t04 for A2C,
the same two it chose on Albuterol_similarity. The JNK3 rows of Table 1 give the tuned condition beside the default. Matched tuning moved neither arm far on this objective:
REINFORCE by +0.0044 (95 per cent CI -0.1178 to +0.1251) and A2C by +0.0283 (+0.0036 to
+0.0509).

Section 2 states the JNK3 claim as an equivalence claim at a margin of 0.07, fixed before
any JNK3 run from the published standard deviations, and such a claim is supported only
when the whole confidence interval on the difference lies inside plus or minus 0.07. Under
matched tuning the difference is -0.0546 (95 per cent CI -0.1736 to +0.0692). The point
estimate lies inside the declared margin and the interval does not, so the claim is not
supported. The failure is a failure to demonstrate equivalence at 0.07 and not a
demonstration of a difference: the interval also contains zero, and it contains the
published difference of -0.01. Neither equivalence at 0.07 nor a difference is established
by the data as it stands, and no stronger statement is made here.

The width of that interval is attributable to one cell. The five tuned REINFORCE runs have
a standard deviation of 0.1539 and span 0.5918 to 0.9167, the largest spread of any cell
reported here: five times the A2C cell beside it and thirteen times the tightest cell, the
A2C default condition at 0.0115. The configuration selected for REINFORCE on two tuning
seeds is therefore not stable across the five reported seeds on this objective, where the
same configuration on Albuterol_similarity gave a tuned REINFORCE standard deviation of
0.0173.

The replay ablation was repeated on JNK3 at both step sizes, each declared in advance in
sections 12.7 and 12.8 of `docs/experimental_design.md`, and they are rows four and five of
Table S28 of the supplement. Removing experience replay from the tuned REINFORCE configuration lowered the mean
from 0.7660 to 0.5283, a difference of -0.2377 (95 per cent CI -0.3821 to -0.0836), against
-0.2698 (-0.3297 to -0.2177) for the same single change on Albuterol_similarity; the two
intervals overlap and neither contains zero. With replay removed, tuned REINFORCE on JNK3
lies below tuned A2C by -0.1830 (-0.2750 to -0.0896), where the same comparison on
Albuterol_similarity in Section 9.4 did not exclude zero. Removing replay at the shipped
settings lowered the JNK3 mean from 0.7616 to 0.7068, a difference of -0.0548 (-0.0911 to
-0.0198), which excludes zero and is smaller in magnitude than the -0.2377 at the tuned
settings; the ratio of the two JNK3 values is 4.3 against the 3.6 of Section 9.4, with the
same change of learning rate in both cases, from 1e-4 to 7.53e-4. This completes the two-by-two of objective against step size,
and is outcome 1 of the three fixed in advance in section 12.8. As stated
there before these runs, no interval is placed on either ratio and no test of the
difference between them is performed; the five ablated runs of each block have standard
deviations of 0.1159 and 0.0359 and no inference is drawn from those. None of these runs
enters the equivalence test, which is computed from the tuned cells of Table 1 alone.

## 10. Discussion

<!-- PARTLY BLOCKED. Under the project rules the judgements and the observations in the
Discussion must be CS's own; my role is to supply the candidate shapes and write the
prose once he has supplied the substance. Subsections 10.1 to 10.3 below are therefore
stated as the questions the Discussion must answer, with the evidence already available
for each. Subsection 10.4 contains no judgement and is written, because it is a record of
a prediction rather than an interpretation.

UNBLOCKED BY: a working session with CS on what he concludes, plus the retrieved
literature needed for the comparison Criterion 4 requires. -->

### 10.1 Why the published A2C result did not reproduce

A2C fell short of its published value on both objectives, by 0.1337 on
Albuterol_similarity and by 0.0569 on JNK3, while REINFORCE contained its published value
on both. The shortfall is systematic rather than incidental: the single pilot run at a seed
outside the reported set scored 0.6814, inside the five-seed interval, and all five seeds
of each A2C cell lie below the published mean.

The pattern identifies a class of explanation and not a mechanism. Section 10.4 records
that it was assigned in advance to the class that is not specific to the objective, and
that is what the two tasks returned. The class must then be narrowed, because an
explanation resting on the environment as a whole is excluded by our own results: REINFORCE
reproduced on the same processor, in the same software environment, under the same scoring
code, on both objectives, so whatever differs from the runs behind Table 1 of [1] acts on
the A2C path and not on the shared one.

Three candidates survive that constraint and none can be tested here: the commit behind
the published numbers, which the source paper does not identify, so the A2C implementation
we ran may not be the one that produced 0.82; the version of the reinforcement learning
library beneath it, since A2C depends on that library's advantage estimator and loss while
REINFORCE uses neither; and the interaction between the processor and A2C's much smaller
batch, 16 molecules against REINFORCE's 128, the one shipped difference that changes how
often the two arms update. The candidate we could test, the batch prefetching our
reproducibility fix removed, was tested: restoring it moved the A2C mean by +0.0291 (95 per
cent confidence interval -0.0245 to +0.0829), which does not exclude zero and does not
account for a shortfall of 0.1337.

We therefore do not identify the cause. Naming it would require the commit behind the
published table, and that is the one piece of information neither the paper nor its
repository supplies.

### 10.2 What matched tuning shows

Equal tuning effort did not restore the published ranking. The same eight configurations,
drawn once and applied to both arms, raised REINFORCE by 0.2285 (0.2015 to 0.2584) and A2C
by 0.0276 (-0.0291 to 0.0844), the second of which does not exclude zero. On
Albuterol_similarity the result is a reversal rather than a narrowing: REINFORCE leads by
0.2048 (0.1526 to 0.2548) where the published table puts A2C ahead by 0.14. On JNK3 tuning
moved the arms by 0.0044 and separated nothing.

Two readings are available and only one survives our own ablation. That matched tuning
favours REINFORCE as an algorithm is not supported, because removing its experience replay
removes the lead and more: replay is worth 0.2698 (0.2177 to 0.3297) in the tuned
condition, larger than the 0.2048 lead it would have to explain, and with it disabled the
arms are not separable. The lead belongs to REINFORCE as ACEGEN ships it, including a
hill-climbing buffer A2C has no counterpart to, rather than to the policy-gradient update
the module contrasts with a learned baseline.

The reading the evidence does support is weaker and more general. Within a single arm the
eight shared configurations span 0.4016 for REINFORCE and 0.2476 for A2C, which is between
1.8 and 2.9 times the 0.14 the published table reports between the arms. A comparison made
at one setting of each is therefore sampling a space whose internal variation exceeds the
difference it reports, and the ordering it produces is not stable under an equal budget.
That is a statement about the comparison, not about either algorithm.

Our own parity is bounded in the same way, as Section 11 item 1 states: a protocol that
tuned each arm over its own full space might order them differently, and nothing here
excludes that.

### 10.3 Comparison with the literature

<!-- Criterion 4's top band requires comparison with the literature. The citations used
here were retrieved on 19 December and are listed in Section 15; each is still subject to
CS's own check. What this subsection does NOT do is draw the overall judgement. The
sentence marked CS JUDGEMENT below is a placeholder for CS's own reading and must be
replaced by him, not by an assistant, because the project rules reserve Discussion
judgements to the author. -->

Three findings in this study have direct counterparts in the literature, and one does
not.

The first is the size of the hyperparameter effect. Adkins, Bowling and White state that
small changes in a hyperparameter can produce large changes in performance and that
different environments require very different settings to reach the performance reported
in the literature [15]. Section S26 measures that effect for the four hyperparameters
shared by the two implementations: Top-10 AUC ranges by 0.4016 across eight
configurations for REINFORCE and by 0.2476 for A2C, against a published difference
between the algorithms of 0.14. The direction of that result agrees with [15]; the
magnitude relative to the quantity under study is what this study adds for this
benchmark.

The second is the status of a difference that is not reproduced. Henderson et al. report
that non-determinism in benchmark environments, combined with the variance intrinsic to
the methods, makes published results difficult to interpret, and recommend tighter
standardisation of experimental reporting [13]. Patterson et al. extend that to the
design of the experiment itself, covering the statistical assumptions behind common
performance measures and the handling of hyperparameters and experimenter bias [18]. This
study's A2C cell does not reproduce on either objective, by 0.1337 on Albuterol_similarity
and 0.0569 on JNK3, while the REINFORCE cell reproduces on both, by +0.0103 and +0.0116.
The A2C standard deviation on JNK3 is 0.0115, the smallest of any cell reported here, so
within-condition variance of the kind [13] describes does not account for the shortfall.
What remains is a difference between our environment and the one that produced the
published numbers, and Section 10.1 lists the candidates that remain untested.

The third is the attribution question itself. Engstrom et al. report that code-level
optimizations, meaning augmentations present only in implementations, are responsible for
most of PPO's gain in cumulative reward over TRPO [12], and Andrychowicz et al. give as
their motivation that such choices are usually not discussed, producing a discrepancy
between published descriptions of algorithms and their implementations [14]. Section 11
item 2 records that at least six differences separate the two implementations compared
here, of which the experience replay buffer is the one this study measures, and
Section 9.4 puts its contribution at 0.0752 (95 per cent confidence interval 0.0427 to
0.1058) on Albuterol_similarity and Section 9.9 at 0.0548 (0.0198 to 0.0911) on JNK3,
both at shipped settings. Table 4 of [1] ablates the same component over all 23
objectives, reporting a total Top-10 AUC of 13.21 plus or minus 0.07 without experience
replay against 13.67 plus or minus 0.07 with it and with no reward shaping or sequence
likelihood penalty in either case, which is the configuration behind the REINFORCE row of
Table 1 of [1]. That is an increment of 0.46 over 23 objectives, or 0.020 per objective
averaged, so the two objectives measured here sit above the published average by factors
of 3.8 and 2.7. The direction agrees with the source paper and the size is larger on this
pair, which is consistent with the published advantage concentrating in some objectives
and not others. The measured contribution is nonetheless smaller than the published
difference of 0.14 it would have to carry. The mechanism those papers identify
is therefore present in this benchmark and is quantified here rather than assumed, but it
is not large enough on its own to be the explanation.

<!-- CS: this paragraph refers to the six shipped differences between the two
implementations. They are recorded in Section 11 item 2 as a count, and the enumeration
belongs in Section 7.2, which is still blocked on the explain-back. Once 7.2 is written,
change this cross-reference to point at it. -->

The one finding with a partial counterpart is behavioural. Table 2 of [1] reports
the proportion of unique molecules summed over 23 objectives as 22.28 plus or minus 0.10
for REINFORCE and 18.38 plus or minus 0.50 for A2C [1], so the published results already
show REINFORCE generating more distinct molecules than A2C while trailing it by 0.60 in
total Top-10 AUC. Section S19 of `docs/supplementary_tables.md` reports the opposite ordering on the quantity it measures:
in the tuned condition on Albuterol_similarity, REINFORCE produced 3,001 plus or minus 289
valid unique molecules of a 10,000 budget against 9,402 to 9,522 for the same algorithm at
its shipped settings, its unique-generation rate fell to 0.095 plus or minus 0.029 in the
final quarter against A2C's 0.929 plus or minus 0.090, and every REINFORCE seed reached
its top 100 on the same single Bemis-Murcko framework [8]. These two statements are
not in contradiction, because they are different quantities measured in different
conditions: the published figure is the unique proportion summed across all 23 objectives
at shipped settings, and ours is the unique count on one objective after matched tuning.
Thomas et al. provide the mechanism that connects them, reporting that Augmented
Hill-Climb optimises a docking score more efficiently than REINVENT at every value of the
regularisation weight tested but undergoes increased mode collapse through a drop in
uniqueness, which applying a diversity filter rescues [4]. REINFORCE as shipped in this toolkit
carries a hill-climbing replay over its hundred best molecules, so the collapse in
Section S19 is the behaviour that family is known to produce, surfacing here only once the
learning rate is raised by tuning.

<!-- CS JUDGEMENT REQUIRED. One paragraph belongs here and only CS can write it: what the
pattern across these four comparisons means for a practitioner choosing between the two
algorithms from the published table. The evidence is assembled above; the reading is
not. -->

### 10.4 A prediction for the control task, committed before it was run

The two surviving explanations of the A2C shortfall make opposite predictions on JNK3,
and the following was committed before any JNK3 run existed. If the shortfall is specific
to Albuterol_similarity or to its scoring function, our JNK3 A2C mean at default settings
should contain the published 0.74 under the same match rule, and the equivalence test on
the JNK3 gap at the declared margin of 0.07 should pass. If the shortfall is
environmental, it should appear on JNK3 as well, and our JNK3 A2C mean should fall short
of 0.74 by a comparable amount while our JNK3 REINFORCE mean contains the published 0.75.
A result in which both A2C cells fall short while both REINFORCE cells reproduce is
evidence for the environmental explanation; the reverse pattern is evidence for the
task-specific one.

Both limbs are now measured. The pattern across the two tasks is in Section 9.8: both A2C
cells fall short of their published values, by -0.1337 on Albuterol_similarity and -0.0569
on JNK3, and both REINFORCE cells contain theirs, by +0.0103 and +0.0116. The second limb,
the equivalence test at 0.07, is in Section 9.9 and is not decisive in either direction,
because the interval on the tuned difference contains the margin, zero and the published
value alike.

The first limb therefore resolved toward the explanation that is not specific to the
objective, and did so on both halves of the pair. The second did not resolve at all: an
equivalence test is only as informative as the width of the interval it is applied to, and
the tuned JNK3 interval is the widest in this study, so that limb distinguishes nothing and
no weight is placed on it. The prediction settles the class and not the cause, which is the
limit Section 10.1 also reaches from the other direction. We record it this way rather than
as a confirmation because only one of the two declared limbs returned a usable answer, and
a prediction half of which could not be evaluated is weaker evidence than one that resolved
whole. Naming the mechanism inside the surviving class is future work, and Section 11
states what it would require.

## 11. Limitations

Each item states what the study does not establish. Section S25 of
`docs/supplementary_tables.md` gives the supporting argument for each, in the same
numbering, and no claim here depends on reading it.

1. Parity holds over the four hyperparameters the two implementations share, not over the
   full space each exposes: six of A2C's hyperparameters have no counterpart in REINFORCE's
   implementation and remained at their shipped values.
2. The two algorithms differ as shipped by more than a learned baseline. At least six
   differences separate them, including REINFORCE's experience replay, for which A2C has no
   branch at all, so no tuning-parity experiment can attribute the published difference to
   the baseline alone. Section 9.4 measures that confound rather than leaving it
   unquantified, and the value there is smaller than the published 0.14. One further
   difference, forced and not chosen, is recorded in `docs/experimental_design.md` sections
   12.10 and 12.11.
3. One of the two published cells did not reproduce and the reason is not established.
   Section 10.1 bounds the candidates, eliminates one of the four, and states why the
   remaining three were not tested.
4. Eight configurations over four dimensions is a thin search, and it is not an ablation,
   because every configuration varies all four hyperparameters at once, so no statement that
   any single one caused the measured variation follows from this design.
5. Top-10 AUC at a fixed budget measures how quickly a high-scoring set is reached and the
   pilot run was still improving at the cutoff, so this study compares speed under a budget
   rather than converged performance; Section S21 measures what that contributes.
6. The behavioural comparison is an observation, not a test: no significance test is
   applied, several standard deviations are of the same order as their means, and the
   measures are not independent. They also disagree across the two objectives, so the claim
   rests on the two that agree on both, and the scaffold count is reported as a
   task-dependent observation rather than a property of either algorithm.
7. The two tasks belong to different families, one similarity-based and one target-based, so
   the size of any difference is confounded with the type of task. This was a deliberate
   choice of a contrasting pair and is not corrected by the design.
8. Each task ran on one machine and the two tasks on different machines, for the reason in
   Section 7.6. Within a task both arms ran on identical hardware, so no comparison between
   them is confounded by the machine, but a difference between the two tasks cannot be
   separated from the difference in machine.
9. Wall clock for ten of the 76 Albuterol_similarity runs is anomalous by a factor of about
   20 relative to the same configurations elsewhere and the cause is not established. Those
   runs are excluded from timing claims; their scores are retained, because they agree with
   the same configurations at other seeds.
10. The equivalence claim of Section 2 is not supported on JNK3, and Section 9.9 shows why:
   the tuned half-width is 1.7 times the declared margin, so no position of the difference,
   zero included, could have satisfied the test. The configuration was selected on two
   tuning seeds, as the protocol fixes, so the instability is a property of the selection
   under this protocol. This is the second drawback Patterson et al. identify in two-stage
   tuning, that the procedure carries no account of the uncertainty in the selection itself
   [18], and Henderson et al. report the corresponding effect at this sample size directly
   [13].
11. The intervals are approximate at this sample size. A percentile bootstrap over five
   values can place its endpoints only at the observed values, and Patterson et al. show that
   common interval methods under-cover on skewed run performance [18], so every interval here
   summarises the spread of five runs rather than being a calibrated 95 per cent statement,
   and the equivalence verdict inherits that.
12. No calibration baseline is reported: no run establishes what Top-10 AUC an untrained
   generator reaches, so a reader cannot place the absolute values on a scale of their own,
   and Patterson et al. argue for such baselines for that reason [18]. The comparisons are
   unaffected, because all are between conditions sharing one prior.
13. Four of the 72 JNK3 runs failed when a scoring server they did not own was closed under
   them, and two that completed had shared a server. No score is affected, but the wall clock
   of a run that shared a server is excluded from timing claims.

## 12. Conclusion

<!-- WRITTEN 30 December, after the Discussion. Nothing here is new: every number appears
earlier with a run_id, and every claim is one Sections 9 and 10 already make. Shape follows
the brief and Janan's own: the design, the headline number, its attribution, then future
work. -->

We audited the comparison between REINFORCE and A2C that ACEGEN reports on the MolOpt
benchmark, running both arms at their shipped settings and again under a tuning budget
matched over the four hyperparameters the two implementations share, on two objectives
chosen so that one carries the largest published difference between them and the other none.
Every condition used five seeds, every comparison carries a stratified bootstrap interval,
and all 148 runs are logged.

The published advantage did not reproduce. A2C fell short of its published value on both
objectives, by 0.1337 on Albuterol_similarity and 0.0569 on JNK3, while REINFORCE contained
its published value on both, so at the shipped settings the Albuterol_similarity difference
was -0.0039 (-0.0384 to +0.0354) rather than the published 0.14. Matched tuning did not
narrow a gap but reversed one: REINFORCE led by 0.2048 (0.1526 to 0.2548). On the JNK3
control, tuning moved the arms by 0.0044 and the equivalence test at the pre-declared margin
of 0.07 was not satisfied, because the interval widened rather than because the difference
moved.

We attribute the reversal to a component and not to the algorithm: removing REINFORCE's
experience replay is worth 0.2698 (0.2177 to 0.3297) in the tuned condition, more than the
lead it would have to explain, and without it the arms are not separable. The more general
finding is that within one arm the eight shared configurations span 0.4016 and 0.2476,
between 1.8 and 2.9 times the difference the published table reports between the arms, so a
single-setting comparison on this benchmark is not stable under an equal budget.

What we do not establish is why A2C fell short, and the pre-registered control narrowed that
to a class rather than a cause; identifying it would need the commit behind the published
table, which the source paper does not give. Tuning each arm over its own full space, and
widening the pair of objectives beyond two, are the natural next steps.

## 13. Code and data availability

The code, configuration files, raw results and logs for every run reported here are at
https://github.com/CarlSabbagh/bioe70077-coursework, at tag TO BE FILLED AT SUBMISSION.

The supplementary folder `Carl_Sabbagh_supplementary.zip` contains `README.md`, `src/`,
`configs/` with one configuration file for every experiment reported, `scripts/`,
`results/raw/` with the raw results and full logs of every run, `figures/`,
`requirements.txt` with exact package versions, a note of licence and attribution for reused
material, and `docs/run_completeness_audit.md`, which gives for every empty cell of the full
objective-by-algorithm-by-condition cross product the reason it is empty.

ACEGEN is not redistributed in the supplementary folder. It is obtained from
https://github.com/Acellera/acegen-open at the commit given in Section 7.1 and is used
under the MIT licence.

## 14. Acknowledgements

<!-- The full AI disclosure the brief requires is maintained in AI_USE.md in the
repository as the work proceeds, with tool name and version, publisher, URL and purpose
for every tool, agent, plugin, connector and server used. The paragraph below is the
paper's summary of it and must be reconciled with that file before submission. -->

Generative artificial intelligence was used throughout this work and is disclosed in full
in `AI_USE.md` in the accompanying repository, which records for each tool its name and
version, its publisher, its URL, and the part of the work it contributed to. In summary,
Claude (Anthropic) was used to draft and revise the text of this paper, to write the
experimental harness, the configuration generator and the analysis scripts under my
direction, and to compute the summary statistics and confidence intervals reported here
from my own logged runs.

Every experimental result reported in this paper comes from a run I performed myself and
is traceable to a raw result and a run identifier in `results/run_index.csv`.

## 15. References

<!-- Retrieved through the OpenAlex connector on 19 December 2026; every field below is
copied from the record returned, not from memory. CS MUST OPEN EACH ONE and confirm the
three checks the project rules require before submission: the paper exists, the authors,
year and venue match, and it says what the sentence citing it says it does. Entries 11,
12, 14 and 18 were retrieved as arXiv records; for three of them a later peer-reviewed
version is likely to exist and the venue must be confirmed before the entry is final.
Reference 2 is the mandatory source-repository citation and carries the commit the work
started from. -->

[1] A. Bou, M. Thomas, S. Dittert, C. Navarro, M. Majewski, Y. Wang, S. Patel,
G. Tresadern, M. Ahmad, V. Moens, W. Sherman, S. Sciabola and G. De Fabritiis, "ACEGEN:
Reinforcement Learning of Generative Chemical Agents for Drug Discovery," *Journal of
Chemical Information and Modeling*, vol. 64, no. 15, pp. 5900-5911, 2024.
doi:10.1021/acs.jcim.4c00895.

[2] Acellera, "acegen-open," GitHub repository, MIT licence.
https://github.com/Acellera/acegen-open, commit
`1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`, the version every run reported here was built
from.

[3] M. Olivecrona, T. Blaschke, O. Engkvist and H. Chen, "Molecular de-novo design
through deep reinforcement learning," *Journal of Cheminformatics*, vol. 9, no. 1,
art. 48, 2017. doi:10.1186/s13321-017-0235-x.

[4] M. Thomas, N. M. O'Boyle, A. Bender and C. de Graaf, "Augmented Hill-Climb
increases reinforcement learning efficiency for language-based de novo molecule
generation," *Journal of Cheminformatics*, vol. 14, no. 1, art. 68, 2022.
doi:10.1186/s13321-022-00646-z.

[5] M. Thomas, N. M. O'Boyle, A. Bender and C. de Graaf, "MolScore: a scoring,
evaluation and benchmarking framework for generative models in de novo drug design,"
*Journal of Cheminformatics*, vol. 16, no. 1, art. 64, 2024.
doi:10.1186/s13321-024-00861-w.

[6] W. Gao, T. Fu, J. Sun and C. W. Coley, "Sample Efficiency Matters: A Benchmark for
Practical Molecular Optimization," in *Advances in Neural Information Processing
Systems*, vol. 35, 2022, pp. 21342-21357. doi: 10.52202/068431-1551.

[7] N. Brown, M. Fiscato, M. H. S. Segler and A. C. Vaucher, "GuacaMol: Benchmarking
Models for de Novo Molecular Design," *Journal of Chemical Information and Modeling*,
vol. 59, no. 3, pp. 1096-1108, 2019. doi:10.1021/acs.jcim.8b00839.

[8] G. W. Bemis and M. A. Murcko, "The Properties of Known Drugs. 1. Molecular
Frameworks," *Journal of Medicinal Chemistry*, vol. 39, no. 15, pp. 2887-2893, 1996.
doi:10.1021/jm9602928.

[9] R. J. Williams, "Simple Statistical Gradient-Following Algorithms for Connectionist
Reinforcement Learning," *Machine Learning*, vol. 8, no. 3-4, pp. 229-256, 1992.
doi:10.1007/BF00992696.

[10] V. Mnih, A. Puigdomenech Badia, M. Mirza, A. Graves, T. P. Lillicrap, T. Harley,
D. Silver and K. Kavukcuoglu, "Asynchronous Methods for Deep Reinforcement Learning," in
*Proceedings of the 33rd International Conference on Machine Learning*, vol. 48, 2016,
pp. 1928-1937. arXiv:1602.01783.

[11] J. Schulman, F. Wolski, P. Dhariwal, A. Radford and O. Klimov, "Proximal Policy
Optimization Algorithms," arXiv preprint arXiv:1707.06347, 2017.

[12] L. Engstrom, A. Ilyas, S. Santurkar, D. Tsipras, F. Janoos, L. Rudolph and
A. Madry, "Implementation Matters in Deep RL: A Case Study on PPO and TRPO," in
*International Conference on Learning Representations*, 2020.
https://openreview.net/forum?id=r1etN1rtPB. Also arXiv:2005.12729.

[13] P. Henderson, R. Islam, P. Bachman, J. Pineau, D. Precup and D. Meger, "Deep
Reinforcement Learning that Matters," in *Proceedings of the AAAI Conference on
Artificial Intelligence*, vol. 32, no. 1, 2018, pp. 3207-3214.
doi: 10.1609/aaai.v32i1.11694.

[14] M. Andrychowicz, A. Raichuk, P. Stanczyk, M. Orsini, S. Girgin, R. Marinier,
L. Hussenot, M. Geist, O. Pietquin, M. Michalski, S. Gelly and O. Bachem, "What Matters
for On-Policy Deep Actor-Critic Methods? A Large-Scale Study," in *International
Conference on Learning Representations*, 2021.
https://openreview.net/forum?id=nIAxjsniDzg. Also arXiv:2006.05990.

[15] J. Adkins, M. Bowling and A. White, "A Method for Evaluating Hyperparameter
Sensitivity in Reinforcement Learning," in *Advances in Neural Information Processing
Systems*, vol. 37, 2024, pp. 124820-124842. doi:10.52202/079017-3964.

[16] R. Agarwal, M. Schwarzer, P. S. Castro, A. C. Courville and M. G. Bellemare, "Deep
Reinforcement Learning at the Edge of the Statistical Precipice," in *Advances in Neural
Information Processing Systems*, vol. 34, 2021, pp. 29304-29320. arXiv:2108.13264.

[17] Google Research, "rliable," GitHub repository.
https://github.com/google-research/rliable.

[18] A. Patterson, S. Neumann, M. White and A. White, "Empirical Design in Reinforcement
Learning," *Journal of Machine Learning Research*, vol. 25, no. 318, pp. 1-63, 2024.

[19] C. H. Wong, K. W. Siah and A. W. Lo, "Estimation of clinical trial success rates and
related parameters," *Biostatistics*, vol. 20, no. 2, pp. 273-286, 2019.
doi:10.1093/biostatistics/kxx069.

[20] C. H. Wong, K. W. Siah and A. W. Lo, "Corrigendum: Estimation of clinical trial
success rates and related parameters," *Biostatistics*, vol. 20, no. 2, p. 366, 2019.
doi:10.1093/biostatistics/kxy072.
