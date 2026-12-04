# README checklist

The eleven items the submission README must contain, so it can be built against a list
rather than remembered.

Source: Coursework Brief v1.0, Section 10, "What to submit, and how to make it
reproducible", printed pages 7-8. The brief introduces the list by saying the README is
the most important file in the supplementary folder, then gives eleven bullets.

Four things worth knowing before using this list:

- "must" is the brief's own term for a mandatory, assessed requirement (Section 1).
  These eleven are not suggestions.
- The README is marked under Criterion 5, Writing and reproducibility (Section 12),
  alongside the supplementary folder and the repository.
- The acceptance test the brief sets: markers are not expected to reconstruct missing
  instructions or guess how to run the code, and any step the README does not explain
  is treated as not reproducible. Section 7 adds the audit: could someone follow the
  README and regenerate the key figure? If not, fix the README, not the claim.
- Taken from version 1.0. The brief says amendments are announced on Canvas, so check
  this list against any later version before submitting.

Items are paraphrased, in the brief's order. For exact wording, read Section 10.

Scope: this file tracks requirements and points at where each one will come from. It
contains no README prose. Drafting the README text itself sits with the Claude Project,
per the division of labour in CLAUDE.md.

---

## The eleven items

- [ ] **1. The coursework task** — TODO
  - The specific, testable question the project answers.
  - Where from: CLAUDE.md states the task; docs/experimental_design.md section 1 is
    still MISSING.

- [ ] **2. The source paper and repository, with the version built from** — TODO
  - [ ] the source paper, correctly cited
  - [ ] the repository
  - [ ] the exact commit, tag or release built from
  - Where from: both CLAUDE.md and README.md still carry the ACEGEN-commit
    placeholder. scripts/verify.py scans every tracked text file for it and names each
    file that still has one, so filling only CLAUDE.md no longer passes the verifier.

- [ ] **3. A clear account of own contribution, separated from inherited code** — TODO
  - [ ] what the contribution is
  - [ ] how it is kept separate from inherited ACEGEN code
  - Where from: src/mine/ is the separation convention set in CLAUDE.md; it is empty
    except for .gitkeep.

- [ ] **4. Installation instructions and exact package versions** — TODO
  - [ ] installation instructions
  - [ ] exact versions, not ranges
  - Where from: requirements.txt is currently comments only, no pins. CLAUDE.md says
    ACEGEN ships a uv.lock and to use it, and lists torch, torchrl, tensordict, rdkit,
    Python and acegen as the versions to record.
  - Caution: scripts/verify.py fails only when nothing at all is pinned, so one pinned
    line clears it while bare names remain. It lists unpinned entries as a note.
    Clearing the verifier is not the same as satisfying this item.

- [ ] **5. Data or environment setup** — TODO
  - [ ] the setup steps
  - [ ] a working link to wherever the data lives, if it is not in the folder
  - Where from: nothing recorded yet. The brief says not to ship large datasets or
    checkpoints in the folder, but to link them from the README.

- [ ] **6. The commands to run both the baseline and the proposed experiment** — TODO
  - [ ] the baseline command
  - [ ] the proposed experiment's command
  - [ ] the hyperparameters used
  - [ ] the seeds used
  - Where from: configs/ holds only TEMPLATE_config.yaml. CLAUDE.md forbids one-off CLI
    flags, so the commands must point at config files.

- [ ] **7. Expected runtime and the hardware it was measured on** — TODO
  - [ ] expected runtime
  - [ ] the hardware that runtime was measured on
  - Where from: results/run_index.csv has wall_clock_s and hardware columns and no rows
    yet.

- [ ] **8. Instructions for regenerating every figure and table from the raw results** — TODO
  - [ ] every figure
  - [ ] every table
  - [ ] regenerated from results/raw/, not from intermediate summaries
  - Where from: scripts/ holds only verify.py; figures/ is empty. CLAUDE.md requires
    each figure to be produced by a script in scripts/.

- [ ] **9. Known limitations** — TODO
  - What the study does not establish, stated in the README as well as the paper.

- [ ] **10. Generative AI acknowledgement and any collaboration statement** — TODO
  - [ ] the generative AI acknowledgement
  - [ ] the collaboration statement, or an explicit statement that there was none
  - Where from: AI_USE.md is this repo's running log. It does not by itself satisfy
    this item: Section 10 asks for the acknowledgement in the README. Its placeholders
    (<version>, <purpose>, <date>) are unfilled.

- [ ] **11. Citation and licence information for anything reused** — TODO
  - [ ] citation for reused material
  - [ ] licence for reused material
  - Where from: ACEGEN is MIT, recorded in CLAUDE.md and README.md. This repo has no
    LICENSE file of its own yet.

---

Eleven top-level items, all TODO. Sub-boxes are the qualifying clauses, split out so a
paraphrase does not quietly drop one.
