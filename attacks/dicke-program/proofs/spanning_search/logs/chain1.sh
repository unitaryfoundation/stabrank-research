#!/bin/zsh
PY=/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python
cd /Users/vincent.russo/Projects/genesis/dicke/proofs/spanning_search
while pgrep -f "search.py --profile 5 5 5" > /dev/null; do sleep 5; done
nice -n 19 $PY search.py --profile 1 1 1 1 --minutes 0.5 --seed 1 --complex --target 5 > logs/m4_1111.log 2>&1
nice -n 19 $PY search.py --profile 1 1 1 2 --minutes 0.5 --seed 1 --complex --target 6 > logs/m5_1112.log 2>&1
nice -n 19 $PY search.py --profile 1 1 1 3 --minutes 1 --seed 1 --complex --target 8 > logs/m6_1113.log 2>&1
nice -n 19 $PY search.py --profile 1 1 1 4 --minutes 8 --seed 1 --complex --target 11 > logs/m7_1114.log 2>&1
for f in logs/m4_1111.log logs/m5_1112.log logs/m6_1113.log logs/m7_1114.log; do grep -E 'dictionary|finished' $f | cut -c1-150; done
ls candidates | grep -E 'm4_|m5_|m6_|m7_'
