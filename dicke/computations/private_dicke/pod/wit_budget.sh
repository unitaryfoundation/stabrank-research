#!/bin/bash
# CPU-budget loop (pod side): every INTERVAL seconds (30), allow TOTAL (31,
# one vCPU reserved for the chain shell, xargs, and ssh) minus the
# number of live python processes of the main job (/root/g3b/.venv) workers;
# SIGCONT the highest-priority workers up to that number and SIGSTOP the rest.
# Also collects WIT_HIT lines into /root/wit/HITS.txt and echoes the main
# chain's markers (g3b_chain.log, then g3b_rest.log). Log: /root/logs/wit_budget.log.
# Allowance (coordinator rule of 2026-10-01 15:0x UTC): 32 minus the gamma
# chain's python processes minus the H3^4 rank-6 chain's batch.py processes
# (/root/stabrank-h3m4, log h3m4_chain.log) minus 4 for the structured-rank
# pilot, floored at 2. Full resumption (28) happens by itself once both
# chains' processes are gone.
set -u
INTERVAL=${INTERVAL:-30}
TOTAL=${TOTAL:-32}
PILOT=${PILOT:-4}   # the structured-rank pilot's reserved vCPUs
FLOOR=${FLOOR:-2}   # at least this many of our workers run
MEM_CG_STOP=${MEM_CG_STOP:-56000000000}   # cgroup bytes above which every worker is stopped
MEM_RSS_MAX=${MEM_RSS_MAX:-8000000000}    # cap on our workers' summed RSS (bytes)
HARDCAP=${HARDCAP:-2}   # max workers until G3B_CHAIN_DONE in g3b_finish.log
while true; do
  gamma=$(pgrep -c -f "^/root/g3b/.venv/bin/python")
  h3m4=$(pgrep -fc "research/h3_m4_rank6/batch.py")
  allowed=$((TOTAL - gamma - h3m4 - PILOT)); [ $allowed -lt $FLOOR ] && allowed=$FLOOR
  main="$gamma+$h3m4+$PILOT"
  # memory rule: the cgroup limit is 64 GB (memory.max); if the cgroup is above
  # MEM_CG_STOP bytes, stop every worker this tick; and our workers' total RSS
  # must stay under MEM_RSS_MAX bytes (workers beyond that cumulative sum,
  # lowest priority first, are stopped)
  cg=$(cat /sys/fs/cgroup/memory.current 2>/dev/null || echo 0)
  memflag=""
  if [ "$cg" -gt "$MEM_CG_STOP" ]; then allowed=0; memflag=" MEM_CG_HIGH"; fi
  # hard cap (coordinator, 2026-10-01 ~20:30 UTC): memory is binding, so at
  # most HARDCAP workers until G3B_CHAIN_DONE appears in the authoritative
  # /root/logs/g3b_finish.log
  if ! grep -q "^G3B_CHAIN_DONE" /root/logs/g3b_finish.log 2>/dev/null; then
    [ $allowed -gt $HARDCAP ] && allowed=$HARDCAP
  fi
  # pid stat prio worker, sorted by prio then worker
  rows=$(ps -eo pid,stat,rss,args | grep "[w]itness_search.py" | grep -v "nice -n" | \
    awk '{pid=$1; st=$2; rss=$3; p=99; w=99; for(i=4;i<=NF;i++){ if($i=="--prio") p=$(i+1); if($i=="--worker") w=$(i+1);} print p, w, pid, st, rss}' | sort -n -k1,1 -k2,2)
  n_run=0; n_stop=0; i=0; rss_sum=0
  while read -r p w pid st rss; do
    [ -z "$pid" ] && continue
    i=$((i+1))
    rss_sum=$((rss_sum + rss * 1024))
    if [ $i -le $allowed ] && [ $rss_sum -le $MEM_RSS_MAX ]; then
      case "$st" in T*) kill -CONT $pid 2>/dev/null;; esac; n_run=$((n_run+1))
    else
      case "$st" in T*) ;; *) kill -STOP $pid 2>/dev/null;; esac; n_stop=$((n_stop+1))
    fi
  done <<< "$rows"
  grep -h "^WIT_HIT" /root/wit/logs/*.log 2>/dev/null | sort -u > /root/wit/HITS.txt
  hits=$(wc -l < /root/wit/HITS.txt)
  # the gamma chain logs to g3b_chain.log, then g3b_rest.log, g3b_rerun.log, and finally g3b_finish.log (authoritative for the end markers)
  marker=$(cat /root/logs/g3b_chain.log /root/logs/g3b_rest.log /root/logs/g3b_rerun.log /root/logs/g3b_finish.log 2>/dev/null | grep -oE "^G3B_[A-Z0-9_]+" | tail -1)
  h3marker=$(grep -oE "^H3M4_[A-Z0-9_]+" /root/logs/h3m4_chain.log 2>/dev/null | tail -1)
  echo "$(date -u +%FT%TZ) main=$main allowed=$allowed running=$n_run stopped=$n_stop hits=$hits rss_GB=$((rss_sum / 1000000000)) cg_GB=$((cg / 1000000000))$memflag chain=$marker h3m4=$h3marker load=$(cut -d' ' -f1 /proc/loadavg)"
  [ "$marker" = "G3B_CHAIN_DONE" ] && echo "WIT_CHAIN_DONE_SEEN"
  sleep $INTERVAL
done
