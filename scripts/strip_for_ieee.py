"""Prepare paper/paper.md for the two-column page-count check.

Strips the HTML drafting comments, which are notes to the author rather than paper
content, and renumbers the brief's element headings as plain sections.

With --drop, removes named tables and their caption paragraphs. That is a MEASUREMENT
AID, not an edit of the paper: it answers how many pages are saved by moving a table to
the supplementary repository, before anyone edits paper.md. A dropped table leaves its
references in the text dangling, which is fine for a page count and not for anything else.

Run through scripts/to_ieee.sh rather than directly.
"""
import argparse
import re

SOURCE = "paper/paper.md"
TARGET = "paper/build/paper_stripped.md"


def drop_table(text: str, number: int) -> str:
    """Remove 'Table <number>'s caption paragraph and the pipe table that follows it."""
    pattern = re.compile(
        r"\*\*Table " + str(number) + r"\.(?:.|\n)*?(?:\n\n|\Z)"  # the caption paragraph
        r"(?:\|[^\n]*\n)*",                                        # the pipe table itself
        # NOTE: the table pattern uses [^\n], not a dot under re.S. A dot there matches
        # newlines, so the match ran to the end of the document instead of to the end of
        # the table.
    )
    text, count = pattern.subn("", text, count=1)
    if count == 0:
        raise SystemExit(f"Table {number} not found in {SOURCE}")
    return text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--drop",
        default="",
        help="comma-separated table numbers to leave out of the count, e.g. 3,6,7,8,9",
    )
    args = parser.parse_args()

    text = open(SOURCE).read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)

    dropped = [int(n) for n in args.drop.split(",") if n.strip()]
    for number in dropped:
        text = drop_table(text, number)

    text = re.sub(r"^(#{2,3}) (\d+(\.\d+)?)\.? ", r"\1 ", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    open(TARGET, "w").write(text)

    if dropped:
        print(f"stripped draft written, WITHOUT tables {dropped}: {TARGET}")
    else:
        print(f"stripped draft written: {TARGET}")


if __name__ == "__main__":
    main()
