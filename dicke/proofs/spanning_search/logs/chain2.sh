#!/bin/zsh
# lifts of the (1^a, Q) spanning sets to (5^a, Q), then independent verification
PY=/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python
cd /Users/vincent.russo/Projects/genesis/dicke/proofs/spanning_search
best() { ls candidates/candidate_m$1_r*_complex.json | sort -t r -k 2 -n | awk -F'_r' '{print $0}' | python3 -c "
import sys,re
fs=[l.strip() for l in sys.stdin]
fs.sort(key=lambda f:int(re.search(r'_r(\d+)_',f).group(1)))
print(fs[0])"; }
M4=$(best 4); M5=$(best 5); M6=$(best 6); M7=$(best 7)
echo "sources: $M4 $M5 $M6 $M7"
nice -n 19 $PY lift.py $M4 --five 3 --out candidates/candidate_m16_r135_lift.json
nice -n 19 $PY lift.py $M5 --five 3 --out candidates/candidate_m17_r162_lift.json
nice -n 19 $PY lift.py $M6 --five 3 --out candidates/candidate_m18_r216_lift.json
nice -n 19 $PY lift.py $M7 --five 3
nice -n 19 $PY lift.py $M4 --five 4 --out candidates/candidate_m20_r405_lift.json
# small sanity lifts: (1,1,1,1) -> (5,1,1,1) at m = 8 (15 terms) and (1,1,1,2) -> (5,5,1,2)? no: five 1 only
nice -n 19 $PY lift.py $M4 --five 1 --out candidates/candidate_m8_r15_lift.json
nice -n 19 $PY lift.py $M4 --five 2 --out candidates/candidate_m12_r45_lift.json
echo "--- verify small lifts and m16, m17 ---"
for f in candidates/candidate_m8_r15_lift.json candidates/candidate_m12_r45_lift.json candidates/candidate_m16_r135_lift.json candidates/candidate_m17_r162_lift.json; do
  /usr/bin/time -p nice -n 19 $PY ../spanning_vetting/verify_independent.py $f 2>&1 | cut -c1-600
done
