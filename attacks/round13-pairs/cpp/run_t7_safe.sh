#!/bin/zsh
# memory-safe resume of the T^7 class run: only classes without a verdict in ../t7cls, P workers (default 3).
# First line of defence: nu_exact2's in-process cap NU_CAP_MB (default 4000, clean exit with a MEMORY CAP line).
# Second: a 1 s watchdog that kills any nu_exact2 whose RSS exceeds CAP_MB (default 5000) -> "KILLED" line in its log.
# peak RSS of every class is appended to its log (/usr/bin/time -l).  Tables: $RANK_DATA_DIR.
cd "$(dirname "$0")"
export RANK_DATA_DIR=${RANK_DATA_DIR:-$HOME/.cache/analytic_rank/rankdata}
P=${P:-3}; CAP_MB=${CAP_MB:-5000}; export NU_CAP_MB=${NU_CAP_MB:-4000}
todo=()
for c in $(cat t7_classes.txt); do
  grep -q '^class ' "../t7cls/$c.log" 2>/dev/null || todo+=("$c")
done
echo "$(date '+%H:%M:%S') todo ${#todo[@]} classes, P=$P, cap ${CAP_MB} MB" >> ../t7cls/run.log

(
  while true; do
    ps -axo pid=,rss=,command= | grep '[.]/nu_exact2 7 5 class' | grep -v time | while read pid rss cmd; do
      if (( rss / 1024 > CAP_MB )); then
        cls=${cmd##* }
        kill -9 $pid && echo "KILLED $cls: rss $((rss/1024)) MB > cap ${CAP_MB} MB" | tee -a "../t7cls/$cls.log" >> ../t7cls/run.log
      fi
    done
    sleep 1
  done
) &
WD=$!
trap "kill $WD 2>/dev/null" EXIT

printf '%s\n' "${todo[@]}" | xargs -P $P -n 1 ./t7_one.sh
echo "$(date '+%H:%M:%S') all done" >> ../t7cls/run.log
