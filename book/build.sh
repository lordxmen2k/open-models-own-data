#!/bin/sh
# Build the manuscript to PDF.
#
# Usage: ./build.sh
#
# The gates run before typesetting, so a broken manuscript is caught in
# seconds rather than in minutes.
set +e
cd "$(dirname "$0")"

if [ ! -f source/main.tex ]; then
  echo "SKIPPED: source/main.tex does not exist yet."
  exit 0
fi

python3 build/make_macros.py || exit 1
python3 build/lint_tex.py --fix || exit 1
python3 build/make_body.py || exit 1
python3 build/verify.py || exit 1

mkdir -p output
cd source
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
if [ -f main.pdf ]; then
  cp main.pdf ../output/book.pdf
  echo "wrote output/book.pdf"
  exit 0
fi
echo "FAILED: no PDF produced; see source/main.log"
exit 1
