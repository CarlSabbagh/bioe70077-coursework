"""Rewrite pandoc's longtable blocks as captioned table* floats for IEEEtran.

pandoc writes a Markdown pipe table as a longtable. longtable cannot float inside
IEEEtran's two columns, so every table in paper/build/paper.tex becomes a table* float
spanning both columns.

Three things have to be corrected in the process, each of which was visible in the
compiled PDF of 21 December 2026 and none of which pandoc can know about:

1. WIDTH. pandoc sizes every column as a fraction of \\columnwidth, because it assumes a
   one-column document. Inside a table* in IEEEtran's two-column layout the available
   width is \\textwidth, roughly twice \\columnwidth, so every table was being typeset at
   half the width it had, wrapping each cell over four or five lines.
2. THE BOTTOM RULE. pandoc emits \\bottomrule inside the longtable's \\endlastfoot block,
   which sits above the body rows. Stripping the longtable markers leaves that rule
   stranded under the header, and the table ends with no rule at all.
3. THE CAPTION. The captions are written as bold paragraphs in the Markdown, so pandoc
   leaves them in the body text. The float then moves to the top of a page and its
   caption stays behind, leaving tables on the page with no caption above them. Each
   caption paragraph is moved inside its float. It is set as text rather than through
   \\caption so that the hand-written numbering ("Table 1") is kept and does not clash
   with IEEEtran's own Roman numerals, which the body text does not use.

Run through scripts/to_ieee.sh rather than directly.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "paper/build/paper.tex"
JUNK = ("\\noalign{}", "\\endhead", "\\endlastfoot", "\\endfirsthead")
OPEN = "\\begin{table*}[t]\n\\centering\n"


def convert(match: "re.Match[str]") -> str:
    """Turn one longtable block into a tabular, rules in the right places."""
    body = match.group(1)
    for junk in JUNK:
        body = body.replace(junk, "")
    body = body.replace("\\columnwidth", "\\textwidth")
    if "\\bottomrule" in body:
        body = body.replace("\\bottomrule", "", 1)
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip() + "\n\\bottomrule\n"
    return OPEN + "\\footnotesize\n\\begin{tabular}{" + body + "\\end{tabular}\n\\end{table*}\n"


def pull_captions(source: str) -> tuple[str, int]:
    """Move each bold "Table N." paragraph from the body into the float below it."""
    moved = 0
    while True:
        i = source.find(OPEN, 0 if moved == 0 else 0)
        # walk every float, not just the first, by scanning positions in order
        positions = [m.start() for m in re.finditer(re.escape(OPEN), source)]
        done = True
        for i in positions:
            head = source[:i].rstrip("\n")
            start = head.rfind("\n\n")
            para = head[start + 2:] if start != -1 else head
            if not para.startswith("\\textbf{Table ") or "\\begin{tabular}" in para:
                continue
            caption = para.replace("\n", " ").strip()
            source = (
                source[: (start + 1 if start != -1 else 0)]
                + "\n"
                + OPEN
                + "\\footnotesize\n" + caption + "\n\n\\vspace{3pt}\n"
                + source[i + len(OPEN):]
            )
            moved += 1
            done = False
            break
        if done:
            return source, moved


def main() -> None:
    source = open(PATH).read()
    source, count = re.subn(
        r"\\begin\{longtable\}\[\]\{(.*?)\\end\{longtable\}",
        convert,
        source,
        flags=re.S,
    )
    source, moved = pull_captions(source)
    open(PATH, "w").write(source)
    print(f"rewrote {count} longtable block(s) as table* floats")
    print(f"moved {moved} caption(s) inside their float")


if __name__ == "__main__":
    main()
