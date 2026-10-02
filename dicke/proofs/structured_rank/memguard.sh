#!/bin/bash
# Memory guard for the structured-rank processes on the pod. The pod's cgroup limit is
# 64 GB (/sys/fs/cgroup/memory.max). If memory.current exceeds PAUSE_GB, every python
# process of this project (alldec, avlift, analyze, dict6, oneup, orbits) is stopped with
# SIGSTOP; when it falls below RESUME_GB they are continued. The guard also logs the total
# RSS of the project's processes every minute, so the footprint can be checked against the
# 12 GB allowance.
# Launch: setsid nohup bash /root/sr/structured_rank/memguard.sh > /root/logs/sr_memguard.log 2>&1 < /dev/null & disown
PAUSE_GB=${PAUSE_GB:-56}
RESUME_GB=${RESUME_GB:-50}
PAT='^/root/g3b/.venv/bin/python -u (alldec|avlift|analyze|dict6|oneup|orbits)\.py'
paused=0
tick=0
while true; do
  cur=$(( $(cat /sys/fs/cgroup/memory.current) / 1073741824 ))
  pids=$(pgrep -f "$PAT")
  rss=0
  for p in $pids; do r=$(awk '/VmRSS/ {print $2}' /proc/$p/status 2>/dev/null); rss=$((rss + ${r:-0})); done
  if [ "$paused" = 0 ] && [ "$cur" -ge "$PAUSE_GB" ] && [ -n "$pids" ]; then
    kill -STOP $pids; paused=1
    echo "$(date -u +%FT%TZ) PAUSE cgroup ${cur} GB, project RSS $((rss / 1024)) MB, pids: $pids"
  elif [ "$paused" = 1 ] && [ "$cur" -le "$RESUME_GB" ]; then
    kill -CONT $pids 2>/dev/null; paused=0
    echo "$(date -u +%FT%TZ) RESUME cgroup ${cur} GB"
  fi
  tick=$((tick + 1))
  if [ $((tick % 6)) = 0 ]; then
    echo "$(date -u +%FT%TZ) cgroup ${cur} GB, project processes $(echo $pids | wc -w), project RSS $((rss / 1024)) MB, paused=$paused"
  fi
  sleep 10
done
