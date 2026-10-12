"""r29_49_run.py -- launch K copies of the C enumeration r29_49_u4 (box driver).
Usage: python3 -u r29_49_run.py INPUT K TAG [k0 k1 ...]   (default: all k in 0..K-1)
Outputs logs/r29_49_u4_TAG_k.out (spans) and .log (progress)."""
import sys
import subprocess
import time

inp, K, tag = sys.argv[1], int(sys.argv[2]), sys.argv[3]
ks = [int(k) for k in sys.argv[4:]] or list(range(K))
t0 = time.time()
procs = []
for k in ks:
    out = open('logs/r29_49_u4_%s_%d.out' % (tag, k), 'w')
    err = open('logs/r29_49_u4_%s_%d.log' % (tag, k), 'w')
    procs.append((k, subprocess.Popen(['scripts/r29_49_u4', inp, str(k), str(K)], stdout=out, stderr=err)))
for k, p in procs:
    p.wait()
    print('k', k, 'exit', p.returncode, 'at %.0f s' % (time.time() - t0), flush=True)
print('ALL DONE %.0f s' % (time.time() - t0), flush=True)
