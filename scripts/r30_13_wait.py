"""r30_13_wait.py FILE STRING [SECONDS<=25] -- wait until FILE contains STRING (or time out),
then print the last 3 lines of FILE."""
import sys, time, os
f, s = sys.argv[1], sys.argv[2]
T = min(25.0, float(sys.argv[3]) if len(sys.argv) > 3 else 25.0)
t0 = time.time()
while time.time() - t0 < T:
    if os.path.exists(f) and s in open(f).read():
        break
    time.sleep(1)
lines = open(f).read().splitlines() if os.path.exists(f) else []
print("found" if any(s in l for l in lines) else "timeout", "%.0fs" % (time.time() - t0))
print("\n".join(lines[-3:]))
