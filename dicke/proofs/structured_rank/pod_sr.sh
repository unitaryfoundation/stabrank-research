#!/bin/bash
# Structured-rank runs on the pod, phase 1: AllDec(gg_2_2, 4) (the B1 input of the one-up
# prototype gg_2_2 -> gg_2_3), the one-up list itself, and the Burnside orbit counts at
# (4,4) and (3,5) on six qubits (with the brute-force count of D(3,3)).
# Budget rule: see workers() below (1 / 4 / 16 processes by the state of the other chains).
# Layout on the pod: /root/sr/{structured_rank,gamma_3b_data,w_product_additive_data,
# quadratic_weight2_data,w_tensor_w_data}; interpreter /root/g3b/.venv/bin/python.
# Launch: setsid nohup bash /root/sr/structured_rank/pod_sr.sh > /root/logs/sr_phase1.log 2>&1 < /dev/null & disown
# Markers (grep ^SR_): SR_START, SR_ALLDEC_ITEMS_DONE, SR_ALLDEC_AGG_EXIT, SR_ONEUP_EXIT,
# SR_ORBITS_44_EXIT, SR_ORBITS_35_EXIT, SR_PHASE1_DONE.
set -u
ROOT=/root/sr/structured_rank
PY=/root/g3b/.venv/bin/python
CHAINLOG=/root/logs/g3b_rest.log
WORKERS_FREE=${WORKERS_FREE:-16}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $ROOT || exit 1
mkdir -p results/alldec4_gg_2_2 results/logs
echo "SR_START $(date -u +%FT%TZ) host $(hostname)"

# Budget: 1 process while the gamma chain's item phase runs; 4 while the H3^4 rank-6 batch
# runs (pgrep -fc "research/h3_m4_rank6/batch.py" > 2) or until H3M4_CHAIN_DONE; 16 after
# H3M4_CHAIN_DONE. Phase-2 processes of this project (pod_sr_phase2.sh) count against the cap.
workers() {
  local cap
  if ! grep -q "^G3B_ITEMS_DONE" $CHAINLOG /root/logs/g3b_rerun.log 2>/dev/null; then cap=1
  elif grep -q '^H3M4_CHAIN_DONE' /root/logs/h3m4_chain.log 2>/dev/null; then cap=$WORKERS_FREE
  else cap=4; fi
  local p2
  p2=$(pgrep -fc "^/root/g3b/.venv/bin/python -u (avlift|analyze|dict6|oneup).py")
  case "$p2" in ''|*[!0-9]*) p2=0;; esac
  local w=$((cap - p2))
  [ "$w" -lt 1 ] && w=1
  echo $w
}

# AllDec(gg_2_2, 4): orbit representatives, one process each, parallelism re-read per batch
$PY alldec.py reps gg_2_2 2>/dev/null | tr ' ' '\n' > results/reps_alldec4_gg_2_2.txt
echo "representatives: $(wc -l < results/reps_alldec4_gg_2_2.txt)"
while read -r k; do
  [ -f results/alldec4_gg_2_2/item_$k.json ] && continue
  pgrep -f "alldec.py item gg_2_2 $k\$" > /dev/null && continue   # already running (relaunch)
  W=$(workers); case "$W" in ''|*[!0-9]*) W=1;; esac
  while [ "$(jobs -rp | wc -l)" -ge "$W" ] || [ "$(pgrep -fc "^/root/g3b/.venv/bin/python -u alldec.py item")" -ge "$W" ]; do
    sleep 5; W=$(workers); case "$W" in ''|*[!0-9]*) W=1;; esac
  done
  (nice -n 19 $PY -u alldec.py item gg_2_2 $k >> results/logs/alldec4_gg_2_2_items.log 2>&1) &
done < results/reps_alldec4_gg_2_2.txt
wait
while pgrep -f "^/root/g3b/.venv/bin/python -u alldec.py item" > /dev/null; do sleep 10; done   # items started by an earlier driver
echo "SR_ALLDEC_ITEMS_DONE $(date -u +%FT%TZ) results $(ls results/alldec4_gg_2_2/item_*.json | wc -l)"
nice -n 19 $PY -u alldec.py aggregate gg_2_2 3 20261001 > results/logs/alldec4_gg_2_2_aggregate.log 2>&1; AGG=$?
echo "SR_ALLDEC_AGG_EXIT $AGG $(date -u +%FT%TZ)"
tail -3 results/logs/alldec4_gg_2_2_aggregate.log

# one-up prototype: cases A, B2, and B1 from the AllDec list
nice -n 19 $PY -u oneup.py run gg_2_3 4 results/alldec4_gg_2_2.json > results/logs/oneup_gg_2_3.log 2>&1; OU=$?
echo "SR_ONEUP_EXIT $OU $(date -u +%FT%TZ)"
tail -4 results/logs/oneup_gg_2_3.log

# orbit counts on six qubits (one process each, sequential unless the chain is done)
if [ "$(workers)" -ge 2 ]; then
  (nice -n 19 $PY -u orbits.py 4 4 --check33 > results/logs/orbits_4_4.log 2>&1; echo "SR_ORBITS_44_EXIT $? $(date -u +%FT%TZ)") &
  (nice -n 19 $PY -u orbits.py 3 5 > results/logs/orbits_3_5.log 2>&1; echo "SR_ORBITS_35_EXIT $? $(date -u +%FT%TZ)") &
  wait
else
  nice -n 19 $PY -u orbits.py 4 4 --check33 > results/logs/orbits_4_4.log 2>&1; echo "SR_ORBITS_44_EXIT $? $(date -u +%FT%TZ)"
  nice -n 19 $PY -u orbits.py 3 5 > results/logs/orbits_3_5.log 2>&1; echo "SR_ORBITS_35_EXIT $? $(date -u +%FT%TZ)"
fi
tail -1 results/logs/orbits_4_4.log; tail -1 results/logs/orbits_3_5.log
echo "SR_PHASE1_DONE $(date -u +%FT%TZ)"
