# Matched hyperparameter tuning of REINFORCE and A2C on the MolOpt benchmark

Supplementary code and data for the BIOE70077 research paper. Carl Sabbagh, Imperial
College London.

This README is written for someone reproducing the work. Developer rules for this
repository are in `CLAUDE.md`; what the verifier checks is in `docs/verify.md`.

## 1. The coursework task

ACEGEN's published MolOpt results rank reinforcement learning algorithms for generative
molecular design, with each algorithm run at its own shipped configuration. Those
configurations are not matched. At the commit this work builds from, REINFORCE collects
128 molecules per batch and A2C 16, and the two differ further in Adam's epsilon, in
weight decay, and in whether experience replay is used at all.

The task is to ask whether the published Top-10 area under the curve advantage of A2C
over REINFORCE survives when both algorithms receive an identical tuning budget over the
four hyperparameters their implementations share. The hypothesis is stated once, in
`docs/experimental_design.md` section 2, and is not restated anywhere else in this
repository.

## 2. Source paper, repository and version

- Source paper: Bou et al., "ACEGEN: Reinforcement Learning of Generative Chemical
  Agents for Drug Discovery", *Journal of Chemical Information and Modeling*, 2024.
- Upstream repository: https://github.com/Acellera/acegen-open, MIT licence.
- **Version built from: commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`.** Every run
  records this hash in `results/run_index.csv`, and `src/mine/run_experiment.py` refuses
  to start if the installed ACEGEN tree does not match it or has been edited.

The benchmark objectives are provided by MolScore, and the Top-10 AUC metric is computed
by `moleval`, both of which ACEGEN installs as dependencies.

## 3. What is ours and what is inherited

**Inherited, and never edited in place.** ACEGEN's `reinforce.py`, `a2c.py`, their
shipped configuration files, the pretrained GRU prior, MolScore's objectives and
`moleval`'s metric. ACEGEN is installed outside this repository and is not redistributed
here.

**Ours, confined to `src/mine/` and `scripts/`.**

| File | What it does |
|---|---|
| `src/mine/run_experiment.py` | Runs one experiment from one committed config, checks the installed ACEGEN tree and the recorded versions, computes Top-10 AUC, appends one row to the run index and one dated stub to the lab notebook |
| `src/mine/seeded_acegen.py` | Starts an ACEGEN script with the seed applied and, by default, without buffer prefetching, so a run repeats from its seed. Patches nothing on disk |
| `scripts/make_configs.py` | Generates all 102 committed configuration files from the protocol, including the single recorded tuning draw |
| `scripts/run_sweep.py` | Feeds configs to `run_experiment.py`, skips anything already logged, resumable |
| `scripts/submit_block.py` | The cluster counterpart: one PBS job per config, same filtering, submits only |
| `scripts/select_tuned_config.py` | Applies the selection rule to logged tuning trials, prints the spread, writes the selected configs, refuses on a partial sweep |
| `scripts/check_repeatability.py` | Compares each same-seed pair molecule by molecule and reports the first disagreement |
| `scripts/behavioural_overlap.py` | Computes the five behavioural metrics of the second layer from the saved molecules, writing per-pair and per-run tables |
| `scripts/verify.py` | Checks the run index, the configs, the budgets and the figures before a commit |

The two modifications to ACEGEN's behaviour, both applied through the wrapper rather
than by editing ACEGEN, are declared in `docs/experimental_design.md` section 12.4 and in
the paper's Methodology: the seed is applied for REINFORCE, which ACEGEN's script does
not do at this commit, and A2C's buffer is built without prefetching, which makes
same-seed runs repeat. The second has a declared consequence: with prefetching, A2C
trains twice on the first batch; without it, every batch is used once.

## 4. Installation and exact package versions

ACEGEN is installed outside this repository and this repository is run with ACEGEN's own
interpreter.

```
git clone https://github.com/Acellera/acegen-open ~/acegen-open
cd ~/acegen-open
git checkout 1d3fb4196252dc3ef9042ee73ac58c7c600a36b5
uv sync                      # ACEGEN commits a uv.lock; use it
```

Then clone this repository anywhere and run everything with that interpreter. Every
command in this README calls it `$PY`, so set that variable once, in the shell you will
use:

```
git clone https://github.com/CarlSabbagh/bioe70077-coursework
cd bioe70077-coursework
export PY=~/acegen-open/.venv/bin/python     # every command below uses this
$PY scripts/verify.py
```

`verify.py` is the right first command: it reads the run index, the configs and the
figures and reports anything that does not hold together. It runs no experiment.

The exact versions recorded for every run reported in the paper are in
`requirements.txt` and in every row of `results/run_index.csv`:

| Package | Version |
|---|---|
| Python | 3.11.15 |
| torch | 2.11.0 |
| torchrl | 0.11.1 |
| tensordict | 0.11.0 |
| rdkit | 2026.9.1 |
| acegen | 1.1 at commit `1d3fb419...` |

`run_experiment.py` compares the installed versions with the versions written in the
config and refuses to run if they differ, so a run cannot silently be made with a
different stack from the one it claims.

On macOS there is no bare `python` on the path. Every command in this README therefore
names the interpreter explicitly.

## 5. Data and environment setup

No dataset is downloaded or stored. The generator starts from the pretrained GRU prior
that ships with ACEGEN, and every molecule evaluated is generated during the run and
scored by MolScore. Nothing external needs to be fetched and no link to external storage
is required.

Two objectives are used, both from the MolOpt benchmark: `MolOpt:Albuterol_similarity`
and `MolOpt:JNK3`. **JNK3 cannot be run on Apple silicon**, because its scoring model
requires packages with no build for that platform; it requires a Linux machine. The
Albuterol objective runs on either.

## 6. Commands to run the baseline and the experiment

Every run is defined by a committed configuration file in `configs/`, one file per run,
each naming its seed and every hyperparameter. No experiment is ever run from one-off
command-line flags. The commands use the `$PY` set in Section 4.

**The baseline, which is also the reproduction of the published result.** Five seeds,
101 to 105, per algorithm, at ACEGEN's shipped settings:

```
$PY scripts/run_sweep.py --condition default --task albuterol
```

**The tuning sweep.** Eight configurations per arm, drawn once under sampler seed 7 and
recorded in `configs/tuning/draw_seed7.yaml`, each at tuning seeds 201 and 202, which are
disjoint from the reported seeds:

```
$PY scripts/run_sweep.py --condition tuning --algorithm reinforce --task albuterol
$PY scripts/run_sweep.py --condition tuning --algorithm a2c       --task albuterol
$PY scripts/select_tuned_config.py --algorithm reinforce --task albuterol --write
$PY scripts/select_tuned_config.py --algorithm a2c       --task albuterol --write
```

**The tuned condition**, five seeds per arm at the selected configurations:

```
$PY scripts/run_sweep.py --condition tuned --task albuterol
```

**The declared ablation and diagnostic**, each changing exactly one thing from its
reference condition:

```
$PY scripts/run_sweep.py --condition ablation_noreplay --task albuterol
$PY scripts/run_sweep.py --condition diag_prefetch --algorithm a2c --task albuterol
```

**The repeatability check**, three same-seed pairs at seed 901, the third being a
negative control that is expected to differ:

```
$PY scripts/run_sweep.py --condition repeat_check --task albuterol
$PY scripts/check_repeatability.py
```

**The behavioural comparison**, which performs no runs and reads only the molecules
already saved:

```
$PY scripts/behavioural_overlap.py --condition default
```

It writes `results/behavioural_overlap.csv`, one row per run pair, and
`results/behavioural_per_run.csv`, one row per run.

**The JNK3 half, on the cluster.** JNK3 cannot be scored on Apple silicon, so these runs
were submitted on Imperial College London's CX3 through PBS. `scripts/submit_block.py`
imports `run_sweep.py`'s filtering, so the laptop and the cluster cannot disagree about
what is still to run, and submits one job per matching configuration:

```
python scripts/submit_block.py --condition default --task JNK3
python scripts/submit_block.py --condition tuning  --task JNK3
python scripts/select_tuned_config.py --algorithm reinforce --task jnk3 --write
python scripts/select_tuned_config.py --algorithm a2c       --task jnk3 --write
python scripts/submit_block.py --condition tuned   --task JNK3
python scripts/submit_block.py --condition ablation_noreplay       --task JNK3
python scripts/submit_block.py --condition ablation_noreplay_tuned --task JNK3
python scripts/submit_block.py --condition repeat_check --task JNK3
```

A single configuration can be run directly with
`qsub -v CONFIG=configs/<name>.yaml hpc/run_config.pbs`, and `hpc/smoke.pbs` runs a short
job that proves the environment before a block is submitted. The cluster environment, the
pinned package versions and the reason the jobs are CPU-only are in `docs/hpc.md`. The
JNK3 scoring environment must be built on the login node before any job is submitted,
because it is created on first use.

**The behavioural comparison on JNK3**, which performs no runs:

```
$PY scripts/behavioural_overlap.py --condition default --task jnk3
```

**The budget-insensitive summary of Results 9.12**, which also performs no runs:

```
$PY scripts/metric_robustness.py
```

Add `--list` to any `run_sweep.py` or `submit_block.py` command to see what it would run
without running it. Every command is resumable: a run already in the index is skipped.

## 7. Expected runtime and the hardware it was measured on

The study ran on two machines, because JNK3 cannot be scored on Apple silicon. Within each
objective both arms ran on identical hardware, so no comparison reported in the paper
crosses machines. Every figure below comes from the wall-clock column of
`results/run_index.csv`; medians are over the completed runs of a block and a failed run
is counted in the run count and in the block total.

**Albuterol_similarity: Apple M4, 16 GB, macOS 15.6, trained on the CPU.**

| Block | Runs | Median per run | Block total |
|---|---|---|---|
| REINFORCE default | 5 | 158 s | 0.22 h |
| A2C default | 5 | 855 s | 1.17 h |
| REINFORCE tuning | 16 | 275 s | 1.45 h |
| A2C tuning | 16 | 598 s | 2.90 h |
| REINFORCE ablation, replay removed | 5 | 126 s | 0.18 h |
| REINFORCE ablation, replay removed, tuned | 5 | 2048 s | 2.00 h |
| A2C diagnostic, prefetching restored | 5 | 830 s | 1.15 h |
| REINFORCE tuned | 5 | 5741 s | 6.63 h |
| A2C tuned | 5 | 514 s | 7.38 h |
| REINFORCE repeatability check, seed 901 | 2 | 172 s | 0.10 h |
| A2C repeatability check, seed 901 | 5 | 897 s | 1.22 h |
| Pilots | 2 | 498 s | 0.28 h |
| A2C given the hill-climbing replay, tuned | 6 | 4706 s | 7.97 h |
| Albuterol total, 82 logged runs, 80 complete | | | 32.63 h |

**JNK3: Imperial College London CX3, x86_64, four cores and 16 GB per job, CPU only.**

| Block | Runs | Median per run | Block total |
|---|---|---|---|
| REINFORCE default | 5 | 1552 s | 2.73 h |
| A2C default | 5 | 5603 s | 8.36 h |
| REINFORCE tuning | 19 | 2258 s | 12.43 h |
| A2C tuning | 17 | 4598 s | 21.33 h |
| REINFORCE ablation, replay removed | 5 | 1478 s | 2.08 h |
| REINFORCE ablation, replay removed, tuned | 5 | 1894 s | 2.82 h |
| REINFORCE tuned | 5 | 2461 s | 4.05 h |
| A2C tuned | 5 | 4516 s | 6.41 h |
| REINFORCE repeatability check, seed 901 | 2 | 1823 s | 1.01 h |
| A2C repeatability check, seed 901 | 2 | 7781 s | 4.32 h |
| Pilots | 2 | 4522 s | 2.51 h |
| JNK3 total, 72 logged runs, 68 complete | | | 68.05 h |

A2C takes longer than REINFORCE at the same molecule budget. ACEGEN ships A2C at 16
molecules per batch against REINFORCE's 128, so an equal molecule budget is not an equal
wall clock.

Two blocks are excluded from per-run timing claims. The Albuterol tuned block is
anomalous: the same configuration took 290 s per run in the tuning sweep and a median of
5741 s per run in the tuned block, while the scores agree with the same configurations at
the tuning seeds. The cause is not established and is recorded as unknown in
`docs/experimental_design.md` section 8 and in `docs/lab_notebook.md`. On the cluster,
wall clock varies by a factor of 2.31 between same-seed runs that differ in nothing, so
cluster wall clock measures contention as much as work.

## 8. Regenerating every figure and table

The paper's three figures come from three commands. Figure 1, the headline panel for
Albuterol_similarity, comes from the run index alone, together with its JNK3 counterpart,
which is Figure S12 of the supplement:

    $PY scripts/make_figures.py
    $PY scripts/make_figures.py --task jnk3

It writes `figures/fig1_headline.pdf`, which is Figure 1 of the paper, and
`figures/fig1_headline_jnk3.pdf`, which is Figure S12, and `figures/fig2_sensitivity.pdf`,
`figures/fig2_sensitivity_jnk3.pdf`, `figures/fig3_ablation.pdf` and
`figures/fig3_ablation_jnk3.pdf`, which are Figures S1, S2, S10 and S3 of
`docs/supplementary_tables.md`. It prints to the terminal every value it
plotted: each cell's mean, its 95 per cent stratified bootstrap interval, its standard
deviation, the differences between conditions with their intervals, and the run_ids behind
every cell. That printed table is the source of every value in Table 1 of the paper and in
Table S28 of the supplement, so a figure and the text cannot drift apart. It is also the ONLY place a bootstrap interval is
computed: every script here reads its intervals from this output rather than resampling
again, because the resampling advances one generator and a different visiting order moves
the endpoints in the third decimal.

The learning curves read the generated molecules rather than the index, so they have a
command of their own:

    $PY scripts/make_learning_curves.py
    $PY scripts/make_learning_curves.py --task jnk3

It writes `figures/fig7_learning.pdf`, which is Figure 2 of the paper, and
`figures/fig7_learning_jnk3.pdf`, which is Figure S11. It prints each curve's endpoint,
which must equal that cell's tabulated Top-10 AUC.

The remaining supplementary figures and tables:

    $PY scripts/make_seed_figures.py            # Figures S4, S6, S8, S29
    $PY scripts/make_seed_figures.py --task jnk3 # Figures S5, S7, S9 and
                                                                          # figures/fig8_equivalence_jnk3.pdf,
                                                                          # Figure 3 of the paper
    $PY scripts/make_settings_table.py          # Table S16
    $PY scripts/make_cell_summary.py            # Table S17

The resampling is seeded (`BOOTSTRAP_SEED` in the script), so the intervals are
identical on every run and on any machine. The script reads only
`results/run_index.csv`. It reads nothing under `results/raw/` and runs no experiment,
so it is safe to run at any time and cannot alter a logged result.

Output is PDF, because this repository requires vector figures. If a raster copy is
wanted for a slide, change the file extensions in `main()`; do not redraw a figure by
hand.

The repeatability check of Section 7.5 of the paper is produced separately, because it
reads the generated molecules rather than the index:

    $PY scripts/check_repeatability.py

## 9. Known limitations

- The comparison establishes parity over the four hyperparameters both implementations
  share, not over the full space each exposes. Six of A2C's hyperparameters have no
  counterpart in REINFORCE's implementation and stay at their shipped values.
- The two algorithms differ as shipped by more than a learned baseline, including
  REINFORCE's experience replay, which A2C's implementation does not provide. The replay
  experiments measure that confound from both directions rather than leaving it
  unquantified: removed from REINFORCE, and added to A2C through a wrapper.
- The published A2C cell did not reproduce on either objective and the reason is not
  established. The candidates are bounded in `docs/experimental_design.md` section 12.5.
  Two have been tested and eliminated, the asynchronous batch collection by the
  prefetching diagnostic and the published-era source code by a file-level comparison
  against tag `1.0` of acegen-open, recorded in section 12.10. Of those left, the GPU
  candidate is testable on the cluster and was deliberately not tested, for the reason
  given in section 12.5, and the 2024 library stack cannot be installed under ACEGEN's
  own lock file at this commit.
- Eight configurations over four dimensions is a thin search, and every configuration
  varies all four at once, so no claim about any single hyperparameter can be made from
  it.
- Each objective was executed on one machine in one software environment, and the two
  objectives on different machines, so a difference between objectives cannot be
  separated from a difference between machines. Within an objective both arms ran on
  identical hardware, so no reported comparison crosses machines.
- The matched-tuning half of the hypothesis is tested on Albuterol_similarity alone. JNK3
  carries the reproduction at shipped settings, the equivalence test under matched tuning
  and the replay ablation at both step sizes, but its tuning sweep was not repeated at a
  second budget.

## 10. Generative AI and collaboration

I used Claude, most recently Claude Opus 5 (Anthropic, https://claude.ai), and Claude
Code 2.1.332 (Anthropic, https://claude.com/claude-code), to learn the theory, to write
the experimental harness and the analysis and figure scripts, and to draft and revise the
paper. Every tool, agent, plugin, connector and skill is disclosed separately in
`AI_USE.md`, with its name and version, its publisher, its URL and the part of the work it
contributed to. That file is appended to as tools are used rather than written at the end.

Every experimental result reported in the paper comes from a run performed by the author
and is traceable to a raw result and a run identifier in `results/run_index.csv`.

This is individual coursework and there is no collaboration to declare.

## 11. Citation and licence for reused material

- ACEGEN, Acellera, https://github.com/Acellera/acegen-open, MIT licence. Used unchanged
  at commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5`, obtained separately and not
  redistributed here. Cited as Bou et al., *J. Chem. Inf. Model.*, 2024.
- MolScore and `moleval`, installed as ACEGEN dependencies, used for the benchmark
  objectives and the Top-10 AUC metric.
- The confidence-interval methodology follows Agarwal et al. and the `rliable` library,
  https://github.com/google-research/rliable.
- The pretrained GRU prior ships with ACEGEN and is used unchanged.

- Our own code, everything in `src/mine/` and `scripts/`, is released under the MIT
  licence in `LICENSE`, chosen because ACEGEN is MIT and this work wraps it unchanged.
  `LICENCE_AND_ATTRIBUTION.md` carries the full note.

## Repository layout

    configs/        one YAML per run, 102 files. TEMPLATE_config.yaml is the pattern
    src/mine/       our code. ACEGEN is never edited in place
    scripts/        sweeps, selection, repeatability, verification, figures
    results/
      run_index.csv one row per run, including failed ones
      raw/<run_id>/ raw outputs and full logs
    figures/        vector only, PDF or SVG, each generated by a script
    paper/          the manuscript
    docs/
      experimental_design.md  written and committed before the experiments
      reproduction_target.md  the reproduction claim and its match rule
      lab_notebook.md         dated entries, including what did not work
      readme_checklist.md     the eleven items the brief requires here
      verify.md               what scripts/verify.py checks
    AI_USE.md       disclosure log, appended as tools are used
    CLAUDE.md       standing rules for this repository

## Submission

The repository is linked on the paper's first page and must be accessible without a
login from the deadline until marks return. The paper itself stays out of the public
repository until marked. The submitted commit, tag or release is named in the paper.
