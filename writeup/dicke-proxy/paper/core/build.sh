#!/bin/sh
# Compile main.tex under a 600 s cap and print the page count.
# Uses latexmk (tectonic is absent on this machine); the bibliography is
# ../refs.bib and the figure is ../figures/tiles.pdf.
# Usage: sh build.sh    (from anywhere; it changes into its own directory)
cd "$(dirname "$0")" || exit 1
set -- latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
if command -v timeout >/dev/null 2>&1; then
    run() { timeout 600 "$@"; }
else
    run() { perl -e 'alarm 600; exec @ARGV' -- "$@"; }
fi
if run "$@" >main.build.out 2>&1; then
    pages=$(grep -o '([0-9][0-9]* pages\?' main.log | tail -1 | tr -d '(')
    printf 'main.pdf %s\n' "${pages:-page count not found}"
else
    printf 'main.tex FAILED, see main.build.out\n'
    exit 1
fi
