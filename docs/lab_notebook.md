# Lab notebook

One entry per experiment. What I ran, why, what happened, including what did not work.
Required by the brief. Write the entry on the day, not afterwards.

## Template

### <run_id> - <date>
- What: 
- Why: 
- Config: 
- Result: 
- Problems / what did not work: 

### reinforce_albuterol_pilot_s900 - 2026-12-14
- What: one reinforce run on MolOpt:Albuterol_similarity, condition pilot, seed 900, 10000 molecules
- Why: to measure how long one full 10,000-molecule run takes on my Mac, and to check
  that the score and run details are logged correctly, before starting the main runs.
- Config: configs/reinforce_albuterol_pilot_s900.yaml
- Result: complete. Top-10 AUC: 0.730701. Wall clock: 174.6 s. The average molecule
  score rose from 0.25 in the first quarter of the run to 0.58 in the last, and the ten
  best molecules all ended on the maximum score of 1.0. This is one run, so it is not
  compared with the published 0.68.
- Problems / what did not work: the Mac had only 0.7 GB free, so space was cleared
  first. Before the pilot, tests showed that ACEGEN's REINFORCE script never applies its
  random seed; src/mine/seeded_acegen.py now sets it. MolScore printed the same pandas
  warning after every batch; no scores were missing.
- What I make of it (drafted by Claude Code from this run's data, one run only):
  - The pilot did its job. A three-minute run makes the REINFORCE runs on Albuterol
    practical on this Mac. A2C and JNK3 still need timing before the full plan is.
  - Top-10 AUC may mostly reward speed on this task. The ten best molecules averaged
    the maximum 1.0 only after about 9,300 molecules, so the score depends on how fast
    a method climbs. Two methods could end equal and still differ in AUC.
  - REINFORCE was still improving at the end. The average score per 1,000 molecules rose
    throughout, from 0.23 to 0.67, so 10,000 molecules is a limit on the run and not the
    point where learning stopped.
  - Variety may be falling as the score rises. New (unique) molecules dropped from 100%
    in the first quarter to 78% in the last. Worth checking in the main runs, because it
    bears on whether the methods find the same molecules.
