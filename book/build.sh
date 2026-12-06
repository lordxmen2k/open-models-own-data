#!/bin/sh
# Build the manuscript and both covers to PDF.
#
# Usage: ./build.sh
#
# The gates run before typesetting, so a broken manuscript is caught in
# seconds rather than in minutes. The covers are built first because the
# manuscript embeds them as full-bleed pages.
set +e
cd "$(dirname "$0")"

if [ ! -f source/main.tex ]; then
  echo "SKIPPED: source/main.tex does not exist yet."
  exit 0
fi

# 1. the manuscript must take its numbers from data/
python3 build/make_macros.py || exit 1

# 2. the figures, which the manuscript embeds and which refuse to be
#    written if any two text blocks overlap
python3 build/make_figures.py || exit 1

# 3. the lint gate and the body generator
python3 build/lint_tex.py --fix || exit 1
python3 build/make_body.py || exit 1

# 3. the editorial contract
python3 build/verify.py || exit 1

# 4. the covers, which the manuscript embeds
mkdir -p figures output
cd source
for name in cover_front cover_back; do
  if [ -f $name.tex ]; then
    xelatex -interaction=nonstopmode $name.tex >/dev/null 2>&1
    xelatex -interaction=nonstopmode $name.tex >/dev/null 2>&1
    if [ -f $name.pdf ]; then
      cp $name.pdf ../figures/$name.pdf
      echo "wrote figures/$name.pdf"
    else
      echo "FAILED: $name (see source/$name.log)"
      exit 1
    fi
  fi
done

# 5. typeset the book
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
xelatex -interaction=nonstopmode main.tex >/dev/null 2>&1
if [ -f main.pdf ]; then
  cp main.pdf ../output/The-Demonstration-Trap.pdf
  echo "wrote output/The-Demonstration-Trap.pdf"
  exit 0
fi
echo "FAILED: no PDF produced; see source/main.log"
exit 1
