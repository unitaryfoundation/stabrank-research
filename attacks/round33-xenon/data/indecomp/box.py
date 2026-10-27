"""Helper for running the heavy stages on the Brev box.

Everything beyond a few seconds on one core (the m=4 level enumeration,
the candidate census with its MILPs, the long flagged MILP runs) runs on
`stabrank-crossletters` under ~/indecomp, detached, at most 12 workers,
with this script doing the sync, the launch and the log polling from the
laptop without any local compute.

Usage:
    box.py wait [--minutes M]            poll until `brev exec` succeeds
    box.py sync                          rsync the needed files to ~/indecomp
    box.py setup                         create the virtualenv on the box
    box.py run NAME -- CMD...            launch CMD detached, log to ~/indecomp/logs/NAME.log
    box.py tail NAME [--lines N]         show the end of a log
    box.py poll NAME [--minutes M] [--every S] [--until TEXT]
    box.py fetch REMOTE LOCAL            copy a file back
    box.py exec -- CMD...                run a short command on the box
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time

BOX = os.environ.get("INDECOMP_BOX", "stabrank-hword")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REMOTE = "~/indecomp"


def brev_exec(cmd, timeout=240):
    try:
        p = subprocess.run(["brev", "exec", BOX, cmd], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    return p.returncode, p.stdout, p.stderr


def cmd_wait(a):
    t0 = time.time()
    while time.time() - t0 < a.minutes * 60:
        rc, out, err = brev_exec("echo ok; nproc; uptime", timeout=180)
        if rc == 0 and "ok" in out:
            print("box reachable:", out.strip().replace("\n", " | "))
            return 0
        print(f"  not reachable yet ({time.time() - t0:.0f}s): {err.strip().splitlines()[-1][:80] if err.strip() else rc}",
              flush=True)
        time.sleep(a.every)
    print("box not reachable")
    return 1


def cmd_sync(a):
    items = [
        ("experiments/indecomp/", "experiments/indecomp/"),
        ("verify_challenge/", "verify_challenge/"),
        ("research/constructions/common.py", "research/constructions/common.py"),
        ("research/constructions/data/", "research/constructions/data/"),
        ("bounds/", "bounds/"),
    ]
    # brev copy handles the transfer; one call per item keeps it simple
    rc, out, err = brev_exec(f"mkdir -p {REMOTE}/experiments {REMOTE}/research/constructions {REMOTE}/logs "
                             f"{REMOTE}/experiments/indecomp/results")
    print(out, err)
    for src, dst in items:
        local = os.path.join(ROOT, src)
        remote = f"{REMOTE}/{dst}"
        p = subprocess.run(["brev", "copy", local, f"{BOX}:{remote}"], capture_output=True, text=True)
        print(src, "->", remote, p.returncode, (p.stderr or p.stdout).strip()[-200:])
    return 0


def cmd_setup(a):
    uv = "~/.local/bin/uv"
    script = (f"cd {REMOTE} && (test -d venv || {uv} venv venv --python 3.12) && "
              f"{uv} pip install --python venv/bin/python -q 'numpy>=1.26,<3' 'scipy>=1.11,<2' 'sympy>=1.12' && "
              f"./venv/bin/python -c 'import numpy, scipy, sympy; print(numpy.__version__, scipy.__version__, sympy.__version__)'")
    rc, out, err = brev_exec(script, timeout=900)
    print(rc, out, err[-500:])
    return rc


def cmd_run(a):
    cmd = " ".join(a.cmd)
    # one BLAS thread per worker process: the workers are the parallelism
    env = "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"
    script = (f"cd {REMOTE} && mkdir -p logs && {env} setsid nohup nice -n 10 {cmd} "
              f"> logs/{a.name}.log 2>&1 < /dev/null & disown; echo launched")
    rc, out, err = brev_exec(f"bash -c '{script}'", timeout=60)
    print(rc, out.strip(), err.strip()[-300:])
    return rc


def cmd_tail(a):
    rc, out, err = brev_exec(f"tail -n {a.lines} {REMOTE}/logs/{a.name}.log")
    print(out if rc == 0 else err[-500:])
    return rc


def cmd_poll(a):
    t0 = time.time()
    last = ""
    while time.time() - t0 < a.minutes * 60:
        rc, out, err = brev_exec(f"tail -n {a.lines} {REMOTE}/logs/{a.name}.log; echo; "
                                 f"pgrep -f '{a.match or a.name}' | wc -l")
        if rc == 0:
            if out != last:
                print(f"--- {time.time() - t0:.0f}s\n{out}", flush=True)
                last = out
            if a.until and a.until in out:
                print("done marker seen")
                return 0
            lines = out.strip().splitlines()
            if lines and lines[-1].strip() == "0" and a.match:
                print("process gone")
                return 0
        else:
            print(f"  exec failed ({time.time() - t0:.0f}s)", flush=True)
        time.sleep(a.every)
    return 0


def cmd_fetch(a):
    p = subprocess.run(["brev", "copy", f"{BOX}:{a.remote}", a.local], capture_output=True, text=True)
    print(p.returncode, (p.stderr or p.stdout).strip()[-300:])
    return p.returncode


def cmd_exec(a):
    rc, out, err = brev_exec(" ".join(a.cmd), timeout=a.timeout)
    print(out)
    if err.strip():
        print(err[-800:], file=sys.stderr)
    return rc


def main(argv):
    global BOX
    if len(argv) > 2 and argv[1] == "--box":
        BOX = argv[2]
        argv = argv[:1] + argv[3:]
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("wait"); p.add_argument("--minutes", type=float, default=9); p.add_argument("--every", type=float, default=30)
    sub.add_parser("sync")
    sub.add_parser("setup")
    p = sub.add_parser("run"); p.add_argument("name"); p.add_argument("cmd", nargs=argparse.REMAINDER)
    p = sub.add_parser("tail"); p.add_argument("name"); p.add_argument("--lines", type=int, default=30)
    p = sub.add_parser("poll"); p.add_argument("name"); p.add_argument("--minutes", type=float, default=9)
    p.add_argument("--every", type=float, default=60); p.add_argument("--until", default=None)
    p.add_argument("--lines", type=int, default=12); p.add_argument("--match", default=None)
    p = sub.add_parser("fetch"); p.add_argument("remote"); p.add_argument("local")
    p = sub.add_parser("exec"); p.add_argument("--timeout", type=int, default=240); p.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args(argv[1:])
    if hasattr(a, "cmd") and isinstance(getattr(a, "cmd"), list) and a.cmd and a.cmd[0] == "--":
        a.cmd = a.cmd[1:]
    return {"wait": cmd_wait, "sync": cmd_sync, "setup": cmd_setup, "run": cmd_run, "tail": cmd_tail,
            "poll": cmd_poll, "fetch": cmd_fetch, "exec": cmd_exec}[argv[1]](a)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
