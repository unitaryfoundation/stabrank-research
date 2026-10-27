"""Laptop-side poller: optionally sleep, then run box/status2.sh on the Brev
box through `brev exec` and print its output. Run via uv run.

    uv run --extra challenge python experiments/crossletters/poll.py [--sleep 600] [--script status2.sh]
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BOX = "stabrank-crossletters"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sleep", type=float, default=0.0)
    ap.add_argument("--script", default="status2.sh")
    a = ap.parse_args(argv[1:])
    if a.sleep > 0:
        time.sleep(a.sleep)
    script = os.path.join(HERE, "box", a.script)
    r = subprocess.run(["brev", "exec", BOX, "@" + script], capture_output=True, text=True)
    text = (r.stdout + r.stderr).replace("\r", "\n")
    for line in text.splitlines():
        if "waiting for" in line or not line.strip():
            continue
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
