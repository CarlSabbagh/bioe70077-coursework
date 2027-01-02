#!/usr/bin/env python3
"""Build the supplementary folder the brief asks for, as a zip, from the repository.

Part 5 of the coursework requirements names the contents exactly:

    FirstName_LastName_supplementary.zip containing README.md, src/, configs/, scripts/,
    results/raw/, figures/, requirements.txt or environment.yml, and a note of licence and
    attribution for any reused material.

It also says not to include large public datasets or model checkpoints, and to link to them
instead. ACEGEN is therefore not bundled: it is obtained from its own repository at the
commit recorded in the README.

Everything here is a copy of what is already committed. The zip is a build artefact and is
not itself committed, so it cannot drift from the repository: run this script again and it
is rebuilt from whatever is in the tree.

Usage:  python3 scripts/make_supplementary.py [--out DIR]
"""

import argparse
import hashlib
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "Carl_Sabbagh_supplementary.zip"

# Part 5's list, in its order. A missing required entry is a failure, not a warning: the
# supplementary folder is one of the ten mandatory items and a missing one drops
# Criterion 5 to the lowest band.
REQUIRED_DIRS = ["src", "configs", "scripts", "results/raw", "figures"]
REQUIRED_FILES = ["README.md", "requirements.txt", "LICENCE_AND_ATTRIBUTION.md", "LICENSE"]

# Carried as well, because they are what makes the results checkable rather than merely
# present: the run index every number traces to, the design the runs were declared in, the
# notebook, the AI disclosure, the citation audit and the supplementary tables.
EXTRA_FILES = [
    "results/run_index.csv",
    "AI_USE.md",
    "CLAUDE.md",
]
EXTRA_DIRS = ["docs"]

SKIP_SUFFIXES = {".pyc"}
SKIP_NAMES = {".DS_Store", "__pycache__"}


def wanted(path: Path) -> bool:
    if path.suffix in SKIP_SUFFIXES:
        return False
    return not any(part in SKIP_NAMES for part in path.parts)


def collect():
    missing, files = [], []
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        (files if p.is_file() else missing).append(rel if p.is_file() else rel)
        if not p.is_file():
            files.pop()
    for rel in REQUIRED_DIRS:
        p = ROOT / rel
        if not p.is_dir():
            missing.append(rel + "/")
            continue
        found = [q for q in sorted(p.rglob("*")) if q.is_file() and wanted(q)]
        if not found:
            missing.append(rel + "/ (present but empty)")
        files.extend(str(q.relative_to(ROOT)) for q in found)
    for rel in EXTRA_FILES:
        if (ROOT / rel).is_file():
            files.append(rel)
    for rel in EXTRA_DIRS:
        p = ROOT / rel
        if p.is_dir():
            files.extend(
                str(q.relative_to(ROOT))
                for q in sorted(p.rglob("*"))
                if q.is_file() and wanted(q)
            )
    return sorted(set(files)), missing


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "build"))
    args = ap.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / NAME

    files, missing = collect()
    if missing:
        print("The supplementary folder is INCOMPLETE. Missing, by Part 5 of the brief:")
        for m in missing:
            print("  " + m)
        print("\nNothing was written. Fix the missing entries and run again.")
        return 1

    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in files:
            z.write(ROOT / rel, rel)

    size = target.stat().st_size
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    per_top = {}
    for rel in files:
        per_top[rel.split("/")[0]] = per_top.get(rel.split("/")[0], 0) + 1
    print(f"wrote {target}")
    print(f"  {len(files)} files, {size / 1e6:.1f} MB compressed")
    print(f"  sha256 {digest}")
    for top in sorted(per_top):
        print(f"  {top:<14} {per_top[top]} file(s)")
    print("\nACEGEN is deliberately not bundled: Part 5 says to link to large public")
    print("material rather than include it. The README gives its repository and commit.")
    if size > 100e6:
        print("\nNOTE: over 100 MB. Check the submission system's limit before relying on")
        print("this as the upload, and be ready to link results/raw/ instead.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
