# Running the JNK3 half on Imperial's CX3 cluster

Written 18 December 2026, when HPC access was granted. Albuterol_similarity runs on the
Mac; JNK3 runs here and cannot run on the Mac at all.

## Why the cluster is required, stated precisely

JNK3's objective is scored by MolScore's `LegacyQSAR` endpoint, which builds a separate
conda environment of old packages (rdkit 2020.03.3.0, scikit-learn 0.21.3, numpy 1.19.5,
flask 2.2.5). Those packages have no Apple Silicon builds and linux-64 builds exist.
That is the whole reason, and it is the only reason. Earlier drafts of the compute plan
claimed the Mac could not carry the run count; that claim was false and was withdrawn,
because the entire Albuterol side took 22.66 h on the M4.

## The environment

| Item | Value |
|---|---|
| Login | `ssh cs2023@login.cx3.hpc.imperial.ac.uk`, password only |
| Off campus | Imperial Unified Access (Zscaler) |
| Operating system | Red Hat Enterprise Linux 8.10 |
| Scheduler | PBS |
| Repository | `$HOME/bioe70077/bioe70077-coursework` |
| ACEGEN | `$HOME/bioe70077/acegen-open`, commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5` |
| Environment | `$HOME/bioe70077/env`, Python 3.11 |
| Storage | `/rds/general/user/cs2023/home`, 1 TB |

The ACEGEN commit is the same as the Mac's, and the library versions were pinned to the
versions a logged Albuterol run recorded in its `packages.txt`: torch 2.11.0,
torchrl 0.11.1, tensordict 0.11.0, rdkit 2026.9.1, MolScore 1.9.5, numpy 2.4.6,
scipy 1.17.1, pandas 3.0.5, hydra-core 1.3.8, omegaconf 2.3.1, PyYAML 6.0.3. Every run
records its own versions anyway, so the match is verifiable per run rather than asserted.

## CPU, not GPU, and why

JNK3 runs are requested with CPUs only. The reasoning, which the pilot runs test rather
than assume:

1. The JNK3 score is produced by a separate CPU process, so the oracle and not the policy
   network is expected to dominate the wall clock. A GPU would then buy little. ACEGEN's
   policy is a GRU with 10,000 molecules per run, not a large model.
2. Every Albuterol run was executed on a CPU. Keeping JNK3 on a CPU leaves one hardware
   difference between the two halves, the machine, rather than two, the machine and the
   device class.
3. Repeatability was verified on a CPU. CUDA kernels for recurrent networks are not
   deterministic by default, so a GPU run might not be repeatable from its seed, which
   would qualify a claim the paper makes in Section 9.5.
4. CPU resources queue faster than the GPU queue.

If the pilot runs show the policy network dominating, the decision is revisited, the
reason is recorded here with the measured numbers, and both arms move together. A
hardware change is applied to every condition of a task or to none.

## The order of work, and the gate

Nothing that takes hours is submitted until a short job has come back.

1. **Warm the scoring environment on the login node.** MolScore builds the `LegacyQSAR`
   environment on first use and that build needs the internet. The login node is known to
   reach conda-forge and PyPI; the compute nodes are not. Building it from the login node
   first removes that risk from every later job.
2. **`qsub hpc/smoke.pbs`.** A 256-molecule JNK3 run under `--smoke-dir`, so it writes to
   a scratch folder, never touches the run index and produces no reportable number. It
   proves the queue, the compute node, the scoring environment and the Linux paths in one
   job of at most an hour.
3. **The two pilot runs**, `reinforce_jnk3_pilot_s900` and `a2c_jnk3_pilot_s900`. These
   are logged runs at seed 900, outside every reported seed, and they are the declared
   gate on Section 8 of the experimental design, which still records JNK3 wall clock as
   missing. Albuterol rates must not be assumed to transfer, because JNK3 adds oracle
   scoring time.
4. **A repeatability pair on the cluster.** Section 9.5's claim was established on the
   Mac and does not transfer to another machine. Two runs at the same seed on CX3,
   compared with `scripts/check_repeatability.py`, extend it or qualify it.
5. **The tuning sweep**, 32 runs, then the default block, then the tuned block.

## Submitting

```
qsub hpc/smoke.pbs
qsub -v CONFIG=configs/reinforce_jnk3_pilot_s900.yaml hpc/run_config.pbs
qstat -u cs2023
```

`hpc/run_config.pbs` runs exactly one config through `src/mine/run_experiment.py`, so the
run index, the raw results, the version and hardware records and the lab notebook stub are
written the same way as on the Mac. Nothing about the logging changes because the machine
changed. `scripts/run_sweep.py` is not used here, because each run is a separate PBS job.

## What this difference obliges the paper to say

Criterion 3 requires every difference from the published result to be explained, and
running the two halves of the study on different machines is such a difference. Three
places carry it:

- **Methodology**: the two tasks were executed on different machines, with the reason, and
  the statement that within each task both arms ran on identical hardware, so no
  comparison the hypothesis rests on spans two machines.
- **Results**: the compute table reports JNK3 wall clock separately and names the machine.
  No timing claim compares a JNK3 run with an Albuterol run.
- **Limitations**: the existing item on a single machine and software environment is
  extended to two, and states that a cross-machine score difference cannot be separated
  from a task difference, since each task ran on one machine only.

## Known ACEGEN bugs, which apply here too

The same commit carries the same two defects, both handled by `src/mine/seeded_acegen.py`
and neither by editing ACEGEN:

1. `scripts/reinforce/reinforce.py` imports `set_seed` and never calls it, so the seed has
   no effect.
2. `scripts/a2c/a2c.py` and `scripts/ppo/ppo.py` build their replay buffer with
   `prefetch=4`, drawing mini-batches in background threads that share the generator, so
   same-seed runs diverged. Removing the prefetching also changes behaviour: ACEGEN as
   shipped trains twice on the first batch and this study's version once.

Both are declared in `docs/experimental_design.md` section 12.4 and in the Methodology.

## The environment as actually built on CX3, 18 December 2026

Recorded because the install differed from the Mac in two ways that had to be corrected
before any JNK3 run, and because Criterion 3 asks for every difference explained.

- `$HOME/bioe70077/bioe70077-coursework`, branch `claude/project-thread-bfw58k`, the repo.
- `$HOME/bioe70077/acegen-open`, detached at `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`,
  the same commit as the Mac, installed editable with `--no-deps`.
- `$HOME/bioe70077/env`, a conda environment created with Miniforge3/24.11.3-0.

Two corrections, both made before the first run and both to make the cluster match the
Mac rather than to work around a check:

1. `import molscore` failed with `No module named 'six'`. The Mac has `six==1.17.0`, so
   that exact version was installed. `import acegen` had passed, which is why an earlier
   check reported the environment as working when it was not.
2. `python=3.11` resolved to 3.11.18 while every Albuterol run used 3.11.15. The
   harness's version check refused to start, which is correct behaviour. Python was
   downgraded to 3.11.15 rather than the check being relaxed.

Three MolScore warnings appear on every run and are expected, because they appear in
every Albuterol run's `console.log` on the Mac as well: `joblib`, `openeye` and `prolif`
are absent from both environments. The pandas `ChainedAssignmentError` raised inside
`molscore/manager.py` likewise appears 625 times in each Albuterol console log. Neither
is a cluster artefact.

## The login-node warm-up, 18 December 2026

MolScore's `LegacyQSAR` builds its own conda environment, `ms_molopt`, the first time a
JNK3 score is requested, and that build needs the internet. The login node has internet
and compute nodes are unverified, so the environment was built there first, by a
256-molecule run written to a scratch folder outside the repository:

```
ms_molopt successfully created
Launching server: mamba run -n ms_molopt python .../legacy_qsar_server.py
    --port 8000 --model_path .../molopt/jnk3.pkl --fp ECFP6 --nBits 2048
```

This is the first demonstration that JNK3 can be scored at all in this project. The run
carries no `run_id` in `results/run_index.csv`, supports no reported value, and its
timing is an indication only: the two `pilot` runs are what measure JNK3 wall clock, and
section 8 of the experimental design stays MISSING until they are logged.

## Submitting a block

`scripts/run_sweep.py` runs configs one after another in one process, which suits the
laptop. On the cluster each run is its own job, so the queue runs them in parallel and
one failure cannot take a block down. `scripts/submit_block.py` takes the same filters
and submits one `hpc/run_config.pbs` job per matching config:

```
python scripts/submit_block.py --condition default --task JNK3 --list
python scripts/submit_block.py --condition default --task JNK3
```

It imports the filtering and the already-logged check from `run_sweep.py` rather than
copying them, so the laptop and the cluster cannot drift apart on what counts as a run
still to do. A `run_id` already in the index with a status other than `complete` is
named and never resubmitted silently, for the same reason the laptop sweep names it: a
failed run is reported, not quietly repeated. `--max N` submits only the first N, for a
first batch while the queue's behaviour is still being learned.

A submitted job is not a completed run. The test of a finished block is
`scripts/verify.py`, not the absence of jobs from `qstat`.

## One job per node at a time, and why (19 December 2026)

JNK3 jobs must not be submitted so that two of them can start on the same compute node
within the same minute. Submit a JNK3 block with:

    python scripts/submit_block.py --condition tuning --task JNK3 --serial

`--serial` chains the jobs with `-W depend=afterany:<previous>`, so each waits for the one
before it to finish, whether it succeeded or not, and only one of our jobs ever runs. All
but the first sit in the queue as `H`.

The reason is a race in MolScore, not in anything this study wrote.
`molscore/scoring_functions/base.py` picks the scoring server's port with

    port = 8000
    while self._check_port(port):
        port += 1

and `_check_port` reports a port busy only once something is listening on it. A MolScore
server takes tens of seconds to come up, so two jobs starting on one node inside that
window both choose the same port and both launch a server there. One binds it; the
other's server process dies; both clients set `server_url` to that port; and the loser's
`_wait_for_server` readiness check still passes, because the winner is answering. The
loser then scores through a server it does not own and loses it the instant the winner
exits, which appears as `Connection refused` partway through the run. Four of the
thirty-two JNK3 tuning runs died this way on 19 December 2026. Three groups of surviving
runs shared an oracle too, and survived only because the owner happened to exit last.

Two consequences worth keeping in mind when reading any JNK3 result:

- Scores are not affected. The oracle is one `jnk3.pkl` model with fixed ECFP6 /
  2048-bit settings, called through a stateless POST per batch with the output directory
  supplied by the client. Two clients interleaved on one server get the same values as
  two clients on two servers.
- Wall clock from a run that shared an oracle carries a caveat, because sharing cannot
  be separated from node CPU contention. `a2c_jnk3_default_s101` and
  `a2c_jnk3_default_s102` shared one. The section 8.3 ratio does not use them: it comes
  from the two pilots, which ran alone.

Which port a run used is in its own log: `grep "port [0-9]*" results/raw/<run_id>/console.log`.
Grepping for `localhost:` finds only crashed runs, because that string is in the
traceback and nowhere else.

Exclusive nodes (`place=excl`) would also remove the race and were rejected. They hand
each run a whole node's cores, which changes torch's CPU thread count, and the
repeatability check in section 9.5 depends on that being constant.
