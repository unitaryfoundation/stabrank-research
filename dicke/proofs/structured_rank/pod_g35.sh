#!/bin/bash
# gamma(3,5) and gamma(3,6) from the complete psi_{3,4} list of the one-up lift
# (results/oneup_gg_2_3.json, 11,208 decompositions). Budget: at most 3 processes of this
# project at a time, well under 12 GB in total (each lift holds one list of five- or
# six-qubit vectors).
#   1. all-visible lift gg_2_3 -> gg_2_4 (bit 5, the top qubit of g_4), two shards, merged:
#      zero decompositions certifies chi(gg_2_4) >= 5, that is, gamma(3,5) >= 5;
#   2. planted controls at that level (three seeds) in parallel;
#   3. if decompositions exist, they are the complete list of four-term decompositions of
#      gg_2_4 (the slice is all-visible since gamma(3,4) = 4), lifted to gg_2_5 (bit 6),
#      two shards, merged, with planted controls.
# Launch: setsid nohup bash /root/sr/structured_rank/pod_g35.sh > /root/logs/sr_g35.log 2>&1 < /dev/null & disown
# Markers: SR_G35_START, SR_G35_LIFT24_SHARD{0,1}_EXIT, SR_G35_CONTROLS_EXIT, SR_G35_LIFT24_EXIT,
# SR_G36_LIFT25_SHARD{0,1}_EXIT, SR_G36_CONTROLS_EXIT, SR_G36_LIFT25_EXIT, SR_G35_DONE.
set -u
cd /root/sr/structured_rank || exit 1
P=/root/g3b/.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "SR_G35_START $(date -u +%FT%TZ)"
for i in 0 1; do
  (nice -n 19 $P -u avlift.py lift results/oneup_gg_2_3.json gg_2_4 5 oneup_gg_2_4 --shard=$i/2 > results/logs/avlift_oneup_gg_2_4_shard_$i.log 2>&1; echo "SR_G35_LIFT24_SHARD${i}_EXIT $? $(date -u +%FT%TZ)") &
done
(nice -n 19 $P -u avlift.py planted results/oneup_gg_2_3.json gg_2_4 5 21 > results/logs/avlift_oneup_gg_2_4_controls.log 2>&1; echo "SR_G35_CONTROLS_EXIT $? $(date -u +%FT%TZ)") &
wait
nice -n 19 $P -u avlift.py merge oneup_gg_2_4 2 > results/logs/avlift_oneup_gg_2_4.log 2>&1; echo "SR_G35_LIFT24_EXIT $? $(date -u +%FT%TZ)"
tail -2 results/logs/avlift_oneup_gg_2_4.log
if grep -q '^DECOMPOSITION FOUND' results/logs/avlift_oneup_gg_2_4.log; then
  for i in 0 1; do
    (nice -n 19 $P -u avlift.py lift results/avlift_oneup_gg_2_4.json gg_2_5 6 oneup_gg_2_5 --shard=$i/2 > results/logs/avlift_oneup_gg_2_5_shard_$i.log 2>&1; echo "SR_G36_LIFT25_SHARD${i}_EXIT $? $(date -u +%FT%TZ)") &
  done
  (nice -n 19 $P -u avlift.py planted results/avlift_oneup_gg_2_4.json gg_2_5 6 22 > results/logs/avlift_oneup_gg_2_5_controls.log 2>&1; echo "SR_G36_CONTROLS_EXIT $? $(date -u +%FT%TZ)") &
  wait
  nice -n 19 $P -u avlift.py merge oneup_gg_2_5 2 > results/logs/avlift_oneup_gg_2_5.log 2>&1; echo "SR_G36_LIFT25_EXIT $? $(date -u +%FT%TZ)"
  tail -2 results/logs/avlift_oneup_gg_2_5.log
else
  echo "gamma(3,5) >= 5 certified: the base slice gg_2_4 of gg_2_5 has rank 5, so no four-term decomposition of gg_2_5 exists (Note 5, Lemma 4); gamma(3,6) >= 5"
fi
echo "SR_G35_DONE $(date -u +%FT%TZ)"
