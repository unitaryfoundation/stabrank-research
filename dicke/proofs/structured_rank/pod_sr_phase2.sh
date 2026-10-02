#!/bin/bash
# Structured-rank runs on the pod, phase 2: the pilot. Waits for phase 1 (SR_PHASE1_DONE in
# /root/logs/sr_phase1.log) and for the chain's complete list of four-term decompositions
# of g_2 (x) g_3 (/root/g3b/gamma_3b_data/results/decompositions_gg_2_3.json, written by
# its aggregate step), then:
#   1. compares the one-up list with the chain's list (two independent enumerations);
#   2. lifts the chain's list to gg_3_3 (bit 2): all optimal decompositions of psi_{4,4};
#      controls: the stored (4,4) decomposition is recovered, planted lifts are recovered;
#   3. lifts the gg_3_3 list to gg_3_4 (bit 6): the rank-4 decision at (4,5);
#   4. if the chain found four-term decompositions of gg_2_4 (gamma(3,5) = 4), lifts them to
#      gg_3_4 along bit 2 as a cross-route and compares;
#   5. analysis of the gg_3_3 list (orbits under S_4 x S_4, separability drops);
#   6. the six-qubit dictionary and the timing of the rank-3 enumerator on six qubits
#      (unit cost C_3(6) of the item recursion), on one representative item of gg_3_3.
# Budget: one nice-19 process while the chain's item phase runs; the steps are sequential.
# Launch: setsid nohup bash /root/sr/structured_rank/pod_sr_phase2.sh > /root/logs/sr_phase2.log 2>&1 < /dev/null & disown
# Markers (grep ^SR_): SR_P2_START, SR_P2_COMPARE_EXIT, SR_P2_LIFT33_EXIT, SR_P2_CONTROLS_EXIT,
# SR_P2_LIFT34_EXIT, SR_P2_CROSS_EXIT, SR_P2_ANALYSIS_EXIT, SR_P2_DICT6_EXIT, SR_P2_DONE.
set -u
ROOT=/root/sr/structured_rank
PY=/root/g3b/.venv/bin/python
CHAIN=/root/g3b/gamma_3b_data/results
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $ROOT || exit 1
mkdir -p results/logs
echo "SR_P2_START $(date -u +%FT%TZ)"
while ! grep -q '^SR_PHASE1_DONE' /root/logs/sr_phase1.log 2>/dev/null; do sleep 60; done
echo "phase 1 done $(date -u +%FT%TZ)"
while [ ! -f $CHAIN/decompositions_gg_2_3.json ]; do sleep 60; done
sleep 30
echo "chain list present $(date -u +%FT%TZ)"
cp $CHAIN/decompositions_gg_2_3.json results/chain_decompositions_gg_2_3.json

nice -n 19 $PY -u oneup.py compare results/oneup_gg_2_3.json results/chain_decompositions_gg_2_3.json > results/logs/compare_gg_2_3.log 2>&1
echo "SR_P2_COMPARE_EXIT $? $(date -u +%FT%TZ)"; cat results/logs/compare_gg_2_3.log

nice -n 19 $PY -u avlift.py lift results/chain_decompositions_gg_2_3.json gg_3_3 2 > results/logs/avlift_gg_3_3.log 2>&1
echo "SR_P2_LIFT33_EXIT $? $(date -u +%FT%TZ)"; tail -3 results/logs/avlift_gg_3_3.log

(nice -n 19 $PY -u avlift.py control44 results/chain_decompositions_gg_2_3.json && \
 nice -n 19 $PY -u avlift.py planted results/chain_decompositions_gg_2_3.json gg_3_3 2 11 && \
 nice -n 19 $PY -u avlift.py planted results/avlift_gg_3_3.json gg_3_4 6 12) > results/logs/avlift_controls.log 2>&1
echo "SR_P2_CONTROLS_EXIT $? $(date -u +%FT%TZ)"; cat results/logs/avlift_controls.log

nice -n 19 $PY -u avlift.py lift results/avlift_gg_3_3.json gg_3_4 6 > results/logs/avlift_gg_3_4.log 2>&1
echo "SR_P2_LIFT34_EXIT $? $(date -u +%FT%TZ)"; tail -3 results/logs/avlift_gg_3_4.log

if [ -f $CHAIN/lift_gg_2_4.json ]; then
  cp $CHAIN/lift_gg_2_4.json results/chain_lift_gg_2_4.json
  nice -n 19 $PY -u avlift.py lift results/chain_lift_gg_2_4.json gg_3_4 2 cross_gg_3_4 > results/logs/avlift_cross_gg_3_4.log 2>&1
  echo "SR_P2_CROSS_EXIT $? $(date -u +%FT%TZ)"; tail -3 results/logs/avlift_cross_gg_3_4.log
fi

nice -n 19 $PY -u analyze.py results/avlift_gg_3_3.json 4 4 psi44 > results/logs/analysis_psi44.log 2>&1
echo "SR_P2_ANALYSIS_EXIT $? $(date -u +%FT%TZ)"; tail -2 results/logs/analysis_psi44.log
nice -n 19 $PY -u analyze.py results/chain_decompositions_gg_2_3.json 3 4 psi34 > results/logs/analysis_psi34.log 2>&1
echo "SR_P2_ANALYSIS34_EXIT $? $(date -u +%FT%TZ)"; tail -2 results/logs/analysis_psi34.log

nice -n 19 $PY -u dict6.py time-rank3 gg_3_3 0 > results/logs/dict6_time_rank3.log 2>&1
echo "SR_P2_DICT6_EXIT $? $(date -u +%FT%TZ)"; tail -3 results/logs/dict6_time_rank3.log
echo "SR_P2_DONE $(date -u +%FT%TZ)"
