#!/bin/bash
# Pilot, second half, in parallel within the budget (4 processes while the H3^4 batch runs,
# one of them the orbit count of phase 1): waits for the gg_3_3 lift of the sequential pilot
# (SR_PILOT_LIFT33_EXIT in /root/logs/sr_pilot.log), stops that script before its serial
# controls/lift/analysis steps, then runs (a) the controls and the psi_{4,4} analysis in one
# process and (b) the gg_3_4 lift in two shards, and merges the shards.
# Launch: setsid nohup bash /root/sr/structured_rank/pod_pilot_parallel.sh >> /root/logs/sr_pilot.log 2>&1 < /dev/null & disown
set -u
cd /root/sr/structured_rank || exit 1
P=/root/g3b/.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while ! grep -q '^SR_PILOT_LIFT33_EXIT' /root/logs/sr_pilot.log; do sleep 30; done
pkill -f "SR_PILOT_CONTROLS_EXIT" ; sleep 2           # the sequential pilot's bash -c script
pkill -f "avlift.py control44|avlift.py planted|avlift.py lift results/avlift_oneup_gg_3_3.json gg_3_4 6 oneup_gg_3_4$|analyze.py results/avlift_oneup_gg_3_3.json" 2>/dev/null
echo "SR_PP_START $(date -u +%FT%TZ)"
( (nice -n 19 $P -u avlift.py control44 results/oneup_gg_2_3.json && nice -n 19 $P -u avlift.py planted results/oneup_gg_2_3.json gg_3_3 2 11 && nice -n 19 $P -u avlift.py planted results/avlift_oneup_gg_3_3.json gg_3_4 6 12) > results/logs/avlift_oneup_controls.log 2>&1; echo "SR_PILOT_CONTROLS_EXIT $? $(date -u +%FT%TZ)"
  nice -n 19 $P -u analyze.py results/avlift_oneup_gg_3_3.json 4 4 psi44 > results/logs/analysis_psi44.log 2>&1; echo "SR_PILOT_ANALYSIS_EXIT $? $(date -u +%FT%TZ)" ) &
for i in 0 1; do
  (nice -n 19 $P -u avlift.py lift results/avlift_oneup_gg_3_3.json gg_3_4 6 oneup_gg_3_4 --shard=$i/2 > results/logs/avlift_oneup_gg_3_4_shard_$i.log 2>&1; echo "SR_PILOT_LIFT34_SHARD${i}_EXIT $? $(date -u +%FT%TZ)") &
done
wait
nice -n 19 $P -u avlift.py merge oneup_gg_3_4 2 > results/logs/avlift_oneup_gg_3_4.log 2>&1; echo "SR_PILOT_LIFT34_EXIT $? $(date -u +%FT%TZ)"
tail -2 results/logs/avlift_oneup_gg_3_4.log
echo "SR_PILOT_DONE $(date -u +%FT%TZ)"
