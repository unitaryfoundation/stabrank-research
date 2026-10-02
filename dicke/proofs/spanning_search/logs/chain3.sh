#!/bin/zsh
PY=/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python
cd /Users/vincent.russo/Projects/genesis/dicke/proofs/spanning_search
for f in candidates/candidate_m15_r108_real.json candidates/candidate_m18_r216_lift.json candidates/candidate_m19_r324_lift.json candidates/candidate_m20_r405_lift.json; do
  echo "== $f"; /usr/bin/time -p nice -n 19 $PY ../spanning_vetting/verify_independent.py $f 2>&1 | cut -c1-700
done
echo "== exponent constants"; nice -n 19 $PY exponent_constants.py
echo "== sweep m=8,9,10"; nice -n 19 $PY sweep.py --m 8 9 10 --minutes 0.25 --seed 1 2>&1 | cut -c1-200
echo "== done"
