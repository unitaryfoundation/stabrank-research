"""Route 40: wait up to 25 s for a log file to grow; print its tail."""
import os
import sys
import time

path = sys.argv[1]
size0 = os.path.getsize(path)
t0 = time.time()
while time.time() - t0 < 25 and os.path.getsize(path) == size0:
    time.sleep(1)
with open(path) as fh:
    print(fh.read()[-600:])
