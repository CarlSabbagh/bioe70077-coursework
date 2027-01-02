"""Allow long monospace strings to break across lines in IEEEtran's narrow columns.

A file path or a commit hash inside \\texttt is a single unbreakable box. IEEEtran's
column is about 38 monospace characters wide at this size, so anything longer runs
straight over the gutter and overprints the other column. That happened to
results/behavioural_per_run[_tuned][_jnk3].csv and
results/behavioural_overlap[_tuned][_jnk3].csv on page 7 of the 21 December 2026 compile:
two lines of the left column printed on top of two lines of the right column.

Shortening the strings is not an option. The commit hash is a mandatory item of Criterion
2 and must appear in full, and a path is only useful in full. So break opportunities are
inserted instead: after each separator inside a \\texttt group, and, for a long run with
no separator in it such as a hash, every eight characters. The break prints nothing, so no
hyphen is introduced into a path or a hash, which would be worse than the overflow it
fixes.

Not every legal break is an equally good one, and the 2 January 2027 compile showed two
that a reader's eye lands on before anything else: Carl_Sabbagh_supplementary.zip broke
inside the word as "Carl_Sabbagh_suppleme / ntary.zip", and
docs/run_completeness_audit.md put a lone "md" on the next line. Both came from offering
every break at the same zero cost, which lets TeX take a break inside a word when a
separator a few characters earlier would have served. So a break after a separator is free
and a break inside a word costs 9000, which makes the second a last resort rather than an
equal option, and no break is offered that would leave fewer than three characters on
either side of it.

Run through scripts/to_ieee.sh rather than directly.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "paper/build/paper.tex"
# A break after a separator is free; one inside a word is a last resort, so TeX takes
# it only when no separator break will fit. \relax ends the number safely and prints
# nothing, so neither marker puts a character into the path.
SEPARATOR_BREAK = "\\penalty0\\relax "
INSIDE_WORD_BREAK = "\\penalty9000\\relax "
# A break with fewer than this many characters after it leaves a widow such as "md".
MIN_SIDE = 3
# pandoc escapes _ as \_ and brackets as {[} and {]}; / and . are written plainly.
AFTER = re.compile(r"(\\_|\{\[\}|\{\]\}|/|\.)")
RUN = re.compile(r"([A-Za-z0-9]{9,})")


def soften(content: str) -> str:
    # Every break position is found on the ORIGINAL string before anything is inserted.
    # Inserting as it goes is what made the earlier version split the word "allowbreak"
    # inside the markers it had just written, and the same trap waits for any marker.
    marks: "dict[int, str]" = {}
    for match in AFTER.finditer(content):
        marks[match.end()] = SEPARATOR_BREAK
    for match in RUN.finditer(content):
        run = match.group(1)
        for offset in range(8, len(run), 8):
            marks.setdefault(match.start() + offset, INSIDE_WORD_BREAK)
    out = []
    for position, character in enumerate(content):
        if (position in marks
                and position >= MIN_SIDE
                and len(content) - position >= MIN_SIDE):
            out.append(marks[position])
        out.append(character)
    return "".join(out)


def main() -> None:
    source = open(PATH).read()
    count = 0

    def one(match: "re.Match[str]") -> str:
        nonlocal count
        inner = match.group(1)
        if len(inner) < 30 or "\\texttt" in inner:
            return match.group(0)
        count += 1
        return "\\texttt{" + soften(inner) + "}"

    # \texttt groups here contain no nested braces except pandoc's {[}, {]} and the empty
    # group of a control word such as \textbar{}. Leaving that last case out of the
    # pattern is what let two paths containing \textbar{} overflow the column by 164pt
    # and 137pt in the 29 December 2026 compile, printing over the facing column.
    source = re.sub(r"\\texttt\{((?:[^{}]|\{[\[\]]?\})*)\}", one, source)
    open(PATH, "w").write(source)
    print(f"made {count} long monospace string(s) breakable")


if __name__ == "__main__":
    main()
