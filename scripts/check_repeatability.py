#!/usr/bin/env python3
"""Compare the two runs of a repeatability pair molecule by molecule.

Written by Claude (Anthropic) at my request. See AI_USE.md.

Section 12.4 of docs/experimental_design.md reports repeatability as a check: the same
seed must give the same molecules. This script is the evidence for that sentence. It
reads the scores file each run wrote under results/raw/<run_id>/ and compares the
generated molecules in order.

A score difference is NOT the measurement. Two runs at the same seed that differ are two
draws from the same distribution, so their scores would differ by chance and a score
comparison would buy nothing. Identical molecule sequences, in order, is the claim.

    python scripts/check_repeatability.py                 # every pair in the index
    python scripts/check_repeatability.py --pair reinforce_albuterol_repeat

Exit status is 0 when every pair matches its expectation and 1 when one does not, so the
check can be run as part of scripts/verify.py.
"""

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "results/raw"

# prefix -> (what the pair demonstrates, whether the two runs are expected to match)
PAIRS = {
    "reinforce_albuterol_repeat": (
        "REINFORCE repeats exactly once the seed is applied, which ACEGEN's own "
        "reinforce.py never does", True),
    "a2c_albuterol_repeat": (
        "A2C repeats exactly with prefetching off, which is how every main run was made",
        True),
    "a2c_albuterol_repeatprefetch": (
        "A2C does NOT repeat with ACEGEN's prefetching on: this is the negative control "
        "and the two runs are expected to differ", False),
    # Declared in Section 8.4 of docs/experimental_design.md, 21 December 2026. The three
    # pairs above are all on the Apple M4, so determinism was evidenced for the
    # Albuterol_similarity half of the study and for no run of the JNK3 half, which
    # carries the equivalence test. These two pairs are the same check on the cluster.
    "reinforce_jnk3_repeat": (
        "REINFORCE repeats exactly on the cluster as well as on the Apple M4, which "
        "extends the repeatability claim to the machine the JNK3 half was run on", True),
    "a2c_jnk3_repeat": (
        "A2C repeats exactly on the cluster with prefetching off, which is how every "
        "reported JNK3 run was made", True),
}


def molecules(run_id):
    """The molecules one run generated, in the order it generated them."""
    run_dir = RAW / run_id
    if not run_dir.is_dir():
        raise FileNotFoundError(f"no raw results for {run_id}: {run_dir} is missing")
    matches = sorted(run_dir.glob("acegen_*/scores.csv"))
    if len(matches) != 1:
        raise FileNotFoundError(
            f"{run_id}: expected one acegen_*/scores.csv, found {len(matches)}")
    frame = pd.read_csv(matches[0], index_col=0)
    column = next(
        (c for c in frame.columns if c.strip().lower() == "smiles"),
        next((c for c in frame.columns if frame[c].dtype == object), None),
    )
    if column is None:
        raise ValueError(f"{run_id}: {matches[0]} has no column of molecules")
    return frame[column].tolist(), column, matches[0]


def slot(prefix, number):
    """The completed run that fills one slot of a pair.

    A run_id is never reused, so a run that failed keeps its id in the index and the
    retry carries a suffix (a2c_albuterol_repeat1b_s901). The slot is therefore resolved
    from the index, taking the completed run, rather than assumed from the prefix.
    """
    index = ROOT / "results/run_index.csv"
    if not index.is_file():
        return f"{prefix}{number}_s901"
    rows = pd.read_csv(index, dtype=str)
    pattern = re.compile(rf"^{re.escape(prefix)}{number}[a-z]*_s901$")
    done = [r.run_id for r in rows.itertuples()
            if pattern.match(str(r.run_id)) and r.status == "complete"]
    if not done:
        return f"{prefix}{number}_s901"
    return done[-1]


def compare(prefix, claim, expect_match):
    first, second = slot(prefix, 1), slot(prefix, 2)
    try:
        a, column, path_a = molecules(first)
        b, _, _ = molecules(second)
    except (FileNotFoundError, ValueError) as error:
        print(f"{prefix}: NOT CHECKED. {error}")
        return None

    shared = min(len(a), len(b))
    same = sum(x == y for x, y in zip(a[:shared], b[:shared]))
    identical = len(a) == len(b) and same == shared
    verdict = "IDENTICAL" if identical else "DIFFERENT"
    agreed = "as expected" if identical == expect_match else "NOT AS EXPECTED"

    print(f"{prefix}")
    print(f"  runs:     {first} and {second}")
    print(f"  claim:    {claim}")
    print(f"  expected: {'identical' if expect_match else 'different'}")
    shown = path_a.relative_to(ROOT) if path_a.is_relative_to(ROOT) else path_a
    print(f"  compared: column '{column}' of {shown} and its pair")
    print(f"  counts:   {len(a)} and {len(b)} molecules")
    if shared:
        print(f"  agreement: {same} of {shared} positions match "
              f"({same / shared * 100:.2f}%)")
    else:
        print("  agreement: no molecules")
    if not identical:
        difference = next(
            (i for i, (x, y) in enumerate(zip(a[:shared], b[:shared])) if x != y), shared)
        print(f"  first difference at position {difference + 1}")
    print(f"  result:   {verdict}, {agreed}\n")
    return identical == expect_match


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", choices=sorted(PAIRS), help="check one pair only")
    args = parser.parse_args()

    wanted = [args.pair] if args.pair else sorted(PAIRS)
    outcomes = [compare(p, *PAIRS[p]) for p in wanted]

    checked = [o for o in outcomes if o is not None]
    if not checked:
        print("nothing checked: no pair has been run yet")
        return 1
    if all(checked):
        print(f"{len(checked)} of {len(wanted)} pairs checked, all as expected")
        return 0
    print(f"{sum(not o for o in checked)} pair(s) did NOT behave as expected")
    return 1


if __name__ == "__main__":
    sys.exit(main())
