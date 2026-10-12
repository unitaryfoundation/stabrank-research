"""r30_19_wait.py -- route 19: wait (at most 28 s) until a route-19 log contains 'DONE', then print its
last lines.  Usage: python scripts/r30_19_wait.py attacks/round30-structure/logs/r30_19_<name>.log"""
import sys, time

path = sys.argv[1]
assert "/logs/r30_19_" in path
t0 = time.time()
while time.time() - t0 < 28:
    with open(path) as f:
        txt = f.read()
    if "DONE" in txt:
        break
    time.sleep(2)
print("\n".join(txt.strip().splitlines()[-3:]))
