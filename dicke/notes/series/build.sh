#!/bin/sh
# Compile every note of the series with tectonic and report page counts.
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
status=0
for f in 0*.tex; do
    base=${f%.tex}
    if run "$TECTONIC" --keep-logs "$f" >"$base.build.out" 2>&1; then
        pages=$(grep -o '([0-9][0-9]* pages\?' "$base.log" | tail -1 \
            | tr -d '(')
        printf '%-36s %s\n' "$base.pdf" "${pages:-page count not found}"
    else
        printf '%-36s FAILED, see %s\n' "$f" "$base.build.out"
        status=1
    fi
done
exit $status
