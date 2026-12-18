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

Then clone this repository anywhere and run everything with that interpreter:

```
git clone https://github.com/CarlSabbagh/bioe70077-coursework
cd bioe70077-coursework
~/acegen-open/.venv/bin/python scripts/verify.py
```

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
command-line flags. Let `PY=~/acegen-open/.venv/bin/python`.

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

Add `--list` to any `run_sweep.py` command to see what it would run without running it.
Every command is resumable: a run already in the index is skipped.

## 7. Expected runtime and the hardware it was measured on

Measured on an Apple M4 with 16 GB of memory under macOS 15.6, trained on the CPU, from
the wall-clock column of `results/run_index.csv`.

| Block | Runs | Median per run | Block total |
|---|---|---|---|
| REINFORCE default | 5 | 158 s | 0.22 h |
| A2C default | 5 | 855 s | 1.17 h |
| REINFORCE tuning | 16 | 275 s | 1.45 h |
| A2C tuning | 16 | 598 s | 2.90 h |
| REINFORCE ablation | 5 | 126 s | 0.18 h |
| A2C diagnostic | 5 | 830 s | 1.15 h |
| REINFORCE tuned | 5 | 5741 s | 6.63 h |
| A2C tuned | 5 | 514 s | 7.38 h |
| REINFORCE repeatability check, seed 901 | 2 | 171.7 s | 0.10 h |
| A2C repeatability check, seed 901 | 5 | 897.3 s | 1.22 h |
| Albuterol total, 71 logged runs | | | 22.66 h |

A2C takes longer than REINFORCE for the same molecule budget because ACEGEN ships it at
16 molecules per batch against REINFORCE's 128, so an equal molecule budget is not an
equal wall clock.

The tuned block is anomalous and is excluded from per-run timing claims: the same
configuration took 290 s per run in the tuning sweep and a median of 5741 s per run in
the tuned block. The scores in that block agree with the same configurations at the
tuning seeds. The cause is not established and is recorded as unknown in
`docs/experimental_design.md` section 8 and in `docs/lab_notebook.md`.

## 8. Regenerating every figure and table

Every figure in the paper is produced by one command, from the run index alone:

    $ACEGEN_DIR/.venv/bin/python scripts/make_figures.py

It writes `figures/fig1_headline.pdf`, `figures/fig2_sensitivity.pdf` and
`figures/fig3_ablation.pdf`, and prints to the terminal every value it plotted: each
cell's mean, its 95 per cent stratified bootstrap interval, its standard deviation, the
differences between conditions with their intervals, and the run_ids behind every cell.
That printed table is the source of the numbers in the paper's tables, so a figure and
the text cannot drift apart.

The resampling is seeded (`BOOTSTRAP_SEED` in the script), so the intervals are
identical on every run and on any machine. The script reads only
`results/run_index.csv`. It reads nothing under `results/raw/` and runs no experiment,
so it is safe to run at any time and cannot alter a logged result.

Output is PDF, because this repository requires vector figures. If a raster copy is
wanted for a slide, change the file extensions in `main()`; do not redraw a figure by
hand.

The repeatability check of Section 9.5 of the paper is produced separately, because it
reads the generated molecules rather than the index:

    $ACEGEN_DIR/.venv/bin/python scripts/check_repeatability.py

## 9. Known limitations

- The comparison establishes parity over the four hyperparameters both implementations
  share, not over the full space each exposes. Six of A2C's hyperparameters have no
  counterpart in REINFORCE's implementation and stay at their shipped values.
- The two algorithms differ as shipped by more than a learned baseline, including
  REINFORCE's experience replay, for which A2C's implementation has no branch at all.
  The replay ablation measures the size of that confound rather than leaving it
  unquantified.
- One of the two published Albuterol cells did not reproduce on this hardware and the
  reason is not established. The candidates are bounded in
  `docs/experimental_design.md` section 12.5 and none of the remaining ones can be
  tested on the hardware available.
- Eight configurations over four dimensions is a thin search, and every configuration
  varies all four at once, so no claim about any single hyperparameter can be made from
  it.
- All runs were executed on one machine in one software environment.
- At the time of writing, no JNK3 run exists, so the control half of the study is not
  present.

## 10. Generative AI and collaboration

Generative AI was used throughout this work and is disclosed in full in `AI_USE.md`,
which records for each tool its name and version, its publisher, its URL and the part of
the work it contributed to, and which is appended to as tools are used rather than
written at the end.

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

<!-- OUTSTANDING FOR CS: this repository has no LICENCE file of its own. One is needed
for the "note of licence and attribution" the supplementary folder requires, and the
choice of licence for your own code is yours. -->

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
