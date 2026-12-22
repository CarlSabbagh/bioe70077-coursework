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

    # The level-1 heading is the paper's title, which the template already sets through
    # \\title, so it is removed rather than becoming a section of its own. Everything else
    # is promoted one level: without this, "## 9. Results" reaches pandoc as a level-2
    # heading and becomes a \\subsection, so IEEEtran labelled the whole paper with
    # subsection letters ("L. Conclusion") and subsubsection numbers ("7) Compute").
    #
    # The numbers written in the headings are KEPT. The body text cross-references more
    # than a hundred sections by those numbers ("Section 9.1", "Section 7.6"), and
    # IEEEtran's own Roman numerals do not spell them. Automatic numbering is therefore
    # switched off in paper/ieee_template.tex with \\setcounter{secnumdepth}{0}, and the
    # number a reader sees is the one the cross-reference names.
    text = re.sub(r"^# [^\n]*\n+", "", text, count=1, flags=re.M)
    text = re.sub(r"^#(#{1,3}) ", r"\1 ", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    open(TARGET, "w").write(text)

    if dropped:
        print(f"stripped draft written, WITHOUT tables {dropped}: {TARGET}")
    else:
        print(f"stripped draft written: {TARGET}")


if __name__ == "__main__":
    main()
