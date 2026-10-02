#!/bin/zsh
# one class of the T^7 run (called by run_t7_safe.sh): verdict + peak RSS -> ../t7cls/<class>.log, summary -> run.log
cd "$(dirname "$0")"
c=$1; log="../t7cls/$c.log"
/usr/bin/time -l ./nu_exact2 7 5 class $c > "$log" 2>&1
verdict=$(grep -E '^class|^KILLED|^MEMORY CAP' "$log" | tail -n 1 | sed 's/.*: //')
rss=$(grep 'maximum resident' "$log" | awk '{print int($1/1048576)}')
echo "$(date '+%H:%M:%S') $c ${verdict:-NO VERDICT} rss ${rss:-?} MB" >> ../t7cls/run.log
