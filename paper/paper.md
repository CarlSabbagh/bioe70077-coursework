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

Reinforcement learning steers generative models of molecules towards desirable
properties, and published benchmarks rank the available algorithms at each
algorithm's own default settings, which differ between algorithms. A reported difference
may therefore reflect the settings rather than the algorithms. We asked whether the
advantage that Advantage Actor-Critic (A2C) holds over REINFORCE in the published ACEGEN
benchmark survives an identical tuning budget over the four hyperparameters their
implementations share. Using ACEGEN unchanged except for two declared reproducibility
fixes, we drew eight configurations once under a recorded sampler seed and applied the same
eight to both arms, on two objectives of the MolOpt benchmark chosen so that one carries
the largest published difference between the arms and the other none: 148 logged runs
at a fixed budget of 10,000 scored molecules, five seeds per condition, with 95 per
cent stratified bootstrap intervals. REINFORCE reproduced its published value on both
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
learning may instead reflect a greater reliance on tuning [15]. Section 6.6 gives both.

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
   and JNK3, at five seeds each with interval estimates. On both objectives the REINFORCE
   cell reproduces and the A2C cell does not, with every difference quantified rather
   than asserted.
2. A matched tuning protocol for two algorithms whose shipped configurations differ,
   in which the set of tuned hyperparameters is not chosen but forced, because only four
   hyperparameters appear in both implementations, and in which the same eight
   configurations, drawn once under a recorded sampler seed, are applied to both arms.
3. A measurement of the sensitivity of both algorithms to the four shared
   hyperparameters, showing that Top-10 AUC varies by 0.4016 across eight configurations
   for REINFORCE and 0.2476 for A2C, so the span a single arm covers under tuning
   exceeds the published difference between the arms by a factor of between 1.8 and 2.9.
4. Declared experiments that test, rather than speculate about, the two candidate
   explanations available on our hardware: an ablation that removes REINFORCE's
   experience replay, performed at the shipped settings and again in the tuned condition
   on each of the two objectives, which measures that component's contribution at two
   step sizes on each, and a diagnostic that restores the asynchronous batch collection
   our reproducibility fix removed.
5. A pre-registered prediction, committed before any JNK3 run, that distinguishes a
   task-specific cause of the A2C shortfall from one that is not specific to the
   objective, and its execution. The two explanations were given opposite predictions in
   advance, and the control task returned the pattern assigned in advance to the
   objective-independent class: A2C short of its published value on both objectives,
   REINFORCE inside its interval on both. Which cause within that class is not identified,
   and Section 10.1 records what the reproduction of REINFORCE in the same environment
   rules out.
6. A behavioural comparison showing what the score does not. Where the two arms are not
   separable by Top-10 AUC their highest-scoring molecules agree with each other less than
   seeds of either arm agree among themselves, and where REINFORCE leads by 0.2048 under
   matched tuning all five of its seeds reach their top 100 on a single scaffold. On JNK3
   the same collapse sends each seed to a different chemistry, so it is a property of the
   algorithm on an objective rather than of the algorithm, and it is the behaviour behind
   the widest cell we report.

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

### 6.1 Reinforcement learning for de novo molecular design

Generative models of molecules written as simplified molecular-input line-entry system
(SMILES) strings are tuned towards a design
objective by reinforcement learning. Olivecrona et al. introduced the approach this study
inherits, tuning a sequence-based generative model through an augmented episodic
likelihood and demonstrating it on analogue generation and on activity against the
dopamine D2 receptor [3]. Thomas et al. examined the learning strategy itself,
benchmarking REINFORCE, REINVENT versions 1 and 2, hill-climbing and best-agent reminder
across six tasks of varying difficulty, one of which was a docking objective, and proposed
Augmented Hill-Climb [4]. That comparison matters here
for a specific reason: the implementation of REINFORCE whose published result we reproduce
carries an experience replay buffer over its highest-scoring molecules, which is a
hill-climbing mechanism rather than a variance reduction, as Section 7.2 sets out. The
strategies that paper separates are therefore not separated in the comparison we audit.

ACEGEN is the source paper of this study [1]. It presents a toolkit for generative drug
design built on TorchRL and validates it by benchmarking its algorithms against other
published generative modelling algorithms, reporting comparable or improved performance
[1]. The version started from is recorded by commit hash in [2].

### 6.2 Benchmarks, and what the reported number measures

The numbers this study reproduces come from a benchmark, so what the benchmark measures
sets the limits of the claim. Brown et al. proposed GuacaMol to standardise the assessment
of models for de novo design, covering distribution fidelity, novelty, and single and
multi-objective optimisation [7]. Gao et al. created the practical molecular optimization
benchmark, which supplies this study's tasks, and reported that most methods described as
state of the art fail to outperform their predecessors under a budget of 10,000 oracle
queries [6]. That is the budget used here, and it is why Section 7.3 states that Top-10 AUC
at a fixed budget measures how fast a high-scoring set is reached rather than converged
performance. Thomas et al. built MolScore, which re-implements GuacaMol, MOSES and MolOpt
within one scoring framework [5] and supplies the oracle for both tasks here. The scaffold
counts in Sections 9.6 and 9.11 are counted in the sense of Bemis and Murcko, who grouped
the atoms of each drug molecule into ring, linker, framework and side-chain atoms and
found 1,179 distinct frameworks among 5,120 compounds [8].

### 6.3 Policy gradients and the two remedies

Williams introduced the class of algorithms from which REINFORCE takes its name and
analysed the effect of subtracting a reinforcement baseline from the return [9].
<!-- CS: this sentence rests on the retrieval and reading of Williams 1992 recorded in
this project on 9 December, not on the OpenAlex record alone, which returned no abstract.
Section 8.3 of that paper carries the counter-prediction recorded in Section 10.3 and
must be re-read before this sentence is accepted. -->
Mnih et al. introduced asynchronous variants of four standard algorithms and reported that
the asynchronous advantage actor-critic variant, A3C, surpassed the state of the art on
Atari while training on a single multi-core processor [10]. A2C, the synchronous variant of
that algorithm, is the second arm compared here: its critic supplies the learned
state-dependent baseline b, formulated in Section 7.2, in place of the b = 0 that ACEGEN's
REINFORCE implementation uses. Schulman et al. proposed proximal policy optimization (PPO),
which limits the size of a policy update through a surrogate objective [11].
These are the two remedies for REINFORCE that the module teaches and that Table 1 of [1]
ranks above it. The second is excluded here for the two reasons in Section 8.2.

### 6.4 Implementation choices against algorithmic ones

The closest ancestor of this study's question is work asking whether a published
improvement belongs to the algorithm or to its implementation. Engstrom et al. studied
code-level optimizations, meaning augmentations found only in implementations or described
as auxiliary details, and reported that they are responsible for most of PPO's gain in
cumulative reward over trust region policy optimization, TRPO [12]. Andrychowicz et al. implemented more than fifty such
choices in one framework and trained over 250,000 agents across five continuous control
environments, stating as their motivation that design choices are usually not discussed in
the literature, which produces a discrepancy between published descriptions of algorithms
and their implementations [14]. Henderson et al. reported that non-determinism in
benchmark environments, combined with the variance intrinsic to the methods, makes
reported results difficult to interpret [13].

This study applies that question to generative chemistry rather than continuous control,
with two differences. The implementations compared here were not written as competing
claims; both ship inside one toolkit, which is why the difference in their shipped
settings, set out in Section 7.4, was available to be matched at all. And the discrepancy
reported here is between a published number and a re-run of the code that produced it,
which is closer to the reproducibility problem Henderson et al. set out than to the
attribution problem Engstrom et al. do. The variability they demonstrate is across random
seeds and baselines, so their account is not itself a case of re-running an author's own
code and missing the number it published.

### 6.5 Hyperparameters and statistical reporting with few runs

Adkins, Bowling and White stated that the performance of modern reinforcement learning
algorithms relies on tuning increasing numbers of hyperparameters, that small changes can
produce large changes in performance, and that the field lacks a widely accepted way of
characterising these interactions [15]. Sections 9.3 and 9.10 report a measurement of that
quantity for the four hyperparameters the two implementations share.

Agarwal et al. argued that point estimates of aggregate performance ignore the uncertainty
implied by a finite number of runs, and advocated interval estimates, performance profiles
and more robust aggregate statistics, releasing the rliable library [16, 17]. Their
recommendations are presented as a practical solution applicable with three to ten runs per
task, and they validate stratified bootstrap intervals, the percentile form among them, at
a varying number of runs. The five seeds per condition reported here therefore sit inside
the range those tools are offered for, which is the ground on which this study reports
intervals rather than more runs. This study follows that recommendation in the form stated
in Section 8.4 and departs from it in one respect that Section 8.4 declares and justifies:
it does not aggregate the two tasks into an interquartile mean, a statistic proposed for
aggregating across a task suite. Patterson et al. set out how to design reinforcement learning
experiments, covering the statistical assumptions behind common performance measures, how
to characterise performance variation, and how to handle hyperparameters and experimenter
bias [18]. The pre-registration in Section 10.4, and the decision not to restate the
hypothesis threshold after the results explained in Section 8.1, answer the last of those.

### 6.6 Where this work sits

Prior work has established that implementation details can account for most of a reported
improvement in continuous control [12], that published algorithm descriptions and their
implementations diverge [14], and that some reported algorithmic improvements may instead
reflect an increased reliance on hyperparameter tuning [15]. In generative chemistry, Gao
et al. tuned most of the 25 methods in the benchmark that supplies this study's tasks and
report that the best setting was in every case not the default suggested by a method's
original paper, concluding that re-tuning is necessary whenever the tasks or the testing
environment change [6]. No such re-tuning has been reported for the reinforcement learning
algorithms ACEGEN compares, where the published comparison that motivates this study ranks
three algorithms whose shipped settings differ in every hyperparameter they share, and
whose REINFORCE and A2C rows, the pair audited here, differ in two of those four and in
whether experience replay is used. This study asks whether that ranking survives when those
settings are matched under an equal tuning budget, on a pair of objectives chosen so that
one carries the largest published difference and one carries none.

## 7. Methodology

### 7.1 What is inherited and what is ours

We used the ACEGEN implementation of REINFORCE and A2C unchanged, at commit
1d3fb4196252dc3ef9042ee73ac58c7c600a36b5, except for two reproducibility fixes applied
through a wrapper that does not edit any ACEGEN file. Both are described in Section 7.5
and both are declared in the Limitations.

Our own contribution is the experimental apparatus and the protocol: the matched tuning
protocol, the configuration generator that writes one committed configuration file per
run, the run index and lab notebook that record every run executed, the selection script
that applies the tuning rule to logged trials, the repeatability check, and the analysis
that produces the intervals reported here. Our code is confined to `src/mine/` and
`scripts/`. No file under the ACEGEN installation was modified, and the harness refuses
to start a run if `git status` reports that installation as dirty.

### 7.2 Problem formulation

<!-- WRITTEN 30 December. Every structural and numeric claim here was read from the ACEGEN
source at commit 1d3fb419 on the day: `acegen/models/gru.py` for the architecture,
`scripts/reinforce/reinforce.py` for the loss and the replay buffer,
`scripts/a2c/a2c.py` for the advantage and the loss terms. The notation and the framing
follow Lectures 6 and 7. No claim about Williams beyond the one already in Section 6.3 is
made here, because that row of `docs/citation_audit.md` is flagged and unticked. -->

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
intermediate credit assignment. The two arms treat that fact differently, and the
difference is in their updates below rather than in the environment.

The policy is written $\pi(a_t \mid s_t, \theta)$, the probability of each next token given
the string so far, where $\theta$ collects every weight of the network. Both arms use the
same architecture, a pretrained prior inherited unchanged: a 256-dimensional embedding of
the token, three gated recurrent unit (GRU) layers of 512 hidden units, layer
normalisation, and a linear head that produces one logit per vocabulary token, from which a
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
variance of the estimate without changing its expected direction, which is the whole reason
the module teaches it as a remedy.

**ACEGEN's REINFORCE sets $b = 0$.** Its loss at the commit we build from is the
negative product of the summed log-probability of a sequence and that sequence's summed
reward, which with a terminal-only reward is the update above with $b = 0$ and $\gamma = 1$,
applied to the whole sequence rather than to each step. The score is non-negative, so every
sampled molecule is pushed up and a good molecule is pushed up only more than a poor one,
rather than a poor one being pushed down. This is the baseline-free case against which A2C's
learned baseline is the comparison, and it is the reason the arms can differ at all.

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
0.05 that rewards a less certain policy, and a Kullback-Leibler (KL) penalty at 0.001 against the
pretrained prior that holds the policy near the distribution it started from. Gradients are
clipped to a norm of 0.5.

**Exploration.** Both arms explore by sampling from the policy rather than by any separate
rule. REINFORCE adds its experience replay buffer: the buffer holds 100 molecules, each
ranked by its score, and a writer that keeps the highest-ranked entries, so the buffer
retains the best-scoring molecules found so far rather than the most recent. Ten are drawn
per update with probability proportional to that score, their loss is concatenated with the
batch's and the two are averaged together, so a molecule already known to score well is
pushed up again in the same gradient step. As Section 6.1 notes, that is a hill-climbing
mechanism rather than a variance reduction, and Section 9.4 measures what it is worth. A2C
has no such component; its entropy bonus works in the opposite direction, against the policy
becoming certain.

**Assumptions, and limitations known in advance.** Both updates assume the batch they are
computed on was drawn from the current policy. That holds for the sampled batch and not for
the replay batch, to which ACEGEN applies no importance-sampling correction, so REINFORCE as
shipped is not strictly on-policy. The critic assumes that the value of a state can be
learned from the same data that trains the actor, which with a terminal-only reward means
predicting a single end-of-sequence score from a partial string. The policy gradient is
unbiased only in expectation, so both arms depend on the batch being large enough for the
estimate to be usable, and the two arms do not agree on that size: 128 molecules per batch
against 16 as shipped. Finally, the theory that motivates a baseline says that a good one
reduces variance, not which one is good, which is why the comparison this paper makes is
empirical rather than analytic.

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

Both fixes are verified rather than asserted. Condition `repeat_check` runs five pairs
at one seed: on Albuterol_similarity, REINFORCE with the seeding fix, A2C without
prefetching, and A2C with ACEGEN's prefetching restored as a negative control; and on
JNK3, the first two of those repeated on the cluster. The pairs are compared molecule by
molecule in generation order.

### 7.6 Computational requirements, and the one hardware difference

The two tasks were run on two machines, and the difference is declared here rather than
left to be inferred from the run index. Every Albuterol_similarity run was trained on an
Apple M4 CPU with 16 GB of memory under macOS 15.6. Every JNK3 run was trained on Imperial
College London's CX3 cluster, on an x86_64 node under Red Hat Enterprise Linux 8.10, with
four CPU cores and 16 GB of memory per job. The second machine was necessary because
JNK3's scoring model requires package versions with no build for the first processor, so
that half of the study could not be run locally at all.

ACEGEN uses a graphics processing unit where one is available and a central processing
unit otherwise. No GPU was used for either task, which was a decision and not a
constraint: the JNK3 reward is computed by a separate scoring process on the CPU, and the
ratio of A2C to REINFORCE wall clock in the two pilot runs, 2.16 on JNK3 against 4.71 on
Albuterol_similarity at equal molecule budgets, is consistent with the scoring process
rather than the policy network dominating the JNK3 wall clock. Those are single runs at a
pilot seed and inform the decision rather than reporting a result.

Within each task both algorithms ran on identical hardware, so no comparison between the
arms is confounded by the machine, and no claim here compares wall clock across the two
tasks. Section 9.7 reports each task's compute separately with its machine named, and the
limitation that follows is Section 11 item 8.

The software versions recorded for every run are identical on both machines: torch 2.11.0,
torchrl 0.11.1, tensordict 0.11.0, rdkit 2026.9.1 and Python 3.11.15, with ACEGEN 1.1 at
the commit given in Section 7.1. The harness refuses to start a run whose installed
versions differ from those its configuration records, and it refused once on the cluster
until the Python patch version was brought into line. Measured compute is reported in
Section 8.6.

### 7.7 The JNK3 scoring server, and one declared difference

JNK3 is scored by MolScore, which launches a separate server process holding one fixed
model file and answers one request per batch of molecules. The server is started on the
first local port on which nothing is yet listening, beginning at 8000. A server takes
tens of seconds to begin answering, so two jobs that start on the same compute node inside
that window select the same port: one binds it, the other's server process exits, and the
second job then queries the first job's server without any record of having done so in
either job's own log beyond the port number.

This has two effects, unequal in consequence. Scores are unaffected: the server evaluates
one fixed model file with fixed fingerprint settings and returns a value per molecule that
does not depend on which client asked, so two clients sharing a server receive what two
servers would have returned. Wall clock is affected in a direction that cannot be
determined, because a shared server answers two runs instead of one and the jobs sharing a
node also share its processor, so sharing cannot be separated from contention. Two A2C
JNK3 runs at the shipped settings shared a server with each other and their wall clocks
therefore support no timing claim, and four runs lost a shared server altogether when its
owner exited and are reported as failed in Section 9.8. Later JNK3 jobs were submitted as
a dependency chain so that no two run at once, which removes the condition without
altering the resources requested for any run.

## 8. Experimental design

### 8.1 The hypothesis

Under matched tuning budgets, the Top-10 AUC gap between A2C and REINFORCE on
Albuterol_similarity narrows by at least half relative to the published 0.14, that is to
0.07 or less, while the gap on JNK3 stays within 0.07 of zero.

This statement was committed before any main or tuning run and is not revised in the
light of the results. Section 10 reports that its premise did not hold.

### 8.2 Reference condition, variables and control

The reference condition is each algorithm at ACEGEN's own shipped configuration, which is
also the
reproduction of the published result; the two are not run twice. The independent
variables are the algorithm, with two levels, and the tuning condition, with two levels.
The dependent variable is Top-10 AUC at a budget of 10,000 scored molecules. The control
task is JNK3, chosen because the published difference between the two algorithms there
is -0.01: a difference opened on the control by matched tuning would indicate that the
protocol manufactures differences rather than revealing them.

A third arm, proximal policy optimization [11], was considered and excluded for two
reasons, both recorded rather than left implicit. First, the shipped PPO configuration
sets `experience_replay: True`, a flag whose own comment in the source reads "If True,
the algorithm is PPO+D", with a replay batch size of 24 and a buffer of 100. Running it
therefore corresponds to the published PPOD row, the row ACEGEN reports for that
variant, rather than the published PPO row, and
which configuration produced the PPO row is not established from the repository, so an
arm built on it would not compare against the row it appears to compare against. Second,
a third arm would add about 20 main runs and 32 matched tuning runs, and its wall clock
on this hardware had not been measured when the decision was taken. The exclusion narrows
the study to the first of the two remedies the module teaches and is a limit on scope,
not a result.

### 8.3 The matched tuning protocol

Exactly four hyperparameters appear in both shipped configurations: the learning rate,
Adam's epsilon, the weight decay, and the number of molecules collected per batch. The
set of tuned hyperparameters is therefore not chosen but forced, because no larger set
can be matched across the two arms. Eight configurations were drawn once by stratified
random search over a Latin hypercube under sampler seed 7, recorded in
`configs/tuning/draw_seed7.yaml`, and applied to both arms. Each was evaluated at two
tuning seeds, 201 and 202, disjoint from the five seeds reported, and the configuration
with the higher mean was selected. Selection on the reported seeds would bias that choice
upwards, which is why the tuning seeds are kept separate. This is the two-stage procedure
Patterson et al. describe, in which the selected configuration is re-evaluated on a new set
of seeds, and which they state gives an unbiased estimate of performance for the
configuration chosen [18]. Table S16 of `docs/supplementary_tables.md` lists every setting
of every reported condition beside the shipped value it came from.

One derived setting follows from tuning the batch size. ACEGEN ships A2C with its
mini-batch size equal to its batch size, so each collected batch produces exactly one
update. We let the mini-batch size track the batch size; holding it fixed while the batch
size rose would have introduced mini-batching as a second simultaneous change.

The comparison establishes parity over the hyperparameters the two implementations share,
not over the full space each exposes. A2C's entropy coefficient, KL coefficient, discount
factor, advantage-estimation parameter, critic coefficient and gradient-clipping
threshold remained at their shipped values, because REINFORCE's implementation has no
counterpart for any of them.

### 8.4 Conditions, seeds and repeats

Five seeds, 101 to 105, were used for every reported condition. Uncertainty is a 95 per
cent stratified bootstrap percentile confidence interval over seeds, resampling with
replacement 10,000 times, following the rliable library. The interval on a difference
between two conditions is formed by resampling each condition's seeds independently rather
than as matched pairs. Patterson et al. recommend paired comparisons where they apply,
because pairing removes a nuisance source of variation shared by the two arms at a given
seed [18]. No such shared source exists here: the scoring function is deterministic and
identical for both arms, and the two implementations draw different numbers of random
values at the same seed, REINFORCE collecting 128 molecules per batch as shipped and A2C
16, so a seed does not index a common condition across the arms. The unpaired interval is
therefore the one this design admits, and it is the wider of the two. Every score is computed from the molecules a run generates while it is training. No
held-out evaluation set exists, because the scoring oracle is the design objective itself,
and the budget, the oracle and this arrangement are identical for both arms. The generator
is seeded at 20261216, recorded in
`scripts/make_figures.py`, so every interval in this paper reproduces to the digit. The two tasks are reported separately and
not aggregated into an interquartile mean, which over two tasks and five seeds would
discard four of ten runs. Figures S4 and S5 of `docs/supplementary_tables.md` plot every
reported run of each task as a point beside its condition's mean and interval, so the five
values behind every cell below are visible rather than summarised.

Six conditions sit outside the headline comparison and are declared as such: an
ablation that removes REINFORCE's experience replay at otherwise default settings on each
of the two objectives, the same ablation in the tuned condition on each of the two
objectives, a diagnostic that restores ACEGEN's prefetching for A2C at otherwise default
settings, and the repeatability check of Section 7.5. None appears in any score table. The
two tuned ablations and the JNK3 shipped-settings ablation were declared, with the reading
of every outcome fixed, in sections 12.6, 12.7 and 12.8 of `docs/experimental_design.md`
and committed before their runs existed.

### 8.5 Logging

Every run is defined by a committed configuration file, carries a unique run identifier,
records its seed, and writes raw outputs and full logs. One row per run is appended to
`results/run_index.csv`, with software versions, hardware and wall-clock time, and a
dated entry keyed by the same identifier is appended to the lab notebook in the same
operation. Every run executed is reported, including any that failed. No number in this
paper appears unless it traces to a row in that index.

### 8.6 Compute

Measured wall clock for the Albuterol_similarity half of the study, over the 76 logged
runs, is given in Section 9.7.

### 8.7 JNK3

The JNK3 half was executed after the Albuterol_similarity half, on the cluster described
in Section 7.6, because its scoring model requires package versions with no build for the
processor used locally. Seventy-two JNK3 runs have been executed: two pilot runs at a
seed outside every reported set, the five-seed default and tuned conditions for both
algorithms, the tuning sweep, the two replay ablations of Section 9.4 and a repeatability
pair. The default condition is reported in Section 9.8, the
tuned condition and the equivalence test in Section 9.9, and the sweep in Section 9.10.
Four tuning runs failed for the reason given in Section 7.7 and were resubmitted under
new run_ids, so every one of the eight sampled configurations has both of its tuning
seeds and the selection rule of Section 8.3 admits a winner. The ten runs of the tuned
condition were chained one at a time on the scheduler, so that no two of them started a
scoring server in the same moment. The JNK3 predictions committed in advance are
reported in Section 10.4.

## 9. Results

<!-- ELEMENT 9 RULE: objective reporting only. No interpretation in this section, and
no sentence that explains why a number is what it is. Every table is referenced by
number in the text below. Uncertainty accompanies every comparison. All values are
computed from results/run_index.csv; per-seed values are in that file. -->

All values below are Top-10 AUC at a budget of 10,000 scored molecules, reported as the
mean over five seeds plus or minus one standard deviation, with a 95 per cent stratified
bootstrap confidence interval over seeds in brackets. Differences are reported with the
bootstrap interval on the difference. Table S17 of `docs/supplementary_tables.md` adds the
median and the seed and value of the worst and best run of every cell below. Every run of
every reported condition completed: the five failures in the index belong to the tuning and
repeatability conditions, which supply no reported value.

Seventy-six runs were executed on Albuterol_similarity and all are logged in
`results/run_index.csv`. Seventy-five completed. One, `a2c_albuterol_repeat1_s901`, failed
before generating a molecule when a package import did not resolve after the installed
copy of ACEGEN was moved; it is retained with status `failed`, its cause is in the
laboratory notebook, and the retry carries a separate run_id. No reported value depends
on it.

### 9.1 Reproduction of the published results

Table 1 compares our default condition with the published values on both objectives, and
Figure 1 shows both tuning conditions against those values on Albuterol_similarity. The
Albuterol_similarity rows are discussed here and the JNK3 rows in Section 9.8.

![](figures/fig1_headline.pdf)

**Figure 1. A2C's published result does not reproduce on Albuterol_similarity, and
matched tuning puts REINFORCE ahead.** Top-10 AUC
(dimensionless) for both algorithms at ACEGEN's shipped settings and after the matched
tuning protocol of Section 8.3. Filled markers are our five-seed means with 95 per cent
stratified bootstrap intervals over seeds; open markers at the shipped settings are the
published means with their standard deviations, from Table 1 of [1]. Circles are
REINFORCE, squares are A2C. Higher is better. Generated by `scripts/make_figures.py`
from `results/run_index.csv`.

**Table 1. Reproduction of ACEGEN's published results on both objectives.** Top-10 AUC,
reported as stated at the head of Section 9; published values are the mean and standard
deviation over five seeds as reported in Table 1 of [1]. A cell counts as reproduced when
the published mean falls inside our interval, a rule fixed before the runs in
`docs/reproduction_target.md`. The JNK3 rows are discussed in Section 9.8.

| Objective | Algorithm | Published | Ours | Difference | Reproduced |
|---|---|---|---|---|---|
| Albuterol_similarity | REINFORCE | 0.68 plus or minus 0.03 | 0.6903 plus or minus 0.0318 [0.6629, 0.7133] | +0.0103 | Yes |
| Albuterol_similarity | A2C | 0.82 plus or minus 0.04 | 0.6863 plus or minus 0.0352 [0.6616, 0.7162] | -0.1337 | No |
| JNK3 | REINFORCE | 0.75 plus or minus 0.03 | 0.7616 plus or minus 0.0286 [0.7434, 0.7873] | +0.0116 | Yes |
| JNK3 | A2C | 0.74 plus or minus 0.06 | 0.6831 plus or minus 0.0115 [0.6735, 0.6906] | -0.0569 | No |

The published difference between the two algorithms on this objective is +0.14 in A2C's
favour. In our default condition it is -0.0039, 95 per cent CI -0.0384 to +0.0354.

### 9.2 The effect of matched tuning

Table 2 gives both algorithms in both tuning conditions on both objectives. The
Albuterol_similarity rows are discussed here and the JNK3 rows in Section 9.9.

**Table 2. Top-10 AUC by algorithm, tuning condition and objective.** Reported as stated
at the head of Section 9. The default condition is ACEGEN's shipped configuration; the
tuned condition uses the configuration selected for each arm by the protocol of Section
8.3, at tuning seeds disjoint from those reported here, which gives each arm the same
number of trials, the same tuned hyperparameters, the same per-trial budget and the same
sampler seed. The JNK3 rows are discussed in Section 9.9.

| Objective | Condition | REINFORCE | A2C |
|---|---|---|---|
| Albuterol_similarity | Default | 0.6903 plus or minus 0.0318 [0.6629, 0.7133] | 0.6863 plus or minus 0.0352 [0.6616, 0.7162] |
| Albuterol_similarity | Tuned | 0.9187 plus or minus 0.0173 [0.9057, 0.9330] | 0.7139 plus or minus 0.0633 [0.6645, 0.7634] |
| JNK3 | Default | 0.7616 plus or minus 0.0286 [0.7434, 0.7873] | 0.6831 plus or minus 0.0115 [0.6735, 0.6906] |
| JNK3 | Tuned | 0.7660 plus or minus 0.1539 [0.6468, 0.8852] | 0.7114 plus or minus 0.0282 [0.6878, 0.7320] |

Matched tuning raised REINFORCE by 0.2285 (95 per cent CI +0.2015 to +0.2584) and A2C by
0.0276 (-0.0291 to +0.0844). The difference between the arms is -0.0039 (-0.0384 to
+0.0354) at the shipped settings and -0.2048 (-0.2548 to -0.1526) after matched tuning.
Figure 2 gives the same measurement against molecule budget for the four
Albuterol_similarity cells, and Figure S11 of `docs/supplementary_tables.md` the four JNK3
cells.

![](figures/fig7_learning.pdf)

**Figure 2. At the shipped settings the two arms track each other throughout training;
under matched tuning REINFORCE separates early and holds the lead.** Top-10 AUC
(dimensionless) against the number of molecules generated, for all four
Albuterol_similarity cells, n = 5 seeds per curve. Each point is the mean over seeds with
a 95 per cent stratified bootstrap band, computed by calling the benchmark's own Top-10
AUC function with the budget cut to that point, so the value at the final budget of 10,000
molecules is the value tabulated in Tables 1 and 2. Higher is better. Generated by
`scripts/make_learning_curves.py` from `results/raw/`.

### 9.3 Sensitivity to the four shared hyperparameters


Across the eight sampled configurations, the mean over the two tuning seeds ranged from
0.5123 to 0.9139 for REINFORCE, a range of 0.4016, and from 0.5193 to 0.7669 for A2C, a
range of 0.2476. The selected configurations were t07 for REINFORCE and t04 for A2C. The
eight configurations with their learning rates and batch sizes, and the score of each
under each arm, are Table S1 of `docs/supplementary_tables.md`, and the same values are
drawn as Figure S1 there; the full draw is in `configs/tuning/draw_seed7.yaml`. These are
means over two tuning seeds and are selection values, not results: they are not comparable
with the five-seed values in Tables 1 and 2.


### 9.4 Ablation: experience replay

Table 3 gives the four ablations and the diagnostic. Rows one and two are at otherwise
default settings on Albuterol_similarity, rows three and four repeat the replay ablation
in the tuned condition on each objective, and row five is the shipped-settings replay
ablation on JNK3, which completes the two-by-two of objective against step size. Figures
S10 and S3 of `docs/supplementary_tables.md` draw the Albuterol_similarity and the JNK3
rows.

**Table 3. Declared ablations and diagnostic, both objectives.** Reported as stated at
the head of Section 9. Each row differs from its reference condition in exactly one
respect, so in each ablation only `experience_replay` differs. Rows one to three are on
Albuterol_similarity and rows four and five on JNK3. No row enters Table 1 or Table 2.

| Condition | Differs from | Top-10 AUC | Difference from reference |
|---|---|---|---|
| REINFORCE, experience replay removed | REINFORCE default | 0.6151 plus or minus 0.0236 [0.5966, 0.6324] | -0.0752, 95% CI -0.1058 to -0.0427 |
| A2C, ACEGEN's prefetching restored | A2C default | 0.7155 plus or minus 0.0578 [0.6703, 0.7606] | +0.0291, 95% CI -0.0245 to +0.0829 |
| REINFORCE tuned, experience replay removed | REINFORCE tuned | 0.6490 plus or minus 0.0703 [0.5940, 0.6997] | -0.2698, 95% CI -0.3297 to -0.2177 |
| REINFORCE tuned, experience replay removed, JNK3 | REINFORCE tuned, JNK3 | 0.5283 plus or minus 0.1159 [0.4356, 0.6201] | -0.2377, 95% CI -0.3821 to -0.0836 |
| REINFORCE, experience replay removed, JNK3 | REINFORCE default, JNK3 | 0.7068 plus or minus 0.0359 [0.6787, 0.7336] | -0.0548, 95% CI -0.0911 to -0.0198 |

With ACEGEN's prefetching restored for A2C and REINFORCE at its default settings, the
difference between the arms is +0.0252 (95 per cent CI -0.0258 to +0.0770).

Removing experience replay from the tuned REINFORCE configuration lowered the mean by
0.2698 (95 per cent CI 0.2177 to 0.3297), which is larger than the 0.2048 (0.1526 to
0.2548) difference between the arms it would have to carry. With replay removed, the arms
differ by -0.0650 (95 per cent CI -0.1426 to +0.0066), which does not exclude zero, so
they are not separable in the tuned condition once replay is removed, as they are not
separable in the default condition, where the difference is -0.0039 (-0.0384 to +0.0354).

The same component contributed 0.0752 (0.0427 to 0.1058) at the shipped settings and
0.2698 (0.2177 to 0.3297) at the tuned settings, a difference of a factor of 3.6 between
two conditions whose only relevant change is the selected learning rate, 7.53e-4 against a
shipped 1e-4. Section 12.6 of the experimental design fixed the reading of this condition
before the runs were executed, and the outcome falls between the first two readings it
states: the interval on the contribution of replay excludes zero, while the mean with
replay removed falls 0.0155 below the lower bound of the tuned A2C interval rather than
inside it. The claim supported is therefore that the REINFORCE lead under matched tuning
does not survive the removal of experience replay, and not that A2C leads once it is
removed. Figure S3 of `docs/supplementary_tables.md` shows both ablation rows of that objective
beside tuned A2C, and Figure S10 the Albuterol_similarity rows.

### 9.5 Repeatability

Repeatability is measured as agreement between the molecule sequences of two runs at the
same seed, compared position by position in generation order. Scores are not compared,
because two runs that differ would differ in score by chance and a score comparison would
carry no information about determinism.

Three pairs were run at seed 901 on the Apple M4. REINFORCE with the seed applied agreed
at 10,108 of 10,108 positions and A2C with prefetching off at 10,012 of 10,012, both
pre-stated as identical. The third pair is a negative control: with ACEGEN's asynchronous
mini-batch prefetching restored, the two runs were pre-stated as expected to differ and
agreed at 16 of 10,000 positions. The check is informative only because it detects that
difference. Determinism does not transfer between processors, so two further pairs, one
per arm, were run at the same seed on the cluster of Section 7.6, where every JNK3 run was
executed. Both agreed at every position, 10,090 of 10,090 and 10,000 of 10,000, each
pre-stated as identical in Section 8.4 of the experimental design, which also fixed the
reading of a disagreement before the runs were submitted. Determinism from the recorded
seed therefore holds on both machines and for both arms. Table S2 of
`docs/supplementary_tables.md` gives the five pairs, the ten run_ids and the position of
the control pair's first disagreement.

Every run reported in Sections 9.1 to 9.4 was produced with the seed applied and
prefetching off, so each is repeatable from its recorded seed. The five runs of the
diagnostic condition in Section 9.4 were produced with prefetching restored and are
therefore not repeatable from their seed, by construction, as their configuration files
and Section 12.4 of the experimental design state.

The two A2C runs of that pair generated byte-identical molecule sequences in 10,863.5 s
and 4,698.4 s respectively, a factor of 2.31 for a computation that differs in nothing.
Wall clock on this shared cluster is therefore an unreliable measure of the work done,
which bears on the anomaly reported as item 9 of Section 11.

### 9.6 Behavioural comparison at matched score

At default settings the two arms are not separable by score (Section 9.1). What each arm
found was computed from the molecules saved under `results/raw/` for the ten default runs
by `scripts/behavioural_overlap.py`, with no additional runs. The full tables for both
conditions are Tables S3 to S6 of `docs/supplementary_tables.md`.

Agreement between the highest-scoring molecule sets of two runs was measured as a Jaccard
index, within each arm over the 10 seed pairs of that arm and between arms over the 25
cross-arm pairs. On all three measures the between-arm value is below both within-arm
values: 0.042 between arms against 0.080 and 0.126 within, for the top 10 by molecule;
0.019 against 0.033 and 0.058 for the top 100 by molecule; and 0.089 against 0.114 and
0.328 for the top 100 by Bemis-Murcko scaffold. The standard deviations of the top-10 row
and of the within-REINFORCE column are of the same order as the means they accompany, so
the ordering is consistent across the three measures rather than established by any one
of them. The same comparison on JNK3 is Section 9.11, where the ordering holds for
overlap and internal diversity and reverses for the scaffold count.

In the top 100, REINFORCE produced 2.8 plus or minus 2.0 distinct scaffolds against A2C's
17.4 plus or minus 6.6, and internal diversity, the mean pairwise Tanimoto distance on
2048-bit ECFP4 fingerprints within a run's top 100, was 0.630 plus or minus 0.100 against
0.772 plus or minus 0.025. The unique-generation rate, the proportion of generated
molecules not previously generated in the same run, fell over the four quarters of the
budget from 1.000 to 0.891 for REINFORCE while A2C stayed at 0.993 or above.


The per-run scaffold count ranges from 1 to 6 for REINFORCE and 7 to 25 for A2C, and two
of the five REINFORCE runs reached their top 100 on a single scaffold.

In the tuned condition, where the two arms are separable by score and REINFORCE leads by
0.2048 (Section 9.2), each of the five REINFORCE runs has exactly one distinct scaffold in
its top 100 and the within-REINFORCE scaffold overlap is 1.000 plus or minus 0.000, so all
five seeds reached their top 100 on the same single scaffold. The per-run count of valid
unique molecules is 3001 plus or minus 289, ranging from 2,645 to 3,349, against 9,402 to
9,522 for the same algorithm at default settings. The unique-generation rate falls from
0.758 in the first quarter of the budget to 0.095 in the last. Per-run values are in
`results/behavioural_per_run[_tuned][_jnk3].csv` and every run pair in
`results/behavioural_overlap[_tuned][_jnk3].csv`.

The same five measures were computed on the tuned condition with experience replay
removed (Section 9.4), from the molecules those five runs had already written. Removing
replay raises the unique-generation rate in the last quarter of the budget from 0.095
plus or minus 0.029 to 0.411 plus or minus 0.177, internal diversity from 0.516 plus or
minus 0.068 to 0.684 plus or minus 0.038, and the count of valid unique molecules from
3001 plus or minus 289 to 4288 plus or minus 1037. The count of distinct scaffolds in the
top 100 rises from 1.0 plus or minus 0.0 to 3.2 plus or minus 2.2, against 2.8 plus or
minus 2.0 for the same algorithm at default settings. The within-REINFORCE scaffold
overlap falls from 1.000 plus or minus 0.000 to 0.270 plus or minus 0.263. Per-run values
and every run pair are in
`results/behavioural_[per_run|overlap]_ablation_noreplay_tuned.csv`, and the three
conditions are set side by side in Table S12 of `docs/supplementary_tables.md`.

For comparison with the published behavioural evidence, Table 2 of [1] reports the
proportion of unique molecules generated, summed over the 23 MolOpt tasks, as 22.28 plus
or minus 0.10 for REINFORCE and 18.38 plus or minus 0.50 for A2C. That quantity is the
whole-run unique proportion over all tasks; the quantities reported here are per-task
and, for the scaffold count and internal diversity, restricted to the top 100.

### 9.7 Compute

All 76 logged runs took 24.66 hours of processor time in total on one Apple M4 CPU, of
which 75 completed and one failed; the failed run is counted in the total. Median per-run
times ranged from 125.6 s for the REINFORCE ablation block to 5740.8 s for the REINFORCE
tuned block. The per-block run counts, medians and totals are Table S7 of `docs/supplementary_tables.md`.


A2C is slower than REINFORCE at the same molecule budget. ACEGEN ships A2C at 16
molecules per batch against REINFORCE's 128, so an equal molecule budget is not an equal
wall clock.

The tuned block is excluded from per-run timing claims. The same configuration took
290.2 s per run in the REINFORCE tuning sweep and a median of 5740.8 s in the tuned block
at identical settings, and within that block single runs of each arm differ from their
neighbours by factors of about five and twenty. One run of the tuning sweep is excluded
on the same grounds, at 1083.0 s and 158.9 s on identical settings. Scores in the tuned
block agree with the same configurations at the tuning seeds. The per-run values are in
Table S7.

### 9.8 JNK3: reproduction at the shipped settings

<!-- The Results are currently ordered by finding, with Albuterol first, because the
JNK3 half arrived later. Once the JNK3 tuned condition has been run, Section 9 is to be
reorganised by task in one pass, so that each task's reproduction, tuning and behavioural
results sit together. Deferring that avoids renumbering every table twice. -->

Seventy-two runs were executed on JNK3 and all are logged in `results/run_index.csv`.
Sixty-eight completed. Four failed, all in the tuning sweep: `a2c_jnk3_tune_t07_s201`,
`reinforce_jnk3_tune_t06_s201`, `reinforce_jnk3_tune_t07_s202` and
`reinforce_jnk3_tune_t08_s202`. Each lost the MolScore scoring server it was querying,
part way through its budget, by the mechanism in Section 7.7. They are retained with
status `failed` and no value reported here depends on them.

Figure 3 shows the default condition on JNK3 against the published values; its rows are
the lower half of Table 1.

![](figures/fig1_headline_jnk3.pdf)

**Figure 3. JNK3 at shipped settings, with the published values.** Top-10 AUC
(dimensionless) for both algorithms at ACEGEN's shipped settings. Filled markers are our
five-seed means with 95 per cent stratified bootstrap intervals over seeds; open markers
are the published means with their standard deviations, from Table 1 of [1]. Circles
are REINFORCE, squares are A2C. Higher is better. Generated by
`scripts/make_figures.py --task jnk3` from `results/run_index.csv`; the underlying
run_ids are listed in Section 13.

REINFORCE reproduces on JNK3 and A2C does not, the same pattern as on
Albuterol_similarity: REINFORCE 0.7616 plus or minus 0.0286 [0.7434, 0.7873] against a
published 0.75, and A2C 0.6831 plus or minus 0.0115 [0.6735, 0.6906] against a published
0.74, a shortfall of 0.0569.

The published difference between the two algorithms on this objective is -0.01. In our
default condition the difference is -0.0785 (95 per cent CI -0.1045 to -0.0580).

Section 2 states the JNK3 equivalence claim under matched tuning, so the value above is
not a test of that claim. That test is Section 9.9.

The 72 logged JNK3 runs took 68.05 hours in total on CX3, with four cores and 16 GB per
job, of which 68 completed and four failed; the failed runs are counted in the total.
Median per-run times ranged from 1552.0 s for the REINFORCE default block to 7780.9 s for
the two-run A2C repeatability pair, broken down per block in Table S8 of
`docs/supplementary_tables.md`. It is reported separately from the Albuterol_similarity
compute and not compared with it, because the two tasks ran on different machines.


No ratio of A2C to REINFORCE wall clock is computed from this table. Two of the five A2C
default runs, `a2c_jnk3_default_s101` and `a2c_jnk3_default_s102`, shared one scoring
server by the mechanism of Section 7.7: their scores are unaffected and their wall clocks
carry no timing claim. The first of them is the median A2C default run, which is why the
ratio quoted in Section 7.6 is taken from the two pilot runs, which ran alone on their
nodes.

### 9.9 JNK3 under matched tuning, and the equivalence test

The selection rule of Section 8.3 chose configuration t07 for REINFORCE and t04 for A2C,
the same two configurations it chose on Albuterol_similarity. The JNK3 rows of Table 2
give the tuned condition beside the default condition.

Matched tuning moved neither arm far on this objective: REINFORCE by +0.0044 (95 per cent
CI -0.1178 to +0.1251) and A2C by +0.0283 (+0.0036 to +0.0509).

Section 2 states the JNK3 claim as an equivalence claim at a margin of 0.07, fixed in
Section 2.2 before any JNK3 run from the published standard deviations. An equivalence
claim at that margin is supported only when the whole confidence interval on the
difference lies inside plus or minus 0.07. Under matched tuning the difference is -0.0546 (95 per cent CI -0.1736 to +0.0692).

The point estimate lies inside the declared margin and the interval does not. The claim
is therefore not supported. The failure is a failure to demonstrate equivalence at 0.07
and not a demonstration of a difference: the interval also contains zero, and it contains
the published difference of -0.01. Neither equivalence at 0.07 nor a difference is
established by the data as it stands, and no stronger statement is made here.

The width of that interval is attributable to one cell. The five tuned REINFORCE runs
have a standard deviation of 0.1539 and span 0.5918 to 0.9167, which is the largest
spread of any cell reported in this paper: five times the A2C cell beside it and thirteen
times the tightest cell, the A2C default condition at 0.0115. The configuration selected
for REINFORCE on two tuning seeds is therefore not stable across the five reported seeds
on this objective. The equivalent comparison on Albuterol_similarity, with the same
selected configuration, gave a tuned REINFORCE standard deviation of 0.0173.

The tuned replay ablation of Section 9.4 was repeated on JNK3, declared in advance in
section 12.7 of `docs/experimental_design.md`, and is row four of Table 3. Removing
experience replay from the tuned REINFORCE configuration lowered the mean from 0.7660 to
0.5283, a difference of -0.2377 (95 per cent CI -0.3821 to -0.0836), against -0.2698 (95
per cent CI -0.3297 to -0.2177) for the same single change on Albuterol_similarity. The
two intervals overlap and neither contains zero. With replay removed, tuned REINFORCE on
JNK3 lies below tuned A2C by -0.1830 (95 per cent CI -0.2750 to -0.0896), where the same
comparison on Albuterol_similarity gave -0.0650 (95 per cent CI -0.1426 to +0.0066). The
five ablated runs have a standard deviation of 0.1159 against 0.1539 for the condition
they ablate; as stated in section 12.7 before these runs, the standard deviation of five
values carries no interval and no inference is drawn from the difference between those
two numbers. None of these five runs enters Table 1 or Table 2 or the equivalence test,
which is computed from the tuned cells of Table 2 alone.

The same ablation was then performed at ACEGEN's shipped settings on JNK3, declared in
advance in section 12.8 of `docs/experimental_design.md`, and is row five of Table 3. It
completes the two-by-two of objective against step size, so the contribution of
experience replay is now measured at both step sizes on both objectives. Removing replay
at the shipped settings lowered the JNK3 mean from 0.7616 to 0.7068, a difference of
-0.0548 (95 per cent CI -0.0911 to -0.0198), whose interval excludes zero and whose
magnitude is smaller than the -0.2377 measured for the same single change at the tuned
settings. The ratio of the two JNK3 values is 4.3 and the ratio of the two
Albuterol_similarity values, -0.2698 against -0.0752, is 3.6, with the same change of
learning rate in both cases, from 1e-4 to 7.53e-4. The two ratios are reported as two
measured numbers side by side; as stated in section 12.8 before these runs, no interval
is placed on either ratio and no test of the difference between them is performed. This
is outcome 1 of the three fixed in advance in that section. These five runs enter no
score table and do not affect the equivalence test.

### 9.10 Sensitivity to the four shared hyperparameters on JNK3

Across the same eight sampled configurations, applied to JNK3, the mean over the two
tuning seeds ranged from 0.5481 to 0.8540 for REINFORCE, a range of 0.3059, and from
0.5802 to 0.7380 for A2C, a range of 0.1578. The ordering matches Section 9.3: the range
is larger for REINFORCE than for A2C on both objectives, and on both it exceeds the
published difference between the arms on that objective. The eight configurations with
the score of each under each arm are Table S9 of `docs/supplementary_tables.md`, and the
same values are drawn as Figure S2 there. As in Section 9.3 these are means over two
tuning seeds and are selection values, not results.


### 9.11 Behavioural comparison on JNK3

The same five measures were computed for the twenty JNK3 runs of the default and tuned
conditions, from the molecules already saved under `results/raw/` and with no additional
runs. The full tables are Tables S10 and S11 of `docs/supplementary_tables.md`.

At shipped settings the separation between the arms is sharper than on
Albuterol_similarity. The between-arm Jaccard index is 0.000 for the top 10 by molecule,
0.000 for the top 100 by molecule and 0.001 for the top 100 by scaffold, against
within-arm values of 0.005 and 0.016, 0.015 and 0.023, and 0.048 and 0.040. The two arms
score within 0.0785 of each other (Section 9.8) and their highest-scoring sets do not
intersect.

One measure runs the other way on this objective. In the top 100, REINFORCE produced 83.0
plus or minus 5.2 distinct scaffolds against A2C's 75.4 plus or minus 8.4, where on
Albuterol_similarity the same comparison gave 2.8 against 17.4. Internal diversity keeps
its direction, 0.375 plus or minus 0.045 for REINFORCE against 0.683 plus or minus 0.015
for A2C. REINFORCE's top 100 therefore spans more distinct scaffolds than A2C's while
being less varied by fingerprint distance, and the two measures disagree.

In the tuned condition the collapse reported for Albuterol_similarity in Section 9.6
appears again, with the opposite consequence for agreement between seeds. Every
within-REINFORCE Jaccard index is 0.000 plus or minus 0.000 on all three measures, where
the Albuterol tuned condition gave 1.000 plus or minus 0.000 by scaffold. The per-run
count of distinct scaffolds is 39.2 plus or minus 27.8, ranging from 1 to 78, and the
count of valid unique molecules ranges from 759 to 7,017 against a 10,000-molecule budget.
The unique-generation rate in the first quarter is already 0.616 plus or minus 0.193.

Across the five tuned REINFORCE runs, no behavioural measure orders with score: the
correlation with Top-10 AUC is -0.09 for the count of valid unique molecules, +0.50 for
the scaffold count and +0.39 for internal diversity, over five runs. No claim is made that
the degree of collapse determines the score.

The same five measures were computed on the JNK3 tuned condition with experience replay
removed (Section 9.9), from the molecules those runs had already written, and the result
differs from the Albuterol counterpart of Section 9.6 in the one measure that did not
recover there. The per-run count of distinct scaffolds rises from 39.2 plus or minus 27.8
to 69.8 plus or minus 30.5, against 83.0 plus or minus 5.2 for the same algorithm at the
shipped settings, so on this objective removing replay returns most of the scaffold
breadth that the tuned setting removed. Internal diversity rises from 0.288 plus or minus
0.088 to 0.656 plus or minus 0.056 and the unique-generation rate in the final quarter from
0.302 plus or minus 0.320 to 0.602 plus or minus 0.412, with valid unique molecules at 5616
plus or minus 2197 of the 10,000-molecule budget. Every within-REINFORCE Jaccard index
remains 0.000 plus or minus 0.000, as it already was with replay on, so on JNK3 there is no
agreement between seeds for the ablation to remove. The standard deviations of the
final-quarter rate and of the scaffold count are of the same order as or larger than the
means they accompany, and no claim rests on either taken alone. Per-run values and every
run pair are in `results/behavioural_[per_run|overlap]_ablation_noreplay_tuned_jnk3.csv`
and the three JNK3 conditions are set side by side in Table S13 of
`docs/supplementary_tables.md`.

### 9.12 Robustness of the reporting convention

Top-10 AUC integrates over the budget, so it rewards reaching a high-scoring set early as
well as reaching it. To establish what that contributes, a second summary was computed from
the same molecules: the mean score of the ten best valid and unique molecules each run
produced within its own budget, the end state of the same run where Top-10 AUC is the area
under the path to it. The filtering, the budget and the endpoint are identical under both.
This analysis was chosen after the results above were known and is declared as such, dated,
in section 12.9 of `docs/experimental_design.md`. It is not the published metric, it
replaces no reported number, and no cell of Table 1 or Table 2 changes. Table S14 of
`docs/supplementary_tables.md` gives both summaries for all forty runs, from
`scripts/metric_robustness.py`.

Under matched tuning on Albuterol_similarity the difference between the arms is -0.2048 by
Top-10 AUC and -0.0630 (95 per cent CI -0.1213 to -0.0051) by the end-state summary, a
factor of 3.3. The tuned REINFORCE end-state value is 1.0000 in each of the five seeds, and
the tuned A2C value is 0.9370 (95 per cent CI 0.8787 to 0.9949): both arms reach the top of
this objective's range, and the Top-10 AUC difference between them is accumulated before
they do. Under matched tuning on JNK3 the end-state difference is -0.0076 (95 per cent CI
-0.1248 to +0.1206); no comparison is drawn with the published -0.01, because the published
figures are Top-10 AUC and the two quantities are not the same measurement.

The shipped-settings rows move in the other direction. On Albuterol_similarity the
difference is -0.0039 by Top-10 AUC, whose interval contains zero, and -0.0791 (95 per cent
CI -0.1229 to -0.0139) by the end-state summary, whose interval does not. On JNK3 it is
-0.0785 and -0.1214 (95 per cent CI -0.1442 to -0.1006), both excluding zero. The statement
in Section 9.1 that the arms are not separable at the shipped settings is therefore specific
to Top-10 AUC on Albuterol_similarity.

### 9.13 Probability of improvement and performance profiles

Every difference reported above compares two means. Two further summaries of the same forty
runs, both from Agarwal et al. [16, 17] and computed by `scripts/make_seed_figures.py`, do
not. The probability of improvement is the fraction of the twenty-five pairs that can be
formed by taking one run from each arm in which the A2C run scores higher, with a bootstrap
interval drawn as in Section 8.4. The performance profile is the fraction of each arm's runs
whose Top-10 AUC exceeds a threshold, across all thresholds. Neither introduces a new
measurement or replaces a reported number. Figures S6 to S9 of
`docs/supplementary_tables.md` plot both for both objectives.

On Albuterol_similarity the probability of improvement is 0.440 (95 per cent CI 0.000 to
0.800) at the shipped settings and 0.000 (0.000 to 0.000) under matched tuning. On JNK3 it
is 0.000 (0.000 to 0.000) at the shipped settings and 0.400 (0.000 to 0.800) under matched
tuning. The two conditions at 0.000, in which no A2C run of the five exceeds any REINFORCE
run, are the two whose Top-10 AUC difference has an interval excluding zero: matched tuning
on Albuterol_similarity and the shipped settings on JNK3. In the other two the interval on
this quantity runs from 0.000 to 0.800 at five runs per arm.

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
explanation resting on the environment as a whole is already excluded by our own results:
REINFORCE reproduced on the same processor, in the same software environment, under the
same scoring code, on both objectives. Whatever differs from the runs behind Table 1 of
[1] therefore acts on the A2C path and not on the shared one.

Three candidates survive that constraint and none can be tested here. The first is the
commit behind the published numbers, which the source paper does not identify, so the A2C
implementation we ran may not be the one that produced 0.82. The second is the version of
the reinforcement learning library beneath it, since A2C depends on that library's
advantage estimator and loss while REINFORCE uses neither. The third is the interaction
between the processor and A2C's much smaller batch, 16 molecules against REINFORCE's 128,
which is the one shipped difference that changes how often the two arms update. The
candidate we could test, the batch prefetching our reproducibility fix removed, was tested:
restoring it moved the A2C mean by +0.0291 (95 per cent confidence interval -0.0245 to
+0.0829), which does not exclude zero and does not account for a shortfall of 0.1337.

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

Two readings of that are available and only one survives our own ablation. The reading
that matched tuning favours REINFORCE as an algorithm is not supported, because removing
its experience replay removes the lead and more: replay is worth 0.2698 (0.2177 to 0.3297)
in the tuned condition, larger than the 0.2048 lead it would have to explain, and with it
disabled the arms are not separable. The lead therefore belongs to REINFORCE as ACEGEN
ships it, including a hill-climbing buffer that A2C has no counterpart to, rather than to
the policy-gradient update the module contrasts with a learned baseline.

The reading the evidence does support is weaker and more general. Within a single arm the
eight shared configurations span 0.4016 for REINFORCE and 0.2476 for A2C, which is between
1.8 and 2.9 times the 0.14 the published table reports between the arms. A comparison made
at one setting of each is therefore sampling a space whose internal variation exceeds the
difference it reports, and the ordering it produces is not stable under an equal budget.
That is a statement about the comparison, not about either algorithm.

Our own parity is bounded in the same way. It holds over the four hyperparameters both
implementations expose, which is the largest set that can be matched identically, and
leaves A2C's six remaining hyperparameters at their shipped values. A protocol that tuned
each arm over its own full space might order them differently, and nothing here excludes
that.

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
in the literature [15]. Section 9.3 measures that effect for the four hyperparameters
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
total Top-10 AUC. Section 9.6 reports the opposite ordering on the quantity it measures:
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
Section 9.6 is the behaviour that family is known to produce, surfacing here only once the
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

Both limbs of that prediction are now measured. The pattern across the two tasks is in
Section 9.8: both A2C cells fall short of their published values, by -0.1337 on
Albuterol_similarity and -0.0569 on JNK3, and both REINFORCE cells contain theirs, by
+0.0103 and +0.0116. The second limb, the equivalence test at 0.07, is in Section 9.9 and
is not decisive in either direction, because the interval on the tuned difference contains
the margin, zero and the published value alike.

<!-- WRITTEN 30 December, when CS lifted the hold in his own words and asked for every
unwritten section to be drafted for him to judge. The paragraph below claims only what the
two limbs measured, and it deliberately declines the stronger reading that the first limb
alone would allow, because the second limb is uninformative. -->

The first limb resolved toward the explanation that is not specific to the objective, and
it did so on both halves of the pair: A2C short on both objectives, REINFORCE inside its
interval on both. The second limb did not resolve at all. An equivalence test is only as
informative as the width of the interval it is applied to, and the tuned JNK3 interval is
the widest in this study, so that limb distinguishes nothing and no weight is placed on it.

The prediction therefore settles the class and not the cause, which is the limit Section
10.1 also reaches from the other direction. We record it this way rather than as a
confirmation because only one of the two declared limbs returned a usable answer, and a
prediction half of which could not be evaluated is weaker evidence than one that resolved
whole. Naming the mechanism inside the surviving class is future work, and Section 11
states what it would require.

## 11. Limitations

<!-- Specific, not generic: failure mode 4. Each item below is a limitation this study's
own design or outcome establishes. Items needing CS's judgement are marked. -->

1. The comparison establishes parity over the four hyperparameters the two
   implementations share, not over the full space each exposes. Six of A2C's
   hyperparameters have no counterpart in REINFORCE's implementation and remained at
   their shipped values.
2. The two algorithms differ as shipped by more than a learned baseline: at least six
   differences separate them, including REINFORCE's experience replay, for which A2C's
   implementation has no branch at all. No tuning-parity experiment can therefore
   attribute the published difference to the baseline alone. Section 9.4 measures the
   replay confound rather than leaving it unquantified, and the value there is smaller
   than the published difference of 0.14. Reading the
   released code against the commit we ran found one further difference, in REINFORCE and
   not in A2C: the replay buffer's ranking priority is the reward tensor at the
   publication-era release and its per-molecule maximum here. That reduction is forced and
   not chosen, because the earlier form raises inside the sampler on the first write under
   the library versions this study pins, so no run of this arm could have been produced
   any other way and the reported difference cannot be attributed to a change made to the
   source implementation after the published numbers appeared. Whether the earlier form
   functioned under the 2024 versions that produced those numbers is not established.
   `docs/experimental_design.md` sections 12.10 and 12.11 record both comparisons.
3. One of the two published cells did not reproduce and the reason is not established.
   The candidates are bounded and listed in Section 10.1. One of the four is eliminated:
   `a2c.py` differs from the publication-era release in two places that are compatibility
   with a newer version of its reinforcement-learning library, with a byte-identical
   configuration file, so the A2C objective, advantage estimator and shipped defaults we
   ran are the published ones. Of the three that remain, two concern software versions the
   published work does not state and which cannot be installed under the source
   repository's own lock file. The third, the hardware, is testable on the cluster and was
   deliberately not tested, because Section 7 fixes the device for every condition of an
   objective or none while the shortfall falls on one arm; that is a choice, not an
   impossibility.
4. Eight configurations over four dimensions is a thin search. The sweep selects a
   configuration under an equal budget; it is not an ablation, because every
   configuration varies all four hyperparameters at once. No statement that any single
   one caused the variation in Sections 9.3 and 9.10 follows from this design.
5. Top-10 AUC at a fixed budget measures how quickly a high-scoring set is reached. The
   pilot run was still improving at the cutoff, so this study compares speed under a
   budget rather than converged performance. Section 9.12 measures what that contributes: most of
   the reported difference under matched tuning on Albuterol_similarity is accumulated
   before both arms reach the top of the range.
   The same check makes the shipped-settings difference larger on both objectives.
6. The behavioural comparison in Sections 9.6 and 9.11 is an observation, not a test. No
   significance test is applied, several standard deviations are of the same order as
   their means, and the measures are not independent. They also disagree across the two
   objectives. Overlap and internal diversity order the same way on both: the arms agree
   with each other less than seeds of either arm agree among themselves, and A2C is the
   more varied arm. The scaffold count does not, REINFORCE producing fewer distinct
   scaffolds than A2C on Albuterol_similarity and slightly more on JNK3. The claim
   therefore rests on the two measures that agree on both objectives, and the scaffold
   count is reported as a task-dependent observation rather than a property of either
   algorithm.
7. The two tasks belong to different families, one similarity-based and one
   target-based, so the size of any difference is confounded with the type of task. This
   was a deliberate choice of a contrasting pair and is not corrected by the design.
8. Each task ran on one machine and the two tasks on different machines, for the reason
   in Section 7.6. Within a task both algorithms ran on identical hardware, so no
   comparison between the arms is confounded by the machine, but a difference between the
   two tasks cannot be separated from the difference in machine. Software versions were
   identical on both. Nothing here separates an effect of the algorithms from an effect
   of the environment common to both.
9. Wall clock for ten of the 76 Albuterol_similarity runs is anomalous by a factor of
   about 20 relative to the same configurations elsewhere, and the cause is not
   established. Those runs are excluded from timing claims but their scores are retained,
   because they agree with the same configurations at other seeds.
10. The equivalence claim of Section 2 is not supported on JNK3. Between the shipped and
   the tuned condition the difference moved by 0.0239, from -0.0785 to -0.0546, while the
   width of its interval grew 5.2-fold, from 0.0467 to 0.2428. The tuned half-width is 1.7
   times the declared margin, so no position of the difference, zero included, could have
   satisfied the test in this condition, and the difference measured at the shipped
   settings is neither removed nor shown to persist. The five tuned
   REINFORCE runs have a standard deviation of 0.1539, the largest of any cell reported
   here, so the interval on the tuned difference spans -0.1736 to +0.0692 and contains
   the declared margin, zero and the published difference alike. Five seeds do not
   separate those readings. The configuration was selected on two tuning seeds, as the
   protocol fixes, so the instability is a property of the selection under this protocol
   and not of a choice made after seeing these runs. This is the second drawback Patterson
   et al. identify in two-stage tuning: the procedure is unbiased for the configuration it
   selects, but it carries no account of the uncertainty in the selection itself, so a
   configuration chosen on few seeds may not be the one that performs best on others [18].
   Henderson et al. report the corresponding effect at this sample size directly: ten runs
   of one configuration, split into two groups of five, gave distributions that differed
   significantly from each other [13]. Narrowing the interval would need more seeds in that
   cell, which is the measurement this study does not have.
11. The intervals themselves are approximate at this sample size. A percentile bootstrap
   over five values can only place its endpoints at the observed values, so it cannot
   extend beyond the range of the five runs, and Patterson et al. show that common interval
   methods under-cover when the distribution of run performance is skewed or has a long
   tail [18]. Every interval reported here should therefore be read as a summary of the
   spread of five runs rather than as a calibrated 95 per cent statement, and the
   equivalence verdict of Section 9.9, which turns on whether an interval lies inside a
   margin, inherits that approximation.
12. No calibration baseline is reported. Every comparison here is between the two arms or
   against the published values, and no run establishes what Top-10 AUC an untrained or
   randomly initialised generator reaches on either objective, so a reader cannot place the
   absolute values on a scale of their own. Patterson et al. argue for such baselines for
   that reason [18]. The pretrained prior that every run starts from would be the natural
   one, and scoring it without training would be a further run, which the compute closure
   recorded in `docs/run_completeness_audit.md` does not admit. The comparisons reported are
   unaffected, because all of them are between conditions that share that prior.
13. Four of the 72 JNK3 runs failed when a scoring server they did not own was closed
   under them, as Section 7.7 describes, and two further runs that completed had shared a
   server with each other. No score is affected, for the reason given there, but the wall
   clock of a run that shared a server is not interpretable and is excluded from timing
   claims.

## 12. Conclusion

<!-- WRITTEN 30 December, after the Discussion. Nothing here is new: every number appears
earlier with a run_id, and every claim is one Sections 9 and 10 already make. Shape follows
the brief and Janan's own: the design, the headline number, its attribution, then future
work. -->

We audited the comparison between REINFORCE and A2C that ACEGEN reports on the MolOpt
benchmark, by running both arms at their shipped settings and again under a tuning budget
matched over the four hyperparameters the two implementations share, on two objectives
chosen so that one carries the largest published difference between them and the other
carries none. Every condition used five seeds, every comparison carries a stratified
bootstrap interval, and all 148 runs are logged.

The published advantage did not reproduce. A2C fell short of its published value on both
objectives, by 0.1337 on Albuterol_similarity and 0.0569 on JNK3, while REINFORCE contained
its published value on both, so at the shipped settings the Albuterol_similarity difference
was -0.0039 (-0.0384 to +0.0354) rather than the published 0.14. Matched tuning did not
narrow a gap but reversed one: REINFORCE led by 0.2048 (0.1526 to 0.2548). On the JNK3
control, tuning moved the arms by 0.0044 and the equivalence test at the pre-declared margin
of 0.07 was not satisfied, because the interval widened rather than because the difference
moved.

We attribute the reversal to a component and not to the algorithm. Removing REINFORCE's
experience replay is worth 0.2698 (0.2177 to 0.3297) in the tuned condition, more than the
lead it would have to explain, and without it the arms are not separable. The more general
finding is that within one arm the eight shared configurations span 0.4016 and 0.2476, which
is between 1.8 and 2.9 times the difference the published table reports between the arms, so
a single-setting comparison on this benchmark is not stable under an equal budget.

What we do not establish is why A2C fell short, and the pre-registered control narrowed that
to a class rather than a cause. Identifying it would need the commit behind the published
table, which the source paper does not give. The protocol matches the four hyperparameters
both implementations expose and leaves A2C's remaining six at their shipped values, so
tuning each arm over its own full space, and widening the pair of objectives beyond two,
are the natural next steps.

## 13. Code and data availability

The code, configuration files, raw results and logs for every run reported here are at
https://github.com/CarlSabbagh/bioe70077-coursework. The commit matching this submission
is TO BE FILLED AT SUBMISSION, and should be a tag rather than a branch head.

The supplementary folder `Carl_Sabbagh_supplementary.zip` contains `README.md`, `src/`
with our own code, `configs/` with one configuration file for every experiment reported,
`scripts/` with everything used to run experiments and generate figures, `results/raw/`
with the raw results and full logs of every run, `figures/` with the figures as they
appear in this paper, `requirements.txt` with exact package versions, and a note of
licence and attribution for reused material. It also contains
`docs/run_completeness_audit.md`, which enumerates the full cross product of objective,
algorithm and condition and gives for every empty cell the reason it is empty, so that the
completeness of the reported run set can be checked rather than taken on trust.

ACEGEN is not redistributed in the supplementary folder. It is obtained from
https://github.com/Acellera/acegen-open at the commit given in Section 7.1 and is used
under the MIT licence.

## 14. Acknowledgements

<!-- The full AI disclosure the brief requires is maintained in AI_USE.md in the
repository as the work proceeds, with tool name and version, publisher, URL and purpose
for every tool, agent, plugin, connector and server used. The paragraph below is the
paper's summary of it and must be reconciled with that file before submission. -->

Generative artificial intelligence was used throughout this work and is disclosed in
full in `AI_USE.md` in the accompanying repository, which records for each tool its name
and version, its publisher, its URL, and the part of the work it contributed to. In
summary, Claude (Anthropic) was used to draft and revise the text of this paper, to
write the experimental harness, the configuration generator and the analysis scripts
under my direction, and to compute the summary statistics and confidence intervals
reported here from my own logged runs.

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
https://github.com/Acellera/acegen-open. Commit
`1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`, the version from which every run reported
here was built.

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
Systems*, vol. 35, 2022, pp. 21342-21357. doi: 10.52202/068431-1551. arXiv:2206.12411.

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
doi: 10.1609/aaai.v32i1.11694. arXiv:1709.06560.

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
doi:10.1093/biostatistics/kxx069. Cited here only for the general statement that most
candidates entering clinical development do not reach approval. No figure from this paper
is quoted, because Tables 1 and 2 of the original article were corrected after
publication; see [20].

[20] C. H. Wong, K. W. Siah and A. W. Lo, "Corrigendum: Estimation of clinical trial
success rates and related parameters," *Biostatistics*, vol. 20, no. 2, p. 366, 2019
(advance access 14 November 2018). doi:10.1093/biostatistics/kxy072.
