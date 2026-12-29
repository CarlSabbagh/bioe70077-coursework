#!/usr/bin/env python3
"""Build the settings-provenance table from the committed configuration files.

Lab 8 of this module teaches this table first, and states what it is for: "A paper must
report every setting that affects a result, so that a reader never has to guess one", with
one column per source and a mark against every value that differs from the source paper's.
Its own words on why: "A setting chosen for one problem does not carry over to another, so
a paper must report the value that it used."

This study's counterpart has four columns, because the comparison it reports is between two
shipped configurations rather than between three implementations of one algorithm:

    as shipped, REINFORCE | as shipped, A2C | tuned, REINFORCE | tuned, A2C

The shipped columns are ACEGEN's own `config_denovo.yaml` for each arm at commit
1d3fb4196252dc3ef9042ee73ac58c7c600a36b5, which is what the default condition runs
unchanged; the tuned columns are the configurations selected by the matched protocol. A
dagger marks a setting whose two shipped values differ, which is the documented basis of
the coursework task.

Every value is read from the committed configs, never typed here, so the table cannot
disagree with what was run. Output is Markdown on stdout.

Usage:  python3 scripts/make_settings_table.py > /tmp/settings.md
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIGS = ROOT / "configs"

# One representative run per column. Seed 101 throughout: every setting except the seed is
# identical across the five seeds of a block, which scripts/verify.py checks.
COLUMNS = [
    ("as shipped, REINFORCE", "reinforce_albuterol_default_s101"),
    ("as shipped, A2C", "a2c_albuterol_default_s101"),
    ("tuned, REINFORCE", "reinforce_albuterol_tuned_s101"),
    ("tuned, A2C", "a2c_albuterol_tuned_s101"),
]

# Printed in this order. The four shared settings first, because those are the ones the
# tuning protocol varies and the ones the paper's parity claim is about.
ORDER = [
    "total_smiles", "model",
    "num_envs", "lr", "eps", "weight_decay",
    "experience_replay", "replay_buffer_size", "replay_batch_size",
    "shared_nets", "gamma", "lmbda", "critic_coef", "entropy_coef", "kl_coef",
    "mini_batch_size", "max_grad_norm",
]


def read_acegen_block(run_id):
    """The acegen: block of one config, as text, without pyyaml.

    The harness writes these files, so the block is a flat two-space-indented mapping and
    needs no general YAML parser. Anything unexpected is reported rather than guessed.
    """
    path = CONFIGS / f"{run_id}.yaml"
    if not path.is_file():
        raise SystemExit(f"missing config: {path}")
    values, inside = {}, False
    for line in path.read_text().splitlines():
        if line.startswith("acegen:"):
            inside = True
            continue
        if inside:
            if line and not line.startswith("  "):
                break
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if ":" not in s:
                raise SystemExit(f"{path.name}: cannot read line {s!r}")
            k, v = s.split(":", 1)
            values[k.strip()] = v.strip()
    if not values:
        raise SystemExit(f"{path.name}: no acegen block")
    return values


def main() -> int:
    cols = [(label, read_acegen_block(run_id)) for label, run_id in COLUMNS]
    keys = [k for k in ORDER if any(k in v for _, v in cols)]
    unknown = sorted({k for _, v in cols for k in v} - set(ORDER) - {"seed", "molscore_mode",
                                                                   "molscore_task"})
    if unknown:
        raise SystemExit(f"settings not in ORDER, add them: {unknown}")

    print("| Setting | " + " | ".join(label for label, _ in cols) + " |")
    print("|---|" + "---|" * len(cols))
    for k in keys:
        cells = [v.get(k, "n/a") for _, v in cols]
        # A dagger only where both arms have the setting and their shipped values
        # differ: that is the task's documented basis. A setting one arm does not
        # have at all is already marked by its own n/a and is a structural
        # difference rather than a different choice of value.
        both_have = "n/a" not in (cells[0], cells[1])
        mark = " †" if both_have and cells[0] != cells[1] else ""
        print(f"| `{k}`{mark} | " + " | ".join(cells) + " |")

    print()
    print("`n/a` marks a setting the other arm's implementation does not have.")
    print("† marks a setting whose two shipped values differ.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
