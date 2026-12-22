#!/usr/bin/env bash
# Convert paper/paper.md to a two-column IEEE LaTeX source for the page-count check.
#
# The brief sets 6 to 12 pages, two columns, IEEE or equivalent, and the page limit is a
# binary fail. This script is the measurement, not a formatting preference.
#
# Usage:
#   bash scripts/to_ieee.sh                    # the paper as it stands
#   bash scripts/to_ieee.sh --drop 3,6,7,8,9   # minus those tables, to price a move
#
# --drop does NOT edit paper.md. It answers how many pages a table is worth before anyone
# decides to move it to the supplementary repository. A dropped table leaves its text
# references dangling, which is acceptable in a page-count probe and nowhere else.
#
# Output: paper/build/paper.tex. Compiling needs a LaTeX distribution with IEEEtran; if
# there is none locally, upload that file to Overleaf and read the page count there.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p paper/build
python3 scripts/strip_for_ieee.py "$@"
pandoc paper/build/paper_stripped.md \
  --from=markdown+pipe_tables \
  --to=latex \
  --standalone \
  --template=paper/ieee_template.tex \
  --output=paper/build/paper.tex
python3 scripts/fix_tables_for_ieee.py paper/build/paper.tex
python3 scripts/fix_figures_for_ieee.py paper/build/paper.tex
python3 scripts/fix_texttt_for_ieee.py paper/build/paper.tex
echo "wrote paper/build/paper.tex"
echo "Compile it where IEEEtran is available, then read the page count."
