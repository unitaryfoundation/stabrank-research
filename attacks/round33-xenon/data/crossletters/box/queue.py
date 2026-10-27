"""Job queue for the box: at most MAXJ solver processes at once, each under
nice -n 10 and pinned to CPUs 0-19, logs to results/<name>.log, status to
results/queue_status.json. Stdlib only.

    python3 experiments/crossletters/box/queue.py jobs.txt [--max 10]

jobs.txt: one job per line, "name|command" (command run with bash -c from
~/stabrank). Lines starting with # are skipped.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time

ROOT = os.path.expanduser("~/stabrank")
RESULTS = os.path.join(ROOT, "experiments/crossletters/results")


def main(argv):
    jobs_file = argv[1]
    maxj = 10
    if "--max" in argv:
        maxj = int(argv[argv.index("--max") + 1])
    jobs = []
    with open(jobs_file) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, cmd = line.split("|", 1)
            jobs.append((name.strip(), cmd.strip()))
    os.makedirs(RESULTS, exist_ok=True)
    status = {name: {"state": "queued"} for name, _ in jobs}
    running = {}
    pending = list(jobs)
    tag = os.path.splitext(os.path.basename(jobs_file))[0]

    def dump():
        with open(os.path.join(RESULTS, f"queue_status_{tag}.json"), "w") as f:
            json.dump(status, f, indent=1)

    dump()
    while pending or running:
        while pending and len(running) < maxj:
            name, cmd = pending.pop(0)
            log = open(os.path.join(RESULTS, f"{name}.log"), "w")
            p = subprocess.Popen(["taskset", "-c", "0-19", "nice", "-n", "10", "bash", "-c", cmd],
                                 cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
            running[name] = (p, log, time.time())
            status[name] = {"state": "running", "pid": p.pid, "start": time.time()}
            dump()
        for name in list(running):
            p, log, t0 = running[name]
            rc = p.poll()
            if rc is not None:
                log.close()
                status[name] = {"state": "done", "rc": rc, "wall_s": round(time.time() - t0, 1)}
                del running[name]
                dump()
        time.sleep(10)
    dump()
    print("QUEUE DONE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
