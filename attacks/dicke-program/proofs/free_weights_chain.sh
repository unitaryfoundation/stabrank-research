#!/bin/sh
# Sequential run chain for the free-weight search: one process at a time,
# nice 19, each run capped by its own time limit and a perl alarm.
cd "$(dirname "$0")" || exit 1
PY=/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python
run() {  # N K R SECONDS SEED
    perl -e "alarm $4 + 120; exec @ARGV" -- nice -n 19 "$PY" free_weights_alternate.py "$1" "$2" "$3" "$4" "$5" 500 1 \
        2>&1 | grep -v -E "^(Best across|  Chain)" >> free_weights_chain.log
}
echo "chain start $(date -u +%FT%TZ)" >> free_weights_chain.log
run 6 2 2 300 1
run 7 2 3 600 1
run 7 2 4 900 1
run 8 2 4 900 1
run 7 2 5 900 1
run 8 2 5 900 1
echo "chain end $(date -u +%FT%TZ)" >> free_weights_chain.log
