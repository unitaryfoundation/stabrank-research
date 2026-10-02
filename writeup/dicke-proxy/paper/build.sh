#!/bin/sh
# Compile main.tex with tectonic under a 600 s cap and print the page count.
# Usage: sh build.sh    (from anywhere; it changes into its own directory)
cd "$(dirname "$0")" || exit 1
TECTONIC=/opt/homebrew/bin/tectonic
if command -v timeout >/dev/null 2>&1; then
    run() { timeout 600 "$@"; }
elif command -v gtimeout >/dev/null 2>&1; then
    run() { gtimeout 600 "$@"; }
else
    run() { perl -e 'alarm 600; exec @ARGV' -- "$@"; }
fi
if run "$TECTONIC" --keep-logs main.tex >main.build.out 2>&1; then
    pages=$(grep -o '([0-9][0-9]* pages\?' main.log | tail -1 | tr -d '(')
    printf 'main.pdf %s\n' "${pages:-page count not found}"
else
    printf 'main.tex FAILED, see main.build.out\n'
    exit 1
fi
