"""Wrap each \\includegraphics in a single-column IEEEtran figure float with its caption.

The figures are referenced in paper/paper.md as plain images and their captions are
written as bold paragraphs, so pandoc leaves the image in one paragraph and the caption
in the next. Left alone they would sit in the running text at their natural size and the
caption would drift away from the image when the page broke.

Each image becomes a figure float the width of one column, with its caption inside it,
set as text rather than through \\caption so that the hand-written numbering ("Figure 1")
is kept and does not clash with IEEEtran's own, which the body text does not use. This
mirrors scripts/fix_tables_for_ieee.py.

Run through scripts/to_ieee.sh rather than directly.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "paper/build/paper.tex"
# the image paragraph, then the caption paragraph that follows it
BLOCK = re.compile(
    r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}\s*\n\s*\n"
    r"(\\textbf\{Figure [^\n]*(?:\n(?!\n)[^\n]*)*)",
)


def one(match: "re.Match[str]") -> str:
    # Only the file name is written, never the folder. \\graphicspath in the template
    # looks in figures/ and in the document's own folder, so the three PDFs can be
    # uploaded to Overleaf beside main.tex without recreating the repository's layout.
    path = match.group(1).rsplit("/", 1)[-1]
    caption = match.group(2).replace("\n", " ").strip()
    return (
        "\\begin{figure}[t]\n\\centering\n"
        "\\includegraphics[width=\\columnwidth]{" + path + "}\n\n"
        "\\vspace{3pt}\n\\footnotesize\n" + caption + "\n\\end{figure}\n"
    )


def main() -> None:
    source = open(PATH).read()
    source, count = BLOCK.subn(one, source)
    open(PATH, "w").write(source)
    print(f"wrapped {count} figure(s) with their captions")


if __name__ == "__main__":
    main()
