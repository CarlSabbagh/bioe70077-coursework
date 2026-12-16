# What scripts/verify.py checks

Moved out of README.md on 16 December 2026. README.md is now the submission README the
brief requires, written for a marker reproducing the work, and this developer detail
would have buried the eleven items that README has to carry.

## What verify.py checks

- The run index parses and has no duplicate run_ids
- Every run has a raw output directory and an existing config file
- Every run records seed, algorithm, task, condition, budget, status, hardware,
  wall clock, metric_name and metric_value, the software stack CLAUDE.md names
  (torch, torchrl, tensordict, rdkit, python, acegen_version) and the ACEGEN
  commit. trial_id and budget_difference are columns but may be blank: trial_id
  is empty for main runs, and budget_difference is empty whenever budgets match
- metric_value is required only of a run that scored. A run whose status says it
  did not finish (failed, error, crashed, killed, oom, timeout, aborted,
  inconclusive) may leave it blank, so a failed run can be logged honestly
  rather than carrying an invented number. status itself must be one of those
  or one of ok, complete, completed, success, done: an unrecognised status is
  treated as a scoring run, so a typo cannot excuse a missing metric_value
- The index header carries every column, optional ones included, so a dropped
  column is caught before any run is logged
- Both sides of the task pair have runs. Albuterol is the test, JNK3 the control
- Budgets match within a group, or the difference is declared in
  budget_difference. Main runs and tuning trials are checked apart, since the
  training budget and the per-trial budget are different quantities. A declared
  difference passes with a note reminding you it has to reach the paper
- The experimental design was written before runs were logged
- The ACEGEN commit hash is recorded: every tracked text file is scanned for the
  placeholder, and each file still carrying it is named. Outside a git checkout, as
  in the supplementary zip, it walks the tree instead and says so
- requirements.txt pins at least one exact version. Unpinned entries are listed as a
  note, since the brief asks the submission README for exact package versions
- No bitmap figures, and every figure has a generating script

It exits non-zero until two things are done: the ACEGEN commit hash replaces the
placeholder everywhere it appears, and requirements.txt carries at least one exact
pin. Both failures are intentional markers of work outstanding. The commit is a
mandatory item under Criterion 2.

The pin check is a floor, not a guarantee. It fails only when nothing is pinned, so a
single pinned line clears it while bare names remain unpinned. Item 4 of the eleven
the brief requires in the README asks for exact versions throughout, so a green
verifier does not mean that item is met. See docs/readme_checklist.md.
