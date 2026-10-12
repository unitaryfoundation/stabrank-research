"""Route 48: wait up to 25 s for a log file to grow, then print its line count (no compute)."""
import sys, time, os

p = sys.argv[1]; n0 = os.path.getsize(p)
for _ in range(25):
    time.sleep(1)
    if os.path.getsize(p) != n0:
        break
print(p, "lines:", sum(1 for _ in open(p)))
