#!/usr/bin/env bash
# Convert paper/paper.md to a two-column IEEE LaTeX source for the page-count check.
#
# The brief sets 6 to 12 pages, two columns, IEEE or equivalent, and the page limit is a
# binary fail. This script is the measurement, not a formatting preference: it produces
# paper/build/paper.tex, which compiles against IEEEtran.
#
# HTML comments in paper.md are drafting notes and are stripped, so the page count
# reflects the paper a marker reads.
#
# Compiling needs a LaTeX distribution with IEEEtran. If one is not installed locally,
# upload paper/build/paper.tex to Overleaf, select the IEEE Conference or Journal
# template, and read the page count there.
#
# Usage:  bash scripts/to_ieee.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p paper/build
python3 - <<'PY'
import re
src = open('paper/paper.md').read()
# Strip drafting comments. They are notes to the author, not paper content.
src = re.sub(r'<!--.*?-->', '', src, flags=re.S)
# The numbered element headings are the brief's checklist, not IEEE section names.
src = re.sub(r'^(#{2,3}) (\d+(\.\d+)?)\.? ', r'\1 ', src, flags=re.M)
src = re.sub(r'\n{3,}', '\n\n', src)
open('paper/build/paper_stripped.md', 'w').write(src)
print('stripped draft written: paper/build/paper_stripped.md')
PY
pandoc paper/build/paper_stripped.md \
  --from=markdown+pipe_tables \
  --to=latex \
  --standalone \
  --template=paper/ieee_template.tex \
  --output=paper/build/paper.tex
python3 scripts/fix_tables_for_ieee.py paper/build/paper.tex
echo "wrote paper/build/paper.tex"
echo "Compile it where IEEEtran is available, then read the page count."
