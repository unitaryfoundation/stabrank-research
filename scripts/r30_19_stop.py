"""r30_19_stop.py -- route 19 housekeeping: list (default) or SIGTERM ('kill') this route's own
jobs, i.e. processes whose command line contains 'scripts/r30_19_<NAME>.py' (NAME given, e.g. k3).
Usage: python scripts/r30_19_stop.py NAME [kill]"""
import os, sys, signal, subprocess

if __name__ == '__main__':
    name = "scripts/r30_19_%s.py" % sys.argv[1]
    kill = len(sys.argv) > 2 and sys.argv[2] == "kill"
    me = os.getpid()
    out = subprocess.run(["ps", "-axo", "pid=,etime=,command="], capture_output=True, text=True).stdout
    hit = []
    for line in out.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) < 3:
            continue
        pid, et, cmd = parts
        if int(pid) != me and name in cmd and "r30_19_stop" not in cmd:
            hit.append((int(pid), et, cmd[:110]))
    for pid, et, cmd in hit:
        print(pid, et, cmd)
        if kill:
            try:
                os.kill(pid, signal.SIGTERM)
                print("  SIGTERM sent")
            except ProcessLookupError:
                print("  gone")
    print("%d matching processes" % len(hit))
