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
no separator in it such as a hash, every eight characters. \\allowbreak permits a break
without printing anything, so no hyphen is introduced into a path or a hash, which would
be worse than the overflow it fixes.

Run through scripts/to_ieee.sh rather than directly.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "paper/build/paper.tex"
BREAK = "\\allowbreak{}"
# pandoc escapes _ as \_ and brackets as {[} and {]}; / and . are written plainly.
AFTER = re.compile(r"(\\_|\{\[\}|\{\]\}|/|\.)")
RUN = re.compile(r"([A-Za-z0-9]{9,})")


def soften(content: str) -> str:
    # Long alphanumeric runs are split FIRST. The other order splits the word
    # "allowbreak" inside the markers this function has just inserted.
    content = RUN.sub(lambda m: BREAK.join(
        m.group(1)[i:i + 8] for i in range(0, len(m.group(1)), 8)), content)
    return AFTER.sub(lambda m: m.group(1) + BREAK, content)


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
