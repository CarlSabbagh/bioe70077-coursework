"""Check docs/claim_evidence_map.md against the paper, the supplement and the run index.

The coursework brief's Section 7 asks for a listing of each section's intended claims and
the evidence behind each. A listing that is written once and never checked drifts away from
the paper it describes, so every row is checked here:

  1. every number in a claim appears in the paper;
  2. every section, table and figure a row names exists;
  3. every "task | condition | algorithm" triple exists in results/run_index.csv;
  4. every citation marker is inside the bibliography's range.

Run on Python 3.11, the version ACEGEN runs on, like every other script here.
"""

import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, "docs", "claim_evidence_map.md")
PAPER = os.path.join(ROOT, "paper", "paper.md")
SUPP = os.path.join(ROOT, "docs", "supplementary_tables.md")
INDEX = os.path.join(ROOT, "results", "run_index.csv")

TASKS = {"Albuterol_similarity": "MolOpt:Albuterol_similarity", "JNK3": "MolOpt:JNK3"}


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def split_row(line):
    """Split a Markdown table row on its unescaped pipes."""
    cells, cell, i = [], "", 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cell += "|"
            i += 2
            continue
        if line[i] == "|":
            cells.append(cell)
            cell = ""
            i += 1
            continue
        cell += line[i]
        i += 1
    cells.append(cell)
    return [c.strip() for c in cells]


def expand(part, singles, plural_all):
    """Expand 'a and b' and a collective word into the list of literal values."""
    part = part.strip()
    if part == plural_all:
        return list(singles)
    out = []
    for piece in re.split(r"\s+and\s+|,\s*", part):
        piece = piece.strip()
        if piece:
            out.append(piece)
    return out


def check(verbose=True):
    problems = []
    paper = strip_comments(open(PAPER).read())
    supp = open(SUPP).read()
    rows = list(csv.DictReader(open(INDEX)))
    triples = {(r["task"], r["condition"], r["algorithm"]) for r in rows}

    paper_sections = set(re.findall(r"^#{2,3} ([0-9]+(?:\.[0-9]+)?)[.\s]", paper, re.M))
    # The supplement heads its older objects in bold and its newer ones as headings, and
    # Table S1 and Figure S1 are different objects, so the kind is part of the key.
    supp_objects = set(re.findall(r"\*\*(Table|Section|Figure) (S[0-9]+)[.\s]", supp))
    supp_objects |= set(re.findall(r"^#+ (Table|Section|Figure) (S[0-9]+)[.\s]", supp, re.M))
    # The figure index defines each figure as a row of a table, not as a heading.
    supp_objects |= set(re.findall(r"^\| (Table|Section|Figure) (S[0-9]+) \|", supp, re.M))
    n_refs = len(re.findall(r"^\[[0-9]+\] ", paper, re.M))

    # Numbers the paper states, with sign and thousands separators removed so that a map
    # row may quote a magnitude the paper writes as a signed difference.
    paper_numbers = {n.replace(",", "") for n in re.findall(r"[0-9][0-9,]*\.?[0-9]*", paper)}

    text = open(MAP).read()
    n_rows = 0
    for line in text.split("\n"):
        if not line.startswith("|") or re.match(r"^\|[\s:-]+\|", line):
            continue
        cells = [c for c in split_row(line) if c != ""]
        if len(cells) < 3 or cells[0] == "Claim":
            continue
        n_rows += 1
        claim, evidence, traces = cells[0], cells[1], cells[2]
        where = f"row {n_rows} ({claim[:40]}...)"

        # 1. every number in the claim is in the paper
        for num in re.findall(r"[0-9][0-9,]*\.[0-9]+|[0-9][0-9,]{2,}", claim):
            if num.replace(",", "") not in paper_numbers:
                problems.append(f"{where}: states {num}, which the paper does not")

        # 2. sections, tables and figures exist
        for blob in (claim, evidence, traces):
            for sec in re.findall(r"Sections? ([0-9]+(?:\.[0-9]+)?)\b", blob):
                if sec not in paper_sections:
                    problems.append(f"{where}: names Section {sec}, which the paper lacks")
            for kind, first, rest in re.findall(
                    r"(Section|Table|Figure)s? (S[0-9]+)((?: and S[0-9]+)*)", blob):
                for obj in [first] + re.findall(r"S[0-9]+", rest):
                    if (kind, obj) not in supp_objects:
                        problems.append(
                            f"{where}: names {kind} {obj}, which the supplement lacks")
            for ref in re.findall(r"\[([0-9]+)\]", blob):
                if not 1 <= int(ref) <= n_refs:
                    problems.append(f"{where}: cites [{ref}] of {n_refs} references")

        # 3. every run triple exists in the index
        for triple in re.findall(r"([A-Za-z_0-9 ]+) \| ([a-z_0-9 ]+) \| ([a-z_0-9 ]+)", traces):
            task_part, cond_part, arm_part = triple
            tasks = expand(task_part, TASKS, "both tasks")
            conds = expand(cond_part, [], "")
            arms = expand(arm_part, ["reinforce", "a2c"], "both arms")
            for t in tasks:
                if t not in TASKS:
                    problems.append(f"{where}: names task {t!r}, not in the index")
                    continue
                for c in conds:
                    for a in arms:
                        if (TASKS[t], c, a) not in triples:
                            problems.append(
                                f"{where}: no run with task {t}, condition {c}, arm {a}")

    if n_rows < 40:
        problems.append(f"the map has only {n_rows} rows; it covered every section at 55")

    if verbose:
        print(f"claim map: {n_rows} rows checked against the paper, supplement and index")
    return problems


if __name__ == "__main__":
    found = check()
    for p in found:
        print("  FAIL ", p)
    print("all claim-map checks passed" if not found else f"{len(found)} problem(s)")
    sys.exit(1 if found else 0)
