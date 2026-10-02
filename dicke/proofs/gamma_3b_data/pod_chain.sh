#!/bin/bash
# Chain for the gamma(3,5) / gamma(3,6) exclusion on the RunPod pod (16 vCPU, 124 GB).
# Setup (fresh pod, disk erased on stop):
#   ssh -p PORT -i ~/.ssh/id_ed25519 root@HOST 'mkdir -p /root/g3b /root/logs'
#   scp -P PORT -i ~/.ssh/id_ed25519 -r proofs/gamma_3b_data proofs/w_product_additive_data root@HOST:/root/g3b/
#   ssh ... 'export PATH=$HOME/.local/bin:$PATH; cd /root/g3b && uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python numpy'
# Launch:
#   ssh ... 'setsid nohup bash /root/g3b/gamma_3b_data/pod_chain.sh > /root/logs/g3b_chain.log 2>&1 < /dev/null & disown'
# Markers (anchored, grep ^MARKER): G3B_CONTROLS_DONE, G3B_PRECHECK_DONE, G3B_ITEMS_DONE,
# G3B_AGG_EXIT, G3B_LIFT35_EXIT, G3B_LIFT36_EXIT, G3B_SUMMARY (both values), G3B_CHAIN_DONE.
set -u
ROOT=/root/g3b
PY=$ROOT/.venv/bin/python
cd $ROOT/gamma_3b_data || exit 1
WORKERS=${WORKERS:-12}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p results/gg_2_3 results/controls
echo "G3B_START $(date -u +%FT%TZ) host $(hostname) workers $WORKERS"

# controls (each in its own log)
nice -n 19 $PY -u g3b.py selftest                 > results/controls/selftest.log 2>&1;        echo "selftest rc=$?"
nice -n 19 $PY -u ctrl_34.py                      > results/controls/ctrl_34.log 2>&1;         echo "ctrl_34 rc=$?"
nice -n 19 $PY -u test_degenerate2.py part2 1     > results/controls/part2.log 2>&1;           echo "part2 rc=$?"
nice -n 19 $PY -u test_degenerate2.py part3 1     > results/controls/part3.log 2>&1;           echo "part3 rc=$?"
nice -n 19 $PY -u test_degenerate.py 1            > results/controls/degenerate_item.log 2>&1; echo "degenerate_item rc=$?"
(nice -n 19 $PY -u g3b.py planted 4 1 all         > results/controls/planted_4_1_all.log 2>&1; echo "planted_4_1 rc=$?") &
(nice -n 19 $PY -u g3b.py planted 4 2 all         > results/controls/planted_4_2_all.log 2>&1; echo "planted_4_2 rc=$?") &
(nice -n 19 $PY -u g3b.py planted 5 1 planted 6   > results/controls/planted_5_1.log 2>&1;     echo "planted_5_1 rc=$?") &
wait
echo "G3B_CONTROLS_DONE $(date -u +%FT%TZ)"

# precheck of all 1,984 items (classes of chi(Pi phi))
nice -n 19 $PY -u g3b.py precheck gg_2_3 0 1984   > results/precheck_gg_2_3.log 2>&1;          echo "precheck rc=$?"
echo "G3B_PRECHECK_DONE $(date -u +%FT%TZ)"

# items: one process per orbit representative, 12 workers
$PY g3b.py reps gg_2_3 2>/dev/null | tr ' ' '\n' > results/reps_gg_2_3.txt
echo "representatives: $(wc -l < results/reps_gg_2_3.txt)"
cat results/reps_gg_2_3.txt | xargs -P $WORKERS -I{} sh -c "nice -n 19 $PY -u g3b.py item gg_2_3 {} >> results/gg_2_3/item_{}.log 2>&1"
echo "G3B_ITEMS_DONE $(date -u +%FT%TZ) results $(ls results/gg_2_3/item_*.json | wc -l)"

# aggregate with three seeded re-runs, then the lifts
nice -n 19 $PY -u g3b.py aggregate gg_2_3 3 20260930 > results/aggregate_gg_2_3.log 2>&1; AGG=$?
echo "G3B_AGG_EXIT $AGG $(date -u +%FT%TZ)"
nice -n 19 $PY -u g3b.py lift gg_2_3 gg_2_4           > results/lift_gg_2_4.log 2>&1; L35=$?
echo "G3B_LIFT35_EXIT $L35 $(date -u +%FT%TZ)"
tail -2 results/lift_gg_2_4.log
# (3,6) unconditionally: the complete list of rank-4 decompositions of g_2 (x) g_4 (empty
# when gamma(3,5) = 5, in which case the base of g_2 (x) g_5 has rank 5 and the exclusion
# is immediate) lifted along one g_5 qubit, dictionary-free, exact tuple hashing
nice -n 19 $PY -u g3b.py lift-direct results/lift_gg_2_4.json gg_2_5 > results/lift_gg_2_5.log 2>&1; L36=$?
echo "G3B_LIFT36_EXIT $L36 $(date -u +%FT%TZ)"
tail -2 results/lift_gg_2_5.log
G35=$(grep -q '^CERTIFIED chi(gg_2_4) >= 5' results/lift_gg_2_4.log && echo 5 || (grep -q '^DECOMPOSITION FOUND' results/lift_gg_2_4.log && echo 4 || echo undecided))
G36=$(grep -q '^CERTIFIED chi(gg_2_5) >= 5' results/lift_gg_2_5.log && echo 5 || (grep -q '^DECOMPOSITION FOUND' results/lift_gg_2_5.log && echo 4 || echo undecided))
echo "G3B_SUMMARY gamma(3,5)=$G35 gamma(3,6)=$G36 aggregate_exit=$AGG $(date -u +%FT%TZ)"
echo "G3B_CHAIN_DONE $(date -u +%FT%TZ)"
