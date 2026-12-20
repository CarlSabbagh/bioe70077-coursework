"""Rewrite pandoc's longtable blocks as table* floats for IEEEtran.

pandoc writes a Markdown pipe table as a longtable. longtable cannot float inside
IEEEtran's two columns, so every table in paper/build/paper.tex becomes a table* float
spanning both columns. Nothing inside a table changes: only the environment around it,
and \\columnwidth becomes \\textwidth because the float now spans the page.

Run through scripts/to_ieee.sh rather than directly.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "paper/build/paper.tex"
JUNK = ("\\noalign{}", "\\endhead", "\\endlastfoot", "\\endfirsthead")


def convert(match: "re.Match[str]") -> str:
    spec, inner = match.group(1), match.group(2)
    spec = spec.replace("\\columnwidth", "\\textwidth")
    for junk in JUNK:
        inner = inner.replace(junk, "")
    inner = re.sub(r"\n{3,}", "\n\n", inner)
    return (
        "\\begin{table*}[t]\n\\centering\n\\footnotesize\n"
        "\\begin{tabular}{" + spec + "}" + inner + "\\end{tabular}\n\\end{table*}\n"
    )


def main() -> None:
    source = open(PATH).read()
    source, count = re.subn(
        r"\\begin\{longtable\}\[\]\{(.*?)\}(.*?)\\end\{longtable\}",
        convert,
        source,
        flags=re.S,
    )
    open(PATH, "w").write(source)
    print(f"rewrote {count} longtable block(s) as table* floats")


if __name__ == "__main__":
    main()
