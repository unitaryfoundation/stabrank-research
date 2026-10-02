"""Run one Python script in the foreground under nice 19 with a wall-clock cap.

    python runcap.py SECONDS script.py [args...]

The child starts its own session so the whole process group can be killed
on timeout (macOS has no `timeout`). Single-threaded BLAS is forced so a
run is one process, one core.
"""
import os
import signal
import subprocess
import sys
import time

cap = float(sys.argv[1])
cmd = [sys.executable] + sys.argv[2:]
env = dict(os.environ)
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
          "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    env[v] = "1"
t0 = time.time()
p = subprocess.Popen(cmd, start_new_session=True, env=env,
                     preexec_fn=lambda: os.nice(19))
try:
    rc = p.wait(timeout=cap)
except subprocess.TimeoutExpired:
    os.killpg(os.getpgid(p.pid), signal.SIGKILL)
    p.wait()
    print(f"[runcap] KILLED after {cap:.0f}s cap", flush=True)
    sys.exit(124)
print(f"[runcap] exit {rc} after {time.time() - t0:.1f}s wall", flush=True)
sys.exit(rc)
