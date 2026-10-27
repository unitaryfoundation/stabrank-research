"""Detached launcher used on the box: box_launch.py <logname> <script.py> [args...]

Starts `nice -n 10 .venv/bin/python -u script.py args` in its own session with
all file descriptors redirected to logs/<logname>.log, so the ssh call that
invoked it returns immediately.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    name = sys.argv[1]
    cmd = ["nice", "-n", "10", os.path.join(HERE, ".venv", "bin", "python"), "-u"] + sys.argv[2:]
    os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
    log = open(os.path.join(HERE, "logs", name + ".log"), "ab")
    p = subprocess.Popen(cmd, cwd=HERE, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True, close_fds=True)
    print("launched pid", p.pid, "->", name)


if __name__ == "__main__":
    main()
