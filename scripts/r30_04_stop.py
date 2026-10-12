"""r30_04_stop.py -- route 04 housekeeping: stop this route's own runaway r30_04_k3c.py validation
job (it prints every 3-ancilla lift of a 0/1 vector and its log grows by MBs per minute).
Only processes whose command line contains 'scripts/r30_04_k3c.py' are signalled (SIGTERM).
Usage: python scripts/r30_04_stop.py
"""
import os, signal, subprocess

if __name__ == '__main__':
    me = os.getpid()
    out = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True).stdout
    hit = []
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        pid, cmd = line.split(None, 1)
        if int(pid) != me and "scripts/r30_04_k3c.py" in cmd and "r30_04_stop" not in cmd:
            hit.append((int(pid), cmd[:120]))
    for pid, cmd in hit:
        try:
            os.kill(pid, signal.SIGTERM)
            print("SIGTERM", pid, cmd)
        except ProcessLookupError:
            print("gone", pid)
    print("done, %d processes signalled" % len(hit))
