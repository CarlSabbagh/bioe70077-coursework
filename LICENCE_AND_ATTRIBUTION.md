# Licence and attribution

Part 5 of the coursework requirements asks the supplementary folder to carry "a note of
licence and attribution for any reused material". This is that note. It is also the file
`scripts/make_supplementary.py` refuses to build the zip without.

## Attribution for reused material

- **ACEGEN**, Acellera, https://github.com/Acellera/acegen-open, **MIT licence**. Used at
  commit `1d3fb4196252dc3ef9042ee73ac58c7c600a36b5` and **not modified in place**. It is
  obtained separately rather than redistributed here, as Part 5 directs for large public
  material. Cited as Bou et al., "ACEGEN: Reinforcement Learning of Generative Chemical
  Agents for Drug Discovery", *Journal of Chemical Information and Modeling*, 2024.
- **The pretrained GRU prior** ships with ACEGEN and is used unchanged. It is the common
  starting point of every run reported, in both arms and both conditions.
- **MolScore** and **moleval**, installed as ACEGEN dependencies, supply the two benchmark
  objectives and the Top-10 AUC metric. `scripts/make_learning_curves.py` calls moleval's
  own `top_auc` rather than reimplementing it, so the metric in the figures is the
  published function and not a copy of it.
- **TorchRL** and **TensorDict**, on which ACEGEN is built.
- **rliable**, Google Research, https://github.com/google-research/rliable. The
  confidence-interval methodology follows Agarwal et al. and that library. The bootstrap
  in `scripts/make_figures.py` is our own implementation of the stratified procedure it
  describes, not a copy of its code; the seed is recorded in that file.
- **RDKit**, for the Bemis-Murcko scaffold decomposition and the ECFP4 fingerprints behind
  the behavioural comparison.

No other material is reused. Exact pinned versions of everything above are in
`requirements.txt`, and every run additionally records its own versions in
`results/raw/<run_id>/packages.txt`, so the match is verifiable per run rather than
asserted.

## What in this repository is our own work

`src/mine/` and `scripts/` are written for this coursework. `configs/`, `results/`,
`docs/`, `paper/` and `figures/` are produced by them. Section 3 of `README.md` and
Section 7.1 of the paper draw the same line in more detail. The one place our code reaches
into ACEGEN is `src/mine/seeded_acegen.py`, which wraps the shipped training scripts from
the outside and applies the two declared reproducibility fixes without editing any file of
theirs.

## Licence for our own code

<!-- OUTSTANDING, AND THE ONE DECISION IN THIS FILE THAT IS CS'S.

The repository has no licence of its own, so by default nobody may reuse the code in
src/mine/ or scripts/ at all, whatever the repository's visibility. That is a defensible
position and it is not a hard fail: the brief asks for a note of licence and attribution,
and the attribution above is complete.

If a licence is wanted, MIT is the natural choice, because ACEGEN is MIT and this work
wraps it, so the two are compatible with no further thought. Add a LICENSE file with the
MIT text and this year, and replace this comment with one sentence naming it.

Either way, decide it before the submission tag, because the tag is what a marker checks
out. -->

The code in `src/mine/` and `scripts/` is submitted for assessment. No licence is granted
for reuse beyond assessment at this time.
