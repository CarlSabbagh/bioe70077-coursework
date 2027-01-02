# EXPERIMENTAL DESIGN

WRITE THIS BEFORE THE MAIN EXPERIMENTS. The support site's Stage 3 lists "the
experimental design written down before the major experiments" as a done-when item,
and Criterion 3 is where it is marked. Filling it in afterwards defeats the point.

Status: SETTLED 15 December 2026, before any main run. Sections that remain MISSING
are measurements not yet taken, named with the run that will supply them.

---

## 1. The coursework task

We test whether the Top-10 AUC advantage that ACEGEN reports for A2C over REINFORCE
survives equal hyperparameter tuning effort, by tuning both algorithms under identical
budgets on two contrasting MolOpt tasks and measuring whether the Albuterol_similarity
gap falls to 0.07 or less while the JNK3 gap stays inside 0.07 of zero.

## 2. The hypothesis

Named quantity, threshold, matching condition. THIS SECTION IS THE SINGLE SOURCE.
CLAUDE.md points here instead of restating it, and the paper cites this section.
Change it here or not at all.

Under matched tuning budgets, the Top-10 AUC gap between A2C and REINFORCE on
Albuterol_similarity narrows by at least half relative to the published 0.14, that is
to 0.07 or less, while the gap on JNK3 stays within 0.07 of zero.

### 2.1 Why the JNK3 band is 0.07 and not 0.03

The band must exceed the resolution of the instrument, or it reports noise. From the
published JNK3 figures, REINFORCE 0.75 +- 0.03 and A2C 0.74 +- 0.06 at five runs each,
the standard error of the gap is

    SE_gap = sqrt( (0.06^2 + 0.03^2) / 5 ) = sqrt( 0.0045 / 5 ) = 0.030

and the half-width of a 95 per cent interval on the gap is

    t(0.975, 8) * SE_gap = 2.306 * 0.030 = 0.069,  rounded to 0.07.

The dispersion used above is a standard deviation. Table 1's own caption states only
that each algorithm was run five times and the results were averaged; the convention is
fixed by Table 6's caption in the same paper, "the average value and standard deviation
is reported". This matters: were the published figures standard errors instead, the
implied standard deviations would be larger by sqrt(5) and the half-width would be 0.154
rather than 0.069, so the band would have to be wider again. The reading is recorded
here so that the arithmetic can be checked rather than trusted.

A band of 0.03 is narrower than that half-width, so it could not be met at five seeds
even if the true gap were exactly zero. The band is therefore set to 0.07, derived
from the PUBLISHED standard deviations, fixed before any JNK3 run, and never revised
from our own measured spread. Setting it from our own spread would be circular: a
noisier experiment would widen its own band and guarantee a pass.

### 2.2 How the control claim is tested

"Stays within 0.07 of zero" is an equivalence claim. An interval that contains zero is
absence of evidence, not evidence of absence. The JNK3 claim is therefore tested as an
equivalence test at a declared margin of 0.07: the claim holds when the whole 95 per
cent interval on the gap lies inside -0.07 to +0.07. The stratified bootstrap interval
is reported alongside it.

### 2.3 The premise of the hypothesis did not reproduce

Added 16 December 2026, after the Albuterol default condition and before any JNK3 run.
The hypothesis in section 2 above is NOT revised. It stands as written, with the
threshold it was given before any main run. This subsection records that its premise
failed and states what is claimed instead, so that the two are never confused.

The hypothesis is conditional on the published Albuterol gap of 0.14 being present in
our runs. It is not. At ACEGEN's own shipped settings, over five seeds each, the gap is

    A2C minus REINFORCE = -0.0039,  95% CI -0.0389 to +0.0352

because our REINFORCE reproduces the published cell and our A2C does not. Under the
match rule in docs/reproduction_target.md, our REINFORCE mean of 0.6903 (95% CI 0.6629
to 0.7133) contains the published 0.68 and that cell is reproduced, while our A2C mean of
0.6863 (95% CI 0.6616 to 0.7162) sits 0.1337 below the published 0.82 and that cell is
not. The shortfall is systematic rather than incidental: the seed-900 pilot gave 0.6814.

The hypothesis therefore cannot be evaluated as written. There is no published-sized gap
on which "narrows by at least half" has a meaning. The threshold is deliberately not
restated to fit the data, because a threshold chosen after the data is not falsifiable
and its satisfaction would carry no information.

What the Albuterol runs do establish is reported in the Results without interpretation
and discussed as a POST HOC finding, labelled as post hoc wherever it appears. Equal
tuning over the four shared parameters raised REINFORCE by 0.2285 (95% CI 0.2016 to
0.2581) and A2C by 0.0276 (95% CI -0.0291 to 0.0829), so after matched tuning REINFORCE
leads A2C by 0.2048 (95% CI 0.1526 to 0.2559) on this task. That is consistent with the
study's motivation, that published comparisons at unmatched settings are sensitive to the
settings, but it is not a confirmation of the hypothesis above and must not be written as
one.

The A2C shortfall is not attributable to anything we changed. The one deliberate
departure from ACEGEN's A2C training loop, our prefetching fix, was tested as condition
`diag_prefetch` under the reading fixed in section 12.4 before those runs: restoring
ACEGEN's prefetching moved the mean to 0.7155 (95% CI 0.6703 to 0.7606), a change of
+0.0291 (95% CI -0.0236 to +0.0816) that does not exclude zero and that accounts for
about a fifth of the shortfall at its point estimate. With ACEGEN's own loop restored,
A2C minus REINFORCE is +0.0252 (95% CI -0.0258 to +0.0767), still far from the published
+0.14. The shortfall is therefore reported as not explained by anything testable on this
hardware, with the remaining candidates named in section 12.5.

### 2.4 What JNK3 is expected to show, declared before any JNK3 run

Added 16 December 2026. No JNK3 run of any condition has been executed at the time of
writing: JNK3 requires the HPC, and HPC access is pending an Imperial Unified Access VPN
request. This subsection is therefore a prediction, not a report, and it is committed with
a timestamp so that it cannot be written after the fact.

JNK3 was selected as a control, because the published A2C minus REINFORCE gap there is
-0.01 and a gap opened by matched tuning would indicate that the protocol manufactures
differences. The failed A2C reproduction on Albuterol gives it a second and more
informative role. The two surviving explanations of that shortfall make opposite
predictions on JNK3, so the control run distinguishes them at no extra compute.

1. If the shortfall is specific to Albuterol_similarity or to its scoring function, then
   our JNK3 A2C mean at default settings should contain the published 0.74 under the same
   match rule, and the JNK3 equivalence test at the declared margin of 0.07 should pass.
2. If the shortfall is environmental, that is the hardware, the library and MolScore
   versions, or the unidentified ACEGEN commit behind the published numbers, then it
   should appear on JNK3 as well, and our JNK3 A2C mean should fall short of 0.74 by a
   comparable amount while our JNK3 REINFORCE mean contains the published 0.75.

An outcome in which both A2C cells fall short and both REINFORCE cells reproduce is
evidence for the second explanation and against the first, and the reverse pattern is
evidence for the first. An outcome in which the JNK3 REINFORCE cell also fails to
reproduce would place the whole comparison on this hardware in question, and would be
reported as such.

Limitation, stated with the prediction rather than after it: this test is contingent on
HPC access that is not yet granted, so if the VPN request does not clear in time, section
2.4 is a pre-registered test that was not executed, and the A2C shortfall remains
explained by neither candidate. In that case the Albuterol half of the study stands on
its own and the absence of the control is reported as a limitation, not absorbed.

## 3. Motivation: the documented limitation


Criterion 1's top band needs a limitation documented in the literature or shown in own
results. Candidates:

- Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph, Madry. "Implementation Matters
  in Deep RL: A Case Study on PPO and TRPO". ICLR 2020.
  Code-level optimizations, not the algorithmic claim, drive PPO's reported advantage
  over TRPO. The same argument, one domain over.
- Agarwal et al. 2021 (rliable). Point-estimate comparison in the few-run regime is
  unreliable. ACEGEN compares point-estimate totals over 5 seeds.
- ACEGEN's own Table 1. A2C leads by 0.60 in the 23-task total while being level or
  behind on bioactivity tasks. The advantage concentrates in similarity and
  rediscovery tasks, which the paper does not discuss.

## 4. Independent variable, dependent variable, control

- Independent variables, two factors crossed:
    (a) algorithm: REINFORCE or A2C, both as implemented in ACEGEN;
    (b) tuning condition: ACEGEN's shipped defaults, or tuned under the matched
        protocol of section 6.
- Dependent variable: Top-10 AUC over a budget of 10,000 generated molecules, as
  defined by MolOpt and reported in ACEGEN Table 1.
- Control condition: the default condition, which is ACEGEN as shipped and is also the
  reproduction of the published numbers (see docs/reproduction_target.md).
- Control task: JNK3, where the published A2C minus REINFORCE gap is -0.01, so no gap
  exists for tuning to close. If matched tuning opens a gap there, the protocol
  manufactures differences and that is reported as a finding against the method, not
  hidden.
- Held constant across every condition: the pretrained GRU prior, the vocabulary, the
  oracle budget of 10,000 molecules, the metric, the number of seeds, the scoring
  task definitions, and the software versions recorded per run.

## 5. Conditions


| Algorithm | Task | Condition | Seeds | Runs |
|---|---|---|---|---|
| REINFORCE | Albuterol_similarity | default | 5 | 5 |
| REINFORCE | Albuterol_similarity | tuned | 5 | 5 |
| A2C | Albuterol_similarity | default | 5 | 5 |
| A2C | Albuterol_similarity | tuned | 5 | 5 |
| REINFORCE | JNK3 | default | 5 | 5 |
| REINFORCE | JNK3 | tuned | 5 | 5 |
| A2C | JNK3 | default | 5 | 5 |
| A2C | JNK3 | tuned | 5 | 5 |

Main experiment total: 40 runs. Plus tuning trials. Plus baseline reproduction.
The default rows ARE the baseline reproduction; they are not run twice.

Declared ablation, outside the headline comparison:

| Algorithm | Task | Condition | Seeds | Runs |
|---|---|---|---|---|
| REINFORCE | Albuterol_similarity | default, experience_replay False | 5 | 5 |

Its purpose is section 12.1. It never enters the headline table and does not alter the
matched budgets of the eight main conditions.

Declared diagnostic and checks, added 16 December 2026, all outside the headline
comparison and none of them altering the matched budgets above:

| Algorithm | Task | Condition | Seeds | Runs | Purpose |
|---|---|---|---|---|---|
| A2C | Albuterol_similarity | diag_prefetch | 5 | 5 | section 12.4 |
| REINFORCE | Albuterol_similarity | repeat_check | 901, twice | 2 | section 12.4 |
| A2C | Albuterol_similarity | repeat_check, prefetch off | 901, twice | 2 | section 12.4 |
| A2C | Albuterol_similarity | repeat_check, prefetch on | 901, twice | 2 | section 12.4 |

`diag_prefetch` was added after the default condition and is declared in section 12.4
with the reading of its outcome fixed before it was run. The `repeat_check` pairs are a
repeatability check, not a comparison, and seed 901 lies outside every seed reserved for
a reported, tuning or pilot run. None of these eleven runs appears in any score table.

## 6. The matched tuning protocol

Every condition gets identical:
- trial count:                      8 configurations
- number of hyperparameters tuned:  4
- per-trial budget:                 10,000 molecules, 2 seeds per trial (201, 202),
                                    selection on the mean of the two
- sampler and sampler seed:         stratified random search (a Latin hypercube) over
                                    the declared ranges, drawn once with sampler seed 7,
                                    and the SAME 8 configurations applied to both
                                    algorithms

Shared tuning space, the only four keys present in BOTH shipped configs:

| Key | Range | REINFORCE default | A2C default |
|---|---|---|---|
| lr | log-uniform 1e-5 to 1e-3 | 1e-4 | 1e-4 |
| eps | log-uniform 1e-8 to 1e-6 | 1e-8 | 1e-6 |
| weight_decay | 0 or log-uniform 1e-7 to 1e-4 | 0 | 0 |
| num_envs | {16, 32, 64, 128} | 128 | 16 |

APPROVED by CS, 15 December 2026, before any sweep.

Reporting requirement that comes with this choice: the sweep must report the spread of
Top-10 AUC across the eight configurations for each arm, and which parameter the
variation tracks. Of the four, only lr and num_envs are expected to move the score;
eps is Adam's numerical stabiliser and weight_decay is 0 in both shipped configs, so
either may turn out inert on this benchmark. If they are inert, that is a reported
finding about the benchmark rather than a hole in the protocol, and it is evidence the
reader needs in order to judge why the gap did or did not close.

Wording agreed for the paper's Experimental Design, to be confirmed at drafting:

  "We tuned the four hyperparameters present in both shipped configurations: learning
  rate, Adam epsilon, weight decay and the number of parallel environments. This set is
  not chosen but forced: no other parameter appears in both implementations, so no
  larger set can be matched across arms. A2C's remaining parameters, including the
  entropy and KL coefficients and the GAE discount parameters, were left at their
  shipped values, since tuning them would give A2C ten adjustable parameters against
  REINFORCE's four and break the parity the comparison depends on."

And for the Limitations:

  "The comparison establishes parity of tuning effort over the parameters the two
  implementations share, not over the full parameter space each exposes; an A2C
  configuration tuned over its own parameters as well might narrow or widen the gap we
  report."

The rejected alternative is recorded here and NOT in the paper, which states the
decision and its reason once: a symmetric six against six, adding REINFORCE's
replay_buffer_size and replay_batch_size against A2C's entropy_coef and kl_coef. It was
rejected because eight configurations spread over six dimensions searches each dimension
more thinly than over four, which confounds the comparison with search density, and
because it gives up the stronger property that the same eight configurations are applied
to both arms.

Per-algorithm additions: NONE. A2C's own parameters (entropy_coef, kl_coef, gamma,
lmbda, critic_coef, max_grad_norm) stay at their shipped values. Tuning them would
give A2C ten adjustable parameters against REINFORCE's four and break the requirement
that the number of hyperparameters tuned is identical. This is a deliberate choice,
and its consequence is stated as a limitation: the experiment tests parity over the
parameters the two implementations share, not over every parameter each exposes.

Why stratified rather than plain random search. With eight points in four dimensions a
plain random draw can leave a whole decade of the learning rate unvisited, and a flat
result then says nothing about the parameter: the search, not the algorithm, produced
the flatness. Stratifying puts one point in each of the eight bands of lr and of eps,
four zeros and four stratified values in weight_decay, and each of the four num_envs
values twice, then pairs the strata at random. The draw is still made once from sampler
seed 7 and is still identical for both algorithms, so nothing about the matching
changes. The realised draw is committed at configs/tuning/draw_seed7.yaml and is read,
never redrawn.

Derived setting, declared because it is a change ACEGEN's config does not make for us.
ACEGEN ships A2C with mini_batch_size equal to num_envs, so each collected batch
produces exactly one update. mini_batch_size is not in the shared tuning space, so it is
DERIVED rather than tuned: it tracks num_envs in every A2C config, which keeps the
shipped one-update-per-batch structure at every num_envs. Leaving it at 16 while
num_envs rose to 128 would silently turn one update per batch into eight, which is a
second change riding on the first, and a fair comparison changes one thing.

How the configs exist. All 91 are generated by scripts/make_configs.py from the protocol
in this section and committed: 64 tuning runs, 20 default runs, 5 ablation runs and 2
JNK3 timing pilots. scripts/run_sweep.py hands each to src/mine/run_experiment.py, so a
run this harness starts is logged exactly like one started by hand, and a run already in
the index is skipped rather than repeated. scripts/select_tuned_config.py applies the
selection rule above to the logged trials and writes the five tuned configs for the
winning configuration; it refuses to choose while any trial is missing, because a winner
drawn from a partial sweep is a winner drawn under an unequal budget.

Tuning seeds 201 and 202 are DISJOINT from the five reported seeds 101 to 105.
Selecting a configuration on the same seeds that are then reported would be a
selection confound and would cost nothing to avoid.

Tuning is performed per task. A configuration selected on Albuterol_similarity is not
carried over to JNK3.

Tuning runs: 2 algorithms x 2 tasks x 8 trials x 2 seeds = 64 runs.

If any of these cannot be matched, record the difference here and report it in the
paper. Section 7 of the brief permits a reported difference, never a hidden one.

## 7. Evaluation protocol


- Metric: Top-10 AUC. Settled: the paper's Table 1 caption states Top 10. The
  repository README calls it Top-100; where the two disagree the paper governs.
  Published figures quoted in this study are therefore Top-10 AUC.
- Budget: 10,000 generated molecules, MolOpt's oracle budget.
- Uncertainty: stratified bootstrap confidence intervals PER TASK, via rliable.
- NOT aggregating the two tasks into an IQM. Reason: IQM is built for large task
  suites; two tasks by five seeds is ten runs and the IQM of ten discards four.
  State this reason in the paper.

## 8. Compute estimate

Measured wall clock, Albuterol_similarity, 10,000 molecules, Apple M4 CPU, seed 900,
logged pilots of 14 and 15 December:

| Arm | Wall clock | Rate |
|---|---|---|
| REINFORCE | 175 s | about 61 molecules/s |
| A2C | 822 s | about 12 molecules/s |

A2C is 4.7 times slower for the same 10,000 molecules because ACEGEN ships it at 16
molecules per batch against REINFORCE's 128. An equal molecule budget is therefore NOT
an equal wall clock, and that is stated in the paper rather than smoothed over.

Albuterol_similarity, on the local machine:

| Block | Runs | Estimate |
|---|---|---|
| Main, REINFORCE default + tuned | 10 | 0.5 h |
| Main, A2C default + tuned | 10 | 2.3 h |
| Tuning, REINFORCE, 8 trials x 2 seeds | 16 | 0.8 h |
| Tuning, A2C, 8 trials x 2 seeds | 16 | 3.7 h |
| Declared ablation, replay off | 5 | 0.25 h |
| Albuterol total | 57 | about 7.5 h |

JNK3:
- Measured wall clock for one run: MISSING. Supplied by one timed REINFORCE run and
  one timed A2C run on the HPC, logged as condition=pilot, before the JNK3 block is
  scheduled. JNK3 adds oracle scoring time that Albuterol does not, so the Albuterol
  rates must not be assumed to transfer.
- JNK3 runs required: 20 main + 32 tuning = 52.
- JNK3 total estimated hours: MISSING until the two timing runs exist.

Total runs across the study: 57 on Albuterol plus 52 on JNK3 plus the JNK3 timing
runs, giving 111 logged runs.

**Measured, 16 December 2026, now that the Albuterol side is complete.** The estimates
above are superseded for Albuterol by the wall clock actually recorded for the 64 logged
runs, every value taken from results/run_index.csv:

| Block | Runs | Median per run | Total |
|---|---|---|---|
| REINFORCE default | 5 | 158.1 s | 0.22 h |
| A2C default | 5 | 855.4 s | 1.17 h |
| REINFORCE tuning, 8 trials x 2 seeds | 16 | 274.7 s | 1.45 h |
| A2C tuning, 8 trials x 2 seeds | 16 | 597.6 s | 2.90 h |
| REINFORCE ablation, replay off | 5 | 125.6 s | 0.18 h |
| A2C diagnostic, prefetching on | 5 | 829.5 s | 1.15 h |
| Pilots, seed 900 | 2 | - | 0.28 h |
| Subtotal, excluding the tuned block | 54 | - | 7.34 h |
| REINFORCE tuned | 5 | 5740.8 s | 6.63 h |
| A2C tuned | 5 | 513.5 s | 7.38 h |
| Albuterol total as logged | 64 | - | 21.35 h |

The estimate of about 7.5 h was accurate for everything except the tuned block: 54 of the
64 runs took 7.34 h in total, against 7.5 h predicted for a comparable 57.

**The tuned block's wall clock is anomalous and is excluded from every timing claim.**
Configuration t07 took 290.2 s and 289.4 s per run in the REINFORCE tuning sweep and a
median of 5740.8 s per run in the tuned block at identical settings, a factor of about 20.
Within the tuned block, reinforce_albuterol_tuned_s105 took 1034.5 s against 5293.9 to
5962.9 s for its four siblings, and a2c_albuterol_tuned_s104 and _s105 took 15198.7 s and
9821.6 s against 508.7 to 513.5 s for the other three. The scores in that block agree with
the same configurations at the tuning seeds, so the computation itself appears unaffected.
Machine sleep is ruled out, because run_experiment.py wraps every run in `caffeinate -i`;
thermal throttling and contention from other work on the machine remain, and which of
those applied is not established. The cause is recorded as unknown rather than guessed,
and the paper reports per-run wall clock from the default, tuning, ablation and diagnostic
blocks only. One further case in the tuning sweep is excluded on the same grounds:
reinforce_albuterol_tune_t05 took 1083.0 s at seed 201 and 158.9 s at seed 202 on
identical settings.

Six `repeat_check` runs are additional to the 111: four at the shipped settings and two
more for the negative control, about 1 h in total on the same machine.

Scaled-down fallback, if the JNK3 timing shows the block does not fit:
1. First reduce the tuning trial count from 8 to 4, applied identically to both
   algorithms and both tasks. This halves 64 tuning runs to 32 and changes nothing
   about the comparison's fairness, because the trial count stays matched.
2. If that is not enough, reduce seeds from 5 to 3 on JNK3 ONLY, applied to all four
   JNK3 cells alike, and report JNK3 as a reduced-scale result with interval estimates
   still given. Criterion 3's 70 per cent band accepts "five or more seeds OR interval
   estimates".
3. The oracle budget of 10,000 molecules is never reduced, because it defines the
   published metric and a reduced budget would break the reproduction.
4. Never mix budgets inside one table.

## 9. Second layer: behavioural comparison

At matched score, do the methods find the same molecules or different ones? All of
these are computed from the molecules already saved under results/raw, so they add no
runs.

Metrics, per task, per condition, computed on the molecules that determine the score:
1. Top-10 overlap between arms: the size of the intersection of the two arms' top-10
   molecule sets, by canonical SMILES, as a Jaccard index, pooled across seeds.
2. Top-100 overlap, the same measure on the top 100, which is less sensitive to a
   single lucky molecule.
3. Scaffold count: the number of distinct Bemis-Murcko scaffolds among the top 100.
4. Internal diversity: the mean pairwise Tanimoto distance on ECFP4 fingerprints
   within the top 100.
5. Unique-generation rate across the run, reported per quarter of the budget. The
   pilot showed unrepeated new molecules falling from 100 per cent in the first
   quarter to 78 per cent in the last, so the trajectory matters, not only the total.

Reported with uncertainty across seeds, like every other quantity in the paper.

Comparison with the published behavioural evidence, which Criterion 4 asks for: ACEGEN's
Table 2 reports a "Unique" column, the proportion of unique molecules generated, summed
over the 23 MolOpt tasks, at 22.28 +- 0.10 for REINFORCE against 18.38 +- 0.50 for A2C,
with PPO at 9.47 +- 0.33. So the published results already show REINFORCE generating more
unique molecules than A2C while scoring 0.60 lower in total Top-10 AUC. Our per-task
behavioural metrics are set against that, and the pilot's falling unique-generation rate
is consistent with it.

## 10. What would falsify the hypothesis

The hypothesis has two halves and each is refutable on its own.

Albuterol half, "the gap narrows to 0.07 or less". FALSIFIED if, after matched tuning,
the 95 per cent interval on the A2C minus REINFORCE gap lies entirely above 0.07.
NOT falsified, and not confirmed either, if the interval straddles 0.07; that outcome
is reported as inconclusive at five seeds, with the interval given.

JNK3 half, "the gap stays within 0.07 of zero". FALSIFIED if the 95 per cent interval
on the tuned JNK3 gap is not contained in -0.07 to +0.07. A gap that opens on the
control task after matched tuning is evidence that the tuning protocol manufactures
differences, and it is reported as such even though it damages the study's own premise.

Additional outcomes that count against the study rather than for it, and will be
reported:
- the default condition fails to reproduce the published cells under the rule in
  docs/reproduction_target.md, and no declared difference accounts for it;
- tuning makes one or both arms worse than their shipped defaults, which would
  indicate the tuning budget is too small to be called tuning;
- the two arms' tuned configurations converge on the same values, which would make the
  tuning-parity question degenerate.

Noted 16 December 2026, after the Albuterol default condition. The first of those three
outcomes occurred: the A2C default cell does not reproduce and no declared difference
accounts for it. It is recorded in section 2.3, its candidate causes are bounded in
section 12.5, and the one candidate that could be tested on this hardware was tested and
eliminated in section 12.4. This list was written before any main run, so the outcome was
anticipated rather than accommodated, and the Albuterol half of the hypothesis is reported
as not evaluable rather than as falsified: a threshold relative to a gap that is absent
can be neither met nor missed.

## 11. Distinction from the brief's Section 11 example


The brief contains a policy-gradient sensitivity example: starting from PPO, sweeping
the clipping parameter against the paper's default. It states that an example
submitted unchanged with no independent question is marked as having no contribution.

This study differs: a cross-method tuning-parity question on a molecular benchmark,
not a single-parameter sweep on one method. SAY THIS IN THE INTRODUCTION. A marker
will see the resemblance before the difference.

## 12. Declared differences and recorded checks

### 12.1 Experience replay, declared and partly measured

ACEGEN's shipped REINFORCE uses experience replay (experience_replay True, buffer 100,
replay batch 10) and its shipped A2C has no replay at all. Both arms are run AS
SHIPPED, and the difference is declared here and in the Methodology.

What the replay is, verified from scripts/reinforce/reinforce.py: the store is written
by a maximum-value writer with priority equal to the molecule's reward, so it holds
the 100 highest-scoring distinct molecules seen so far, not the most recent ones, and
the sampler draws from it with probability proportional to score. Ten replayed
molecules are added to each update's 128 fresh ones and the losses are averaged. No
importance-ratio correction is applied. In effect each update is partly a weighted
maximum-likelihood step towards the best molecules found so far.

Why it is not matched:
- Turning it off for REINFORCE is one configuration line, but the REINFORCE arm would
  then no longer be ACEGEN's published REINFORCE, and the reproduction of the
  published value is Criterion 3's mandatory item.
- Turning it on for A2C is not a configuration change. scripts/a2c/a2c.py has no
  experience_replay branch and no such key, and its buffer is a mini-batch shuffler
  over the current batch of 16. Adding replay would require new code and a decision on
  how replayed molecules receive advantages from the critic off-policy, which is a new
  algorithm rather than a setting, and CLAUDE.md forbids editing ACEGEN in place.

Instead of speculating about the size of the effect, it is measured once: the declared
ablation in section 5, REINFORCE at default settings with experience_replay False,
Albuterol_similarity, 5 seeds. It changes exactly one thing against default REINFORCE.
Direction to state plainly: replay favours REINFORCE, and REINFORCE still loses by
0.14 in the published table.

### 12.2 The arms differ by more than a learned baseline

Verified from the two shipped configs and scripts. A2C only: the critic, GAE with
gamma 0.999 and lmbda 0.99, an entropy bonus of 0.05, a KL penalty of 0.001 towards
the pretrained prior, gradient clipping at 0.5, and mini-batching. REINFORCE only:
experience replay, an undiscounted reward summed over the sequence, and no gradient
clipping.

Consequence, stated in the Methodology and in the Limitations: the published 0.14 gap
cannot be attributed to the learned state-dependent baseline alone, and neither can
any narrowing of it that this study measures. The study tests whether the gap survives
equal tuning, not what causes the gap.

### 12.3 PPO is excluded, and the PPO versus PPOD check CLAUDE.md asks for

Checked in scripts/ppo/config_denovo.yaml. The flag reads, verbatim:

    experience_replay: True # If True, the algorithm is PPO+D

with replay_batch_size 24 and replay_buffer_size 100. Running the shipped PPO
configuration therefore corresponds to the published PPOD row, not the PPO row. Which
configuration produced the paper's PPO row is not established from the repository, so
any statement beyond this is an inference and is labelled as one.

Also recorded: the shipped ppo_clip is 0.5, where Lecture 9 Section 2.2 gives 0.2 as
the PPO paper's own example and the Stable-Baselines3 default.

PPO is excluded as a third arm for two reasons: its wall clock on this hardware has
never been measured, and a third arm would add roughly 20 main runs plus 32 matched
tuning runs; and the shipped configuration is labelled PPO+D by its own author, so the
arm would not compare against the published PPO row without a change that matches no
verified published configuration. The exclusion and both reasons are stated in the
paper.

### 12.4 Reproducibility fixes, both arms

1. ACEGEN's reinforce.py does not apply its configured seed at the commit used here, so
   a REINFORCE run could not be repeated exactly from its recorded seed. A wrapper in
   src/mine/ applies it without editing ACEGEN. Commit 489bc64 of 24 July 2025 removed the inline
   seeding and left an unused import, so it does not affect the 2024 published results, and it does not explain
   the A2C minus REINFORCE gap.
2. ACEGEN prepares A2C mini-batches in background threads, so same-seed A2C runs
   differed. With that disabled, repeats match exactly. Side effect that must be
   declared: ACEGEN's version trains twice on the very first batch and ours trains on
   it once.

Neither is reported as a score comparison. Repeatability is reported as a check: same
seed, same molecules.

**The second fix is now measured, not only declared (added 16 December 2026, after the
default condition).** The default A2C five-seed mean is 0.6863 (95% stratified bootstrap
interval 0.6616 to 0.7162) against the published 0.82, a shortfall of 0.1337 that is
systematic rather than noisy: the seed-900 pilot gave 0.6814. Item 2 above is the
leading candidate, because it is the one deliberate departure from ACEGEN's own A2C
training loop. Speculating about it would satisfy "considers alternative explanations";
measuring it is what "tests" them requires.

Condition `diag_prefetch` therefore runs A2C at default settings with ACEGEN's own
prefetching left on, five seeds, changing exactly that one thing back. It is a declared
diagnostic. It never enters the headline table, and it is not a second A2C arm.

Two properties of this condition must be stated wherever it is reported:

1. Its runs are **not repeatable from their seed**. Prefetching is the reason the seed
   does not fix the run, so a condition that restores prefetching cannot be repeatable.
   The seeds still label five independent runs, and the interval is still a bootstrap
   over those five, so the comparison with the default condition is sound. What is lost
   is the ability to reproduce one run exactly, and that loss is the thing being
   measured.
2. The budget is unchanged at 10,000 molecules, and every other setting equals default
   A2C, so the comparison changes one thing.

The outcome is read as follows, and the reading is fixed here, before the runs, so that
it cannot be chosen afterwards. If the diagnostic mean rises to within the published
interval, the shortfall is attributable to our fix and the paper says so. If it does
not move materially, our fix is eliminated as the explanation and the remaining
candidates are the hardware (CPU rather than GPU), the MolScore and library versions,
and the unidentified ACEGEN commit behind the 2024 numbers, none of which can be tested
on this machine. Either outcome is reportable; only the second leaves the shortfall
unexplained, and it would then be reported as unexplained.

**How repeatability is evidenced (added 16 December 2026).** The sentence above, that
repeatability is reported as a check rather than as a score comparison, was asserted and
not evidenced: the setup work that established it in December produced no run_id, and
under CLAUDE.md a number or a claim that does not trace to the index cannot be reported.
Condition `repeat_check` supplies the evidence. It is six runs at seed 901, outside every
other reserved seed, in three pairs, each pair being the same seed run twice under two
run_ids:

1. REINFORCE with the seeding fix, expected to produce identical molecules.
2. A2C with prefetching off, as every main run was made, expected to produce identical
   molecules.
3. A2C with ACEGEN's prefetching on, the negative control, expected to produce DIFFERENT
   molecules.

The third pair is what makes the first two informative. Without it, two identical runs
show only that this particular pair agreed; with it, the check shows that the comparison
is capable of detecting a difference and that it detects one exactly where the mechanism
predicts. The pairs are compared molecule by molecule, in generation order, by
scripts/check_repeatability.py, which reports the number of agreeing positions and the
position of the first difference. Scores are not compared: two runs at the same seed that
diverge are two draws from one distribution, so a score difference between them would be
chance and would evidence nothing. These six runs are a check and never appear in any
score table.

### 12.5 The A2C shortfall: what remains, and why none of it is testable here

Added 16 December 2026, after the `diag_prefetch` diagnostic closed section 12.4's
prefetching candidate. Our A2C default mean on Albuterol is 0.6863 (95% CI 0.6616 to
0.7162) against the published 0.82, a shortfall of 0.1337. Four candidates remain, and
each is named with the reason it cannot be settled on this machine, so that the paper
reports a bounded set rather than an open shrug.

1. Hardware. Every run here was trained on an Apple M4 CPU. ACEGEN uses a GPU where one
   is found and a CPU otherwise, so the arithmetic differs in precision and in the order
   of accumulation. We cannot test this without a GPU run at the same settings, and the
   HPC that would provide one is pending access.
2. Library versions. torch 2.11.0, torchrl 0.11.1, tensordict 0.11.0 and rdkit 2026.9.1
   are recorded for every run. The published numbers are from 2024 and their versions are
   not stated in the paper. Installing a 2024 stack is not possible under ACEGEN's own
   uv.lock at the commit we build from.
3. MolScore version. The Albuterol_similarity objective is scored by MolScore, whose
   version determines the reference molecule, the similarity measure and the threshold.
   A change there shifts every score on the task. The published work does not state the
   version used.
4. The ACEGEN commit behind the published numbers. We build from
   1d3fb4196252dc3ef9042ee73ac58c7c600a36b5. Which commit produced the 2024 table is not
   established, and the repository history shows the A2C and REINFORCE scripts have both
   changed since, so the published numbers may not correspond to any commit we can run.

Candidate 4 is the one that would explain a one-sided shortfall most economically, since
it would leave REINFORCE untouched while changing A2C, but establishing it would require
the authors to name the commit. It is recorded as the leading untested candidate rather
than as a conclusion.

Section 2.4 states how JNK3, if it can be run, separates candidate 3, which is specific
to the Albuterol scoring function, from candidates 1, 2 and 4, which are not.

### 8.1 Addendum, 17 December 2026: the repeatability check is executed

The six `repeat_check` runs promised in section 12.4 are complete and logged. With them
the Albuterol_similarity side is 71 logged runs taking 22.66 h, of which 70 completed.
The seventh run of the block, `a2c_albuterol_repeat1_s901`, failed before generating a
molecule (a package import that did not resolve after the installed copy of ACEGEN was
moved) and is retained in the index with status `failed`, as the requirement to report
every executed run demands. The measured compute table above is unchanged for the blocks
it covers; the repeatability block is reported separately by arm, because its two
REINFORCE runs (median 171.7 s) and its A2C runs (median 897.3 s) differ by the same
batch-size factor as every other block.

### 8.2 Addendum, 18 December 2026: the JNK3 half is unblocked, and the hardware decision

HPC access to Imperial's CX3 cluster is working and ACEGEN is installed there at the same
commit as the Mac, `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`, with library versions
pinned to those a logged Albuterol run recorded. Section 8 above still records JNK3 wall
clock as MISSING and that remains true: no JNK3 job has run.

DECIDED, before any JNK3 run, so it cannot be chosen after seeing a result.

1. JNK3 runs are requested with CPUs and no GPU. The reasons are in `docs/hpc.md`: the
   JNK3 score is produced by a separate CPU process and is expected to dominate the wall
   clock; every Albuterol run was executed on a CPU, so this leaves one hardware
   difference between the halves rather than two; repeatability was verified on a CPU and
   CUDA recurrent kernels are not deterministic by default; and CPU resources queue
   faster. If the pilot runs show the policy network dominating instead, the decision is
   revisited, the measured numbers are recorded, and both arms move together. A hardware
   change is applied to every condition of a task or to none.
2. Within each task both arms run on identical hardware. No comparison the hypothesis
   rests on spans two machines. The two tasks were already confounded with task family by
   the deliberate choice of a contrasting pair; the machine adds a second task-level
   difference and is reported as one.
3. The gate on everything else is unchanged and is now four steps, in this order: build
   MolScore's LegacyQSAR environment on the login node, where the internet is known to
   work; one short JNK3 job through the PBS queue under `--smoke-dir`, which touches no
   index; the two logged pilot runs at seed 900, which supply the missing wall clock; and
   a same-seed pair on the cluster, because Section 7.5's repeatability claim was
   established on the Mac and does not transfer to another machine. Nothing that takes
   hours is submitted until the short job has returned.
4. The fallback ladder in Section 8 is unchanged and is not invoked in advance: trials
   8 to 4 for every condition alike, then seeds 5 to 3 on JNK3 only, all four cells alike,
   never a reduction of the 10,000-molecule budget, and never two budgets in one table.
   Which rung, if any, is needed is decided from the pilot wall clock and not before.

### 8.3 JNK3 wall clock, measured 18 December 2026 (addendum, dated)

Section 8 recorded the JNK3 wall clock as MISSING because no JNK3 run had been executed.
The two `pilot` runs declared as the gate have now been logged on Imperial's CX3 cluster
and the figure is measured rather than estimated.

| Run | Top-10 AUC | Wall clock | Hardware |
|---|---|---|---|
| `reinforce_jnk3_pilot_s900` | 0.745110 | 2860.9 s (47.7 min) | CX3, 4 CPUs, 16 GB |
| `a2c_jnk3_pilot_s900` | 0.692280 | 6183.4 s (103.1 min) | CX3, 4 CPUs, 16 GB |

Both at seed 900, 10,000 molecules, CPU, no GPU requested, as decided in 8.2 before any
JNK3 run. The scores are single runs at a seed disjoint from the reported seeds. They are
not a comparison, not a reproduction and support no claim; the five-seed `default`
condition is the reproduction, exactly as the Albuterol pilots at seed 900 supported no
claim.

**The CPU decision in 8.2 is confirmed by measurement, not assumed.** A2C takes 2.16
times REINFORCE's wall clock here, against 4.70 times on Albuterol (822 s against 175 s).
The shipped batch sizes differ by a factor of eight, so the policy update is what that
ratio measures; its collapse from 4.70 to 2.16 is consistent with the MolScore oracle,
which is identical for both arms, taking a large share of JNK3's wall clock. That is the
reasoning 8.2 gave for not requesting a GPU, and it now rests on two measured ratios.

**Remaining JNK3 compute, from these rates.** 26 runs per arm remain: 16 tuning (8
configurations at 2 tuning seeds), 5 `default` and 5 `tuned`.

$$
\begin{aligned}
t_{\text{REINFORCE}} &= 26 \times 2860.9\ \text{s} = 74{,}383\ \text{s} = 20.7\ \text{h} \\
t_{\text{A2C}} &= 26 \times 6183.4\ \text{s} = 160{,}768\ \text{s} = 44.7\ \text{h} \\
t_{\text{total}} &= 235{,}151\ \text{s} = 65.3\ \text{h}
\end{aligned}
$$

plus the two pilots already logged, 2.5 h, and the same-seed repeatability pair that 8.2
requires on CX3. This is CPU time, not elapsed time: each run is a separate PBS job, so
the queue runs them concurrently and the block's elapsed time is set by the queue rather
than by the sum. The fallback ladder in section 8 is therefore not invoked.

### Note, 19 December 2026: interval endpoints requoted

Seven bootstrap interval endpoints in sections 2.3 and 12.4 above were requoted from
`scripts/make_figures.py`, which did not exist when those sections were written on 16
December. No mean, no standard deviation, no threshold and no verdict changed; the
differences are in the third and fourth decimal. The script was run on both machines to
confirm that its seeded bootstrap is machine-stable before the documents were altered
rather than the script's claim qualified. The full list of changes is in
docs/lab_notebook.md under this date. Nothing in section 2 itself, which is the
hypothesis, was touched.

### 8.4 Addendum, 21 December 2026: the cluster repeatability pair is defined

An audit of `results/run_index.csv` against the conditions declared in Sections 5 and 8.2
found that every declared run of the study has a logged run_id with one exception. Section
8.2 names, as the fourth and last step of the JNK3 gate, "a same-seed pair on the cluster,
because Section 7.5's repeatability claim was established on the Mac and does not transfer
to another machine." No such pair was ever run. The three pairs that exist are all on the
Apple M4, so determinism is evidenced for the Albuterol_similarity half of the study and
for no run of the JNK3 half, which includes the equivalence test the hypothesis rests on.

DECIDED AND FIXED BEFORE THE RUNS, so neither outcome can be chosen after seeing it.

1. Four runs, not two: `reinforce_jnk3_repeat1_s901`, `reinforce_jnk3_repeat2_s901`,
   `a2c_jnk3_repeat1_s901` and `a2c_jnk3_repeat2_s901`. Section 8.2 asks for one pair.
   Both arms are run because the JNK3 equivalence test rests on both, and a REINFORCE-only
   pair would leave the A2C half of that test unevidenced on this machine.
2. Seed 901, the same seed the Mac pairs used, which lies outside the reported seeds (101
   to 105), the tuning seeds (201 and 202) and the pilot seed (900).
3. Settings are the shipped settings of each arm with the seed applied and, for A2C,
   prefetching off, which is how every reported run of both tasks was made. The budget is
   the same 10,000 scored molecules. Nothing about the computation differs from a default
   run except the seed, so this adds no declared difference and alters no matched budget.
4. The measurement is agreement between the two molecule sequences of a pair, compared
   position by position in generation order with `scripts/check_repeatability.py`. Scores
   are not compared, for the reason given in Section 12.4.
5. THE READING. Agreement at every position extends Section 7.5's claim to the cluster and
   the paper says so. Any disagreement leaves the claim restricted to the Apple M4, the
   JNK3 runs are then reported as not demonstrated to be repeatable from their recorded
   seeds, and the position of the first disagreement is reported. Neither outcome changes
   a score: no score in any table comes from this condition, and the four runs never enter
   one.
6. The four are submitted as a serial chain, so that no two of them start a MolScore
   server in the same moment. Section 7.7 of the paper gives the reason.

These four runs are additional to the 129 logged before this addendum and are declared
here, dated, rather than absorbed into an earlier count.

### 12.6 Addendum, 22 December 2026: the replay ablation is extended to the tuned condition

DECLARED AND ITS READING FIXED BEFORE THE RUNS, so neither outcome can be chosen after
seeing it. Written and committed before any run of this condition exists.

WHY. Section 12.1 declares the experience-replay confound and Section 12.2 declares an
ablation that measures it. That ablation was specified at ACEGEN's shipped settings,
where the learning rate is 1e-4, and it measures the confound there as +0.0752 (95% CI
+0.0427 to +0.1052). The headline comparison of this study is not in that condition. It is
in the tuned condition, where the selected configuration t07 carries a learning rate of
7.53e-4 and REINFORCE leads A2C by 0.2048 (95% CI 0.1526 to 0.2559). Section S19 of the
supplement reports that every tuned REINFORCE seed reaches that lead with exactly one distinct
Bemis-Murcko scaffold in its top 100 and 3,001 +- 289 valid unique molecules of a 10,000
budget, against 9,402 to 9,522 for the same algorithm at the shipped settings. Scaffold
collapse of that kind is what the replay mechanism of Section 12.1 does when its updates
are large: each update is partly a weighted maximum-likelihood step back towards the
highest-scoring molecules found so far, and a larger step size makes that pull stronger.

So the study currently names a mechanism for its headline result, supports it with
behavioural evidence, and measures the mechanism only at the settings where it is weakest.
Criterion 4's top band asks that alternative explanations be TESTED. This is the test, and
it was missing.

THE CONDITION. Five runs, `reinforce_albuterol_ablation_noreplay_tuned_s101` to `_s105`,
condition `ablation_noreplay_tuned`. Each configuration is derived by
`scripts/make_configs.py` from the tuned configuration it ablates, read from disk, so that
exactly one key differs: `experience_replay` is false. The task, the arm, the five
reported seeds, the selected configuration t07, its four tuned hyperparameters and the
10,000-molecule budget are all unchanged. No budget is altered, no hyperparameter is
re-selected, and no tuning is repeated, so Section 4's matching holds. A2C needs no
counterpart, because `a2c.py` has no replay to turn off.

WHAT IS AND IS NOT BEING ADDED. This adds no hypothesis. Section 2 is untouched and
remains as committed on 16 December. The ablation of Section 12.2 already exists and is
already declared; this extends it to the second of the two conditions the study reports,
which is the condition the paper's headline is drawn from. The run_ids, the condition name
and this subsection are committed before the first run so that the sequence is in the git
history.

THE READING, fixed in advance. Let d be the tuned REINFORCE mean minus the tuned no-replay
REINFORCE mean, with a 95% stratified bootstrap interval over the five seeds, computed by
`scripts/make_figures.py` and by nothing else, as every other interval in this study is.

1. If the interval on d excludes zero and the tuned no-replay mean falls within the
   interval of the tuned A2C mean, then the REINFORCE lead under matched tuning is
   attributable to experience replay rather than to the policy-gradient update, and the
   paper reports that the apparent advantage of REINFORCE under equal tuning is produced
   by a component A2C does not have. This would be reported as the study's principal
   finding about the tuned condition, alongside, and not in place of, the equivalence
   result on JNK3.
2. If the interval on d excludes zero but the tuned no-replay mean remains above the
   tuned A2C interval, then replay accounts for part of the lead and not all of it. The
   paper reports the measured share and states plainly that the remainder is unexplained.
3. If the interval on d contains zero, then replay does not account for the lead at the
   tuned settings even though it accounts for 0.0752 at the shipped settings, and the
   behavioural explanation of Section S19 of the supplement does not survive this
   test. The paper says so,
   the Discussion is written accordingly, and that section's mechanism is reported as not
   supported in the tuned condition.

In every one of the three cases the ablation stays out of the headline table and supports
no reproduction claim, exactly as the default-settings ablation does. No value in Tables 1
to 3 comes from this condition and none can change because of it.

A FOURTH OUTCOME, which must not be mistaken for the third: if these runs collapse onto a
single scaffold as the tuned condition does, the collapse is not caused by replay and the
explanation must be sought in the learning rate alone. The behavioural comparison of
`scripts/behavioural_overlap.py` is run on this condition for that reason, and its
scaffold counts are reported beside the scores whatever the scores show.

These five runs are additional to the 133 logged before this addendum and are declared
here, dated, rather than absorbed into an earlier count.

### 12.7 Addendum, 24 December 2026: the tuned replay ablation is extended to JNK3

DECLARED AND ITS READING FIXED BEFORE THE RUNS, so no outcome can be chosen after seeing
it. Written and committed before any run of this condition exists. It follows Section
12.6 in form and reasoning and is a second instance of the same ablation, not a new
experiment.

WHY. Section 12.6's ablation was run on Albuterol_similarity on 22 December. It found
that experience replay is worth 0.2698 (95% CI 0.2177 to 0.3297) at the tuned settings,
against 0.0752 at the shipped settings, and that with replay removed the two arms are not
separable. The design of this study is a contrasting pair of tasks, declared in Section 5
and used throughout to separate what is general from what is task-specific. An ablation
performed on one half of that pair invites the obvious question, and the Albuterol result
makes the question sharper rather than softer: if the replay contribution scales with the
step size as Section 12.6 argues, it should do so on JNK3 as well, where the same
configuration t07 carries the same learning rate of 7.53e-4.

There is a second reason specific to JNK3. Tuned REINFORCE on JNK3 is the widest cell in
the study, with a standard deviation of 0.1539 across its five seeds, and Section S20 of
the supplement reports that each of those seeds collapses onto a different scaffold where on Albuterol
all five shared one. The paper currently names that spread as the reason the equivalence
test at 0.07 is not satisfied, and offers the collapse as its description, without testing
whether the collapse and the spread go away when the mechanism that produces them is
removed.

THE CONDITION. Five runs, `reinforce_jnk3_ablation_noreplay_tuned_s101` to `_s105`,
condition `ablation_noreplay_tuned`, task `jnk3`. Each configuration is derived by
`scripts/make_configs.py` from `reinforce_jnk3_tuned_s<seed>.yaml`, read from disk, so
that exactly one key differs: `experience_replay` is false. The arm, the five reported
seeds, the selected configuration t07, its four tuned hyperparameters and the
10,000-molecule budget are unchanged. No budget is altered, no hyperparameter is
re-selected and no tuning is repeated, so Section 4's matching holds. A2C needs no
counterpart, because `a2c.py` has no replay to turn off. These runs are on Imperial
College London's CX3, as every JNK3 run in this study is, with prefetching off.

WHAT IS AND IS NOT BEING ADDED. No hypothesis. Section 2 is untouched and remains as
committed on 16 December. The ablation stays out of every headline table, supports no
reproduction claim, and enters no comparison in Tables 1 to 3. **It cannot change the
equivalence result.** That test is computed from the tuned A2C and tuned REINFORCE cells
on JNK3 and from nothing else, and this condition adds no run to either.

THE READING, fixed in advance. Let d be the tuned REINFORCE mean minus the tuned
no-replay REINFORCE mean on JNK3, with a 95% stratified bootstrap interval over the five
seeds, computed by `scripts/make_figures.py` and by nothing else.

1. If the interval on d excludes zero, replay accounts for part of the tuned JNK3 score,
   and the paper reports the measured amount beside Albuterol's 0.2698. The two values
   together say whether the confound is general or task-specific, which is what the
   contrasting pair exists to answer.
2. If the interval on d contains zero, replay does not account for the tuned JNK3 score
   even though it accounts for 0.2698 on Albuterol. The paper reports the confound as
   task-specific and Section 12.6's mechanism as supported on one task of two, which is a
   weaker claim than the one the Albuterol result alone would license. This outcome is
   reported as prominently as the first.
3. The comparison between the tuned no-replay REINFORCE mean and the tuned A2C mean is
   reported in both cases, as the Albuterol counterpart is, with its interval and without
   any claim that does not follow from it.

ON THE SPREAD, and this is a limit stated before the data rather than after. The standard
deviation of five values carries no useful interval, so no inference is drawn from any
change in it. The no-replay standard deviation is reported beside the tuned 0.1539 as a
description of the five runs, and the paper makes no claim that replay does or does not
cause the instability on the strength of that comparison alone.

THE BEHAVIOURAL LAYER is run on this condition with
`scripts/behavioural_overlap.py --condition ablation_noreplay_tuned --task jnk3`, whatever
the scores show, as it was on the Albuterol counterpart. On Albuterol it found that
removing replay restores exploration and destroys the between-seed agreement but does not
restore scaffold breadth within a run. Whether JNK3 repeats that split is the question,
and it is asked here before the answer is known.

ONE KNOWN CONSEQUENCE FOR THE FIGURES, declared so that it is not discovered as a
discrepancy. `scripts/make_figures.py` draws its cells and its differences from one
advancing pseudorandom generator, so adding a cell to the JNK3 table moves the endpoints
of the JNK3 differences below it in the third and fourth decimal place. No point estimate
and no verdict can move, because neither uses the generator. The JNK3 endpoints quoted in
the paper are requoted from the script after these runs land, and the equivalence verdict
is restated from the requoted interval.

These five runs are additional to the 138 logged before this addendum and are declared
here, dated, rather than absorbed into an earlier count.

### 12.8 Addendum, 25 December 2026: the shipped-settings replay ablation is extended to JNK3

DECLARED AND ITS READING FIXED BEFORE THE RUNS. Written and committed before any run of
this condition exists. It completes a set rather than opening a new question.

WHY, and the gap was found by tabulating `results/run_index.csv` by task and condition
rather than from recollection. After section 12.7 the replay confound is measured at two
step sizes on Albuterol_similarity, 0.0752 at ACEGEN's shipped learning rate of 1e-4 and
0.2698 at the tuned 7.53e-4, and at one step size on JNK3, the tuned one. Section 12.6
argues from the ratio of those two Albuterol values that the contribution of replay scales
with the step size, which is the single strongest mechanistic claim this paper makes. That
claim currently rests on one objective of a two-objective design, and the design exists
precisely so that claims of that kind can be checked on a second task. Five runs complete
the two-by-two of objective against step size and allow the scaling to be measured twice.

THE CONDITION. Five runs, `reinforce_jnk3_ablation_noreplay_s101` to `_s105`, condition
`ablation_noreplay`, task `jnk3`, on CX3 with prefetching off. Each configuration is
generated by `scripts/make_configs.py` from ACEGEN's shipped REINFORCE settings for this
objective with `experience_replay` set to False and nothing else changed, by the same code
path that generated the Albuterol counterpart, so the two ablations differ in task and in
nothing else. No budget is altered and no hyperparameter is selected or re-selected, so
Section 4's matching holds. A2C needs no counterpart, because `a2c.py` has no replay to
turn off.

WHAT IS AND IS NOT BEING ADDED. No hypothesis. Section 2 is untouched and remains as
committed on 16 December. Section 12.1 already declares the confound and Section 12.2
already declares the ablation that measures it; this is that same ablation on the second
objective. The condition enters no headline table, supports no reproduction claim, and
**cannot change the equivalence result**, which is computed from the tuned JNK3 cells of
Table 2 and from nothing else.

THE READING, fixed in advance. Let d_shipped be the JNK3 default REINFORCE mean minus the
JNK3 no-replay REINFORCE mean at the shipped settings, with a 95% stratified bootstrap
interval over the five seeds, computed by `scripts/make_figures.py` and by nothing else.
Let d_tuned be the JNK3 quantity already measured, -0.2377 (95% CI -0.3837 to -0.0866).

1. If the interval on d_shipped excludes zero and d_shipped is smaller in magnitude than
   d_tuned, the contribution of replay grows with the step size on JNK3 as it does on
   Albuterol_similarity, and the mechanism of Section 12.6 is supported on both
   objectives. The paper reports both ratios and says the scaling is reproduced on a
   second objective.
2. If the interval on d_shipped excludes zero and d_shipped is of the same magnitude as
   d_tuned or larger, the contribution of replay does not grow with the step size on this
   objective. Section 12.6's scaling argument is then specific to
   Albuterol_similarity, the paper says so in those words, and the Discussion is written
   accordingly rather than around it.
3. If the interval on d_shipped contains zero, replay contributes nothing measurable at
   the shipped settings on JNK3 while contributing 0.2377 at the tuned settings. The paper
   reports that as the strongest form of the scaling result and notes that it has no
   Albuterol counterpart, where the shipped-settings contribution was measurable.

No comparison between the two ratios is given an interval, because a ratio of two
bootstrap estimates over five seeds each is not something this design can bound, and no
test of the difference between the two scalings is performed or implied. The ratios are
reported as two measured numbers side by side.

These five runs are additional to the 143 logged before this addendum and are declared
here, dated, rather than absorbed into an earlier count.

### 12.9 Addendum, 26 December 2026: a robustness check on the reporting convention

DECLARED HONESTLY AS POST HOC. Unlike sections 12.6, 12.7 and 12.8, this analysis was
chosen AFTER the headline results were known. It is written down here, dated, with that
stated plainly, because the alternative is an analysis that appears in the paper with no
record of when it was decided. No hypothesis is added or changed. Section 2 remains as
committed on 16 December. No run is executed: the check reads molecules already logged
under `results/raw/` for runs already in `results/run_index.csv`.

WHY. Limitations item 5 declares that Top-10 AUC at a fixed budget rewards reaching a
high score early, not only reaching it. That declared property is load-bearing. The
behavioural account of the tuned REINFORCE lead in Section S19 of the supplement is
that hill-climbing
replay at a large step size converges early and then stops exploring, which is precisely
the behaviour a budget-integrated metric rewards. The paper states the property and does
not test it. Criterion 4's top band asks for analysis that tests alternative explanations
rather than considering them.

THE SECOND SUMMARY, defined once and computed by `scripts/metric_robustness.py` and by
nothing else: within each run's own budget, the rows of its `scores.csv` whose `valid`
and `unique` columns are true, the ten largest values of the endpoint column named by
that run's own MolScore configuration, averaged. It is the END STATE of the same run over
the same molecules, where Top-10 AUC is the area under the path to it. The filtering,
budget and endpoint are the same in both.

WHAT IT IS NOT. It is not the published metric, it replaces no reported number, and no
cell of Table 1 or Table 2 changes. ACEGEN's Table 1 reports Top-10 AUC and every
headline number in this paper remains Top-10 AUC. The second summary is reported beside
the first and only as a robustness check on the reporting convention.

WHAT IS NOT COMPARED. The published values are Top-10 AUC. An end-state mean computed
here is a different quantity, so it is never compared with a published number, however
close the two happen to fall. Any such coincidence is recorded as a coincidence.

THE READING. Fixed here before the result is written into the paper, though after the
numbers were seen, which is the respect in which this section is weaker than 12.6 to 12.8
and is why it says so twice.

1. If the between-arm difference under matched tuning is smaller in magnitude under the
   end-state summary than under Top-10 AUC, part of the reported difference is a timing
   effect rather than a difference in what the two arms finally found, and the paper says
   so with both numbers given.
2. If it is the same or larger, the reported difference is not an artefact of the
   budget-integrated metric, Limitations item 5 is shown not to bite here, and the
   behavioural account must stand on the behavioural evidence alone.
3. Whatever the matched-tuning outcome, the shipped-settings rows are read the same way
   and reported even where they complicate the paper's account, because a robustness
   check that is reported only where it is convenient is not one.

### 12.10 Addendum, 26 December 2026: candidate 4 was not untestable, and it is now tested

Section 12.5 lists four candidates for the A2C shortfall and says of candidate 4, the
ACEGEN commit behind the published numbers, that establishing it "would require the
authors to name the commit". That was wrong. The repository is public, so the scripts at
the publication-era release can be read and compared with the ones we ran. No run is
involved and nothing in the index changes. Done on 26 December, after the results were
known, and recorded as a post hoc check for the same reason section 12.9 is.

TWO CORRECTIONS TO 12.5 ITSELF, which is not edited, as sections 2, 10 and 12.5 are not
rewritten after results land:

- Candidate 1 says a GPU run is impossible because "the HPC that would provide one is
  pending access". That stopped being true on 18 December, when CX3 access began working.
  The candidate is testable and is deliberately not tested: section 8.2 fixes CPU for
  every condition of an objective or none, so a GPU run can only ever be a declared
  diagnostic outside the headline, and the prediction on the record is that it would not
  explain a shortfall that falls on both objectives and on one arm only. That is a choice,
  not an impossibility, and the paper now says so in those words.
- Candidate 4 is settled below for A2C and is replaced by a different, smaller difference
  in the other arm.

WHICH RELEASE STANDS FOR THE PUBLISHED NUMBERS. Tag `1.0` of `Acellera/acegen-open`. Its
own README cites `bou2024acegen` with `year={2024}` and carries the MolOpt table this
study reproduces, Albuterol_similarity REINFORCE 0.68 and A2C 0.82, totals 13.67, 13.60,
15.65, 13.91, 14.27, 14.65 and 15.80. The tag's calendar date could not be read from here,
so the claim rests on the release publishing the paper's own table, which is the stronger
evidence anyway. Files were read from `raw.githubusercontent.com` at that tag and at
`1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`.

**A2C: CANDIDATE 4 IS ELIMINATED BY INSPECTION.** `scripts/a2c/a2c.py` differs between the
two in exactly two places, and `scripts/a2c/config_denovo.yaml` is byte-identical, so every
shipped default is the published one.

1. The GAE import is routed through `acegen._compat.make_gae`. That wrapper drops the
   `shifted` argument only when the installed `GAE` does not accept it. Our runs used
   torchrl 0.11.1, whose `GAE.__init__` declares `shifted: bool = False`
   (`torchrl/objectives/value/advantages.py`, the class at line 1258 and the parameter at
   1354 in the v0.11.1 tag), so nothing was dropped and the advantage estimator is the
   published one.
2. `critic_coef` and `entropy_coef` became `critic_coeff` and `entropy_coeff` in the
   `A2CLoss` call, following a rename in torchrl. Both take their values from the same
   configuration keys, so the objective is parameterised identically.

Both are compatibility with a newer torchrl, not changes to the algorithm. The A2C
shortfall cannot be attributed to the ACEGEN commit, and candidates 1, 2 and 3 remain.

**REINFORCE: A DIFFERENCE WAS FOUND, AND IT IS IN THE ARM THAT LEADS.** This was not what
the check was looking for, which is why it is reported. `scripts/reinforce/reinforce.py`
also differs in two places. The first is the same kind of shim, `isin` imported from
`acegen._compat`. The second is not cosmetic. At tag `1.0`:

    replay_data.set("priority", reward)

and at the commit we ran:

    replay_data.set("priority", reward.reshape(reward.shape[0], -1).max(dim=-1).values)

The priority is what the replay buffer's `MaxValueWriter` ranks molecules by, so this is
inside the hill-climbing component that the replay ablations measure at 0.0752 and 0.2698
on Albuterol_similarity and at 0.0548 and 0.2377 on JNK3.

WHAT CAN AND CANNOT BE SAID. `reward` here is `("next", "reward")` over a whole sampled
batch, so it carries a time dimension; the change reduces it to one value per molecule by
taking the maximum over that dimension. The task score is delivered on the terminal token
and MolScore scores are non-negative, so that maximum is the molecule's own score, which is
what section 3 says the buffer keeps. Whether the unreduced form at tag `1.0` ranked
molecules identically under the torchrl of its day cannot be decided by reading the code,
and it is not decided here: no run was performed to find out, and under the stopping rule
of 26 December none will be. The honest statement, and the one the paper makes, is that
our REINFORCE arm and the publication-era one differ in how the replay priority is reduced
to a scalar, that the reduction at our commit matches the mechanism the paper describes,
and that the effect of the earlier form is untested.

This difference favours neither direction a priori and does not touch A2C, so it cannot
explain a shortfall that falls on A2C alone. It is reported because a reader comparing the
published code with ours would find it, and because Criterion 3 asks for every difference
from the published result to be explained rather than for the convenient ones.

### 12.11 Addendum, 26 December 2026: does the published-era replay priority matter?

Written and committed BEFORE the five runs it describes, as sections 8.4, 12.6, 12.7 and
12.8 were, so that no reading of the outcome can be chosen after the numbers land. Section
2 is untouched and no hypothesis is added. This is a declared diagnostic outside the
headline comparison, like `diag_prefetch`, and it enters no score table.

WHY IT EXISTS, AND WHY IT COULD NOT HAVE BEEN DECLARED EARLIER. Section 12.10, written
earlier today, compared the scripts at tag `1.0` of `acegen-open`, the release whose README
publishes the MolOpt table this study reproduces, with the commit we build from. A2C came
back clean. `scripts/reinforce/reinforce.py` did not. Its replay buffer ranking priority
reads, at tag `1.0`,

    replay_data.set("priority", reward)

and at `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`

    replay_data.set("priority", reward.reshape(reward.shape[0], -1).max(dim=-1).values)

where `reward` is `("next", "reward")` over a sampled batch and so carries a time
dimension. The later form reduces it to one value per molecule. That line sits inside the
hill-climbing component this study measures at 0.0752 and 0.2698 on Albuterol_similarity
and at 0.0548 and 0.2377 on JNK3, and the paper's headline is that tuned REINFORCE leads
A2C by 0.2048 with that component carrying the lead. So the paper now contains a declared
difference, in the arm that leads, in the mechanism the lead is attributed to, with its
effect untested. 12.10 states plainly that reading the code cannot settle it.

THE QUESTION. Does ranking replay molecules the way the publishing release ranked them
change the tuned REINFORCE result on Albuterol_similarity?

THE DESIGN. Five runs, seeds 101 to 105, condition `diag_legacy_priority`, configs derived
from `reinforce_albuterol_tuned_s1NN.yaml` so that every ACEGEN hyperparameter, the
selected configuration t07, `experience_replay: true` and the 10,000-molecule budget are
identical. The `acegen` block is byte-identical to the tuned one; the single difference is
outside ACEGEN's configuration. No hyperparameter is re-selected and no matched budget
changes, so section 4's matching holds. A2C needs no counterpart: its implementation has no
replay branch and 12.10 found its script clean.

HOW, WITHOUT EDITING ACEGEN. `src/mine/seeded_acegen.py --legacy-priority` replaces the
value passed under the key `"priority"` with the reward tensor the same TensorDict already
holds, which is exactly what the earlier line set, and leaves every other key alone.
ACEGEN's file is not touched, as CLAUDE.md requires. The wrapper counts the substitutions
and exits non-zero if none fired, because a silent no-op would log an ordinary tuned run
under a diagnostic name, and that is the one failure this check could cause that would
corrupt a reported number rather than merely waste two hours.

THE READING OF ALL THREE OUTCOMES, FIXED HERE.

1. The five runs land with the tuned REINFORCE interval, 0.9187 (95 per cent CI 0.9057 to
   0.9330). The declared difference is shown to make no difference to the reported number,
   the reproduction claim is strengthened rather than defended, and Limitations item 2
   says so with the measured interval in place of "not decided here".
2. The five runs land below that interval. Part of the 0.2048 lead is then attributable to
   a change made to their code after the numbers this study compares against were
   published. That is a finding about the headline, not a correction to it: the reported
   numbers stay as they are, because they are what the commit we declared actually
   produces, and the paper gains a quantified statement of how much of the lead depends on
   that line. The equivalence test is untouched either way, because it is computed from the
   JNK3 cells alone.
3. The runs do not complete, because torchrl 0.11.1's `MaxValueWriter` cannot rank an
   unreduced tensor. That is informative and is reported as such: the publishing release's
   form does not run under the library stack this study pins, which bounds how far any
   comparison with the published numbers can go, and it is logged with status `failed`
   under the requirement to report every executed run.

WHAT IS NOT CLAIMED UNDER ANY OUTCOME. This does not establish which commit produced the
published numbers; 12.10 is explicit that the history could not be enumerated from here.
It does not make our REINFORCE arm the published one. It does not bear on the A2C shortfall,
which falls on the other arm. And no inference is drawn from any change in the standard
deviation of five values, for the reason section 12.7 gives.

ON THE STOPPING RULE OF THIS MORNING. A rule was given to CS at 10:04 that compute was
finished and that an eighth request for a run would be answered with zero. This condition
did not exist then: the difference it tests was found at about 10:40, by a check that was
itself promised before the rule. A rule set before a finding cannot bind after it, and
concealing a defensible run to keep a promise made twenty minutes earlier would be the
worse failure. The rule otherwise stands, and the two candidates withdrawn with it, the
JNK3 prefetch diagnostic and the GPU diagnostic, stay withdrawn.

#### 12.11 outcome, 26 December 2026: OUTCOME 3, settled by the smoke run alone

The reading was fixed above before any run existed, and outcome 3 is the one that fired.
The five runs were NOT executed and are not needed. The condition's five configs stay in
`configs/` so that the check is reproducible, and no row reaches `results/run_index.csv`.

WHAT WAS RUN. One smoke run, `reinforce_albuterol_diag_legacy_priority_s101`, 256
molecules, with `--smoke-dir` outside the repository, so by the harness's own design it
touches neither the index nor the notebook in this repository. The standing rule that no
long block starts before a short smoke passes is what caught this, and it cost about two
minutes of compute instead of five runs. The wrapper reported `legacy replay priority used
for 1 buffer writes`, so the substitution did fire and the result is a property of the
earlier form rather than of a no-op.

WHAT HAPPENED. The first write to the replay buffer raised, inside torchrl itself, at
`torchrl/data/replay_buffers/samplers.py` line 630 and then 632:

    RuntimeError: priority should be a number or an iterable of the same length as
    index. Got priority of shape torch.Size([32, 200, 1]) and index torch.Size([32]).

`PrioritizedSampler.update_priority` requires one priority per stored item. The earlier
form passes the whole reward tensor, which here is 32 molecules by 200 tokens by 1, and
torchrl 0.11.1 rejects it before a single molecule is stored.

WHAT THIS ESTABLISHES, AND IT IS BETTER THAN EITHER OF THE OTHER TWO OUTCOMES. The
reduction to one value per molecule at the commit we build from is not an algorithmic
choice that could have gone the other way. It is forced: under the library stack this study
pins, REINFORCE with `experience_replay: true` cannot run at all without it. So the
difference 12.10 found belongs to the same class as the two differences in `a2c.py`,
compatibility with a newer torchrl, and not to the class of changes that alter what the
algorithm does. The 0.2048 headline on Albuterol_similarity cannot be attributed to a
post-publication change in their code, because no run of this arm at this stack could have
been produced any other way.

WHAT IT DOES NOT ESTABLISH, and the paper says so. Whether the earlier form functioned
under the 2024-era torchrl that produced the published table is not decided here and
cannot be: section 12.5 candidate 2 records that a 2024 stack cannot be installed under
ACEGEN's own lock file at this commit. The finding is about our stack, not theirs. It is
also confined to REINFORCE and bears on the A2C shortfall not at all.

ONE ANOMALY, RECORDED BECAUSE IT WOULD HAVE COST HOURS. The harness reported a wall clock
of 41.6 minutes for a run that raised after about seven seconds at 32 of 256 molecules, so
the process sat for roughly forty minutes after the traceback, most likely in MolScore's
server teardown. No number from a smoke run reaches the paper, so nothing is affected, but
five runs would have spent over three hours failing rather than ten minutes. The wall-clock
figure for any run that raises inside the training loop should be read as teardown time and
not as compute, and this is the second unexplained wall-clock observation in the study after
the tuned Albuterol block.

### 12.12 Addendum, 30 December 2026: experience replay is GIVEN to A2C

Written and committed before any run of this block, as 12.6 to 12.11 were.

#### Why this is not the ablation that was rejected

On 25 December, "ablating A2C's replay" was rejected with the reason that no such branch
exists. That rejection stands and this is its converse. A2C cannot have replay taken away,
because it has none. It can be GIVEN the replay REINFORCE has, and that experiment has never
been proposed before.

#### The gap

Sections 12.1, 12.6, 12.7 and 12.8 measure what experience replay is worth by REMOVING it
from REINFORCE: both objectives, both step sizes, four cells. Nothing in the study has ever
ADDED it to A2C. So the claim that the matched-tuning difference is carried by an auxiliary
component rather than by the learned baseline rests on subtraction alone, and its symmetric
test has not been done.

Verified at commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5` before writing this section:
all 34 `a2c_*` configs are silent on `experience_replay` and the A2C passthrough has no such
key; `scripts/a2c/a2c.py` builds a `TensorDictReplayBuffer` only as an on-policy mini-batch
sampler with `SamplerWithoutReplacement`, with no `TensorDictMaxValueWriter`, no `priority`
rank key and no `experience_replay` flag; `scripts/reinforce/reinforce.py` has all four plus
the deduplication by `action`.

#### The prediction, fixed before the runs

Under matched tuning and an equal molecule budget, A2C given ACEGEN's hill-climbing
experience replay reaches a Top-10 AUC whose 95 per cent interval overlaps that of tuned
REINFORCE with replay, on both objectives.

This does not replace the hypothesis in section 2, which is about the two algorithms as
ACEGEN ships and tunes them. It is a separate prediction about a condition ACEGEN never
defined, and the paper reports it as an extension.

#### What is added, precisely

All five properties of REINFORCE's buffer, or the comparison is void: a
`TensorDictMaxValueWriter` ranked on `priority`, so the buffer holds the best-scoring
molecules rather than the most recent; a `PrioritizedSampler(alpha=1.0, beta=1.0)`, so a
molecule is drawn in proportion to its score; `priority` taken from `("next", "reward")` as
one value per molecule; deduplication of the incoming batch against the buffer by `action`;
and equal per-molecule weighting of replayed and fresh molecules in the averaged loss.

`src/mine/a2c_with_replay.py` does this by patching the classes `a2c.py` imports and then
running ACEGEN's file unchanged through `runpy`, as `src/mine/seeded_acegen.py` does. No
ACEGEN file is edited.

#### THE DESIGN DECISION, declared because ACEGEN never defined this condition

REINFORCE's loss needs only the return. A2C's loss needs an advantage, and a replayed
molecule's advantage was computed under an older policy and an older critic. Two choices
exist and they are not equivalent.

(a) Recompute the advantage for the replayed batch with the live critic before taking its
loss. (b) Reuse the stored advantage.

**This design selects (a).** The experiment asks what A2C does when given the same hill
climber, not what it does when given a hill climber and a stale critic. Under (b) the critic
loss would be computed against a target the value function has already moved away from, so
the mechanism would be confounded with a second defect and no outcome could be attributed.
The choice is stated in the paper's methodology, not left in the code.

#### The reading of every outcome, fixed in advance

Let D be A2C-with-replay minus REINFORCE-with-replay at the tuned settings, per task.

1. Both intervals on D contain zero, on both objectives. The prediction holds: the component
   carries the difference and the learned baseline does not.
2. D excludes zero in A2C's favour on either objective. The learned baseline does help once
   both arms have the same auxiliary component. **This CONTRADICTS the reading in Discussion
   10.2 and is reported as a contradiction, not absorbed into it.**
3. D excludes zero in REINFORCE's favour on either objective. The component and the algorithm
   interact, and the claim narrows to the interaction and is written as narrower.
4. A2C with replay fails to train or diverges. Reported as a negative result with its logs.
   The mechanism would then be specific to the on-policy REINFORCE update, which is itself a
   finding and bears on the choice of (a) above.

No outcome may be reinterpreted afterwards. The prediction above is the one the paper cites.

#### The runs, and the pilot that comes first

A pilot of 256 molecules on Albuterol_similarity runs first and is NOT logged in the index,
following the precedent of section 12.11, where a smoke run settled a whole block before the
budget was spent. Its only purpose is to make the wrapper work: the wrapper has never been
executed, and it exits non-zero if no replayed batch ever reached a gradient step, so a run
that silently did nothing cannot be logged under this condition.

Then ten runs: both objectives, the tuned step size, seeds 101 to 105, 10,000 molecules,
every other setting identical to the corresponding tuned A2C condition. Measured from the
index, the tuned A2C blocks took 7.4 hours for five runs on Albuterol_similarity and 6.4 for
five on JNK3, so this block is about fourteen hours before the replay loss is added.

Ten further runs at ACEGEN's shipped step size follow if the clock allows. They are declared
here so that running them is not a later decision: replay's contribution to REINFORCE scaled
with the step size by 3.6 on Albuterol_similarity and 4.3 on JNK3, and whether the same
scaling appears for A2C is mechanism evidence either way. If they are not run, the paper says
so and the scaling claim stays REINFORCE-only.

Matched budgets hold as everywhere else: one thing changes, and identically in every
condition in which it appears.

#### THE FIRST PILOT, 30 December 2026, 21:06: FAILED, and what it forced

The 256-molecule pilot declared above was run on the Mac and failed. It is reported here
because the brief requires every run reported, including the ones that did not work, and
because the failure forced a second declaration that the first version of this section did
not make.

What happened. The wrapper reached a gradient step and raised inside torchrl's generalised
advantage estimator, at `_call_value_nets`:

    RuntimeError: Tensors must have same number of dimensions: got 1 and 2

The cause is a shape convention, not the mechanism. ACEGEN's `a2c.py` calls the advantage
module on the collector's own output, whose batch size is `[num_envs, time]` with the last
dimension marked as time. It then extends the on-policy buffer with that data, and
`LazyTensorStorage` stores one molecule per slot, so the trajectory dimension leaves the
batch size: a mini-batch comes back with batch size `[mini_batch_size]` and tensors of shape
`[mini_batch_size, time, ...]`. A2C never notices, because its advantage was computed before
the data entered the buffer. This condition is the first in the study to call the advantage
module on a batch taken out of a buffer, and on such a batch the estimator takes its
unmarked-time path, mistakes the molecule dimension for time, and fails. The guard at the
foot of the wrapper then refused the run rather than let an ordinary A2C run be logged under
this condition, which is what it was written for.

The fix rebuilds the time dimension on a shallow view of the batch, which shares the same
tensors, before the critic is called. No ACEGEN file is touched by it.

#### THE SECOND DESIGN DECISION, which the pilot forced into the open

`a2c.py` builds its advantage module with `average_gae=True`, which standardises the
advantage over whatever batch it is given. Section 12.12 above fixed that a replayed
molecule's advantage is recomputed with the live critic; it did not say over which set it is
standardised, and the two readings are not equivalent.

Standardising the REPLAYED MOLECULES ALONE centres ten uniformly high-scoring molecules on
zero mean. The hill climber exists to push the policy back towards molecules already known
to score well, and that reading would erase the level that carries the push while leaving
the machinery in place. A null result obtained that way would be an artefact of this
implementation and not a fact about A2C, and it would be indistinguishable from the real
thing in the numbers.

So fresh and replayed molecules are standardised TOGETHER, on one scale. This is the closer
analogue of `reinforce.py`, which concatenates the two sets of per-molecule losses and takes
one mean over both, so the two sets are on a common scale by construction.

The cost is declared rather than hidden. The fresh molecules' advantages in this condition
differ from ordinary A2C's by the normalising statistics of ten extra molecules. Their
ordering within the fresh batch is unchanged, and the perturbation is the same in every
update rather than varying with the condition, but it is a second difference between this
condition and tuned A2C, and any reading of the result carries it. It is therefore reported
in the Limitations alongside the result, not only here.

#### WHAT THIS DOES NOT CHANGE

The prediction, the four outcomes and their readings as fixed above stand unaltered. Both
changes recorded here are implementation decisions made before any run of this condition was
logged, and the run index holds no run of it at the time of writing.
