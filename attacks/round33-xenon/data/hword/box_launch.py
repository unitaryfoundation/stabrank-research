"""Process launcher for the Brev box (invoked as .venv/bin/python box_launch.py CMD).

  fix      kill the oversubscribed brute-force job, restart it with
           single-threaded BLAS, and start the 10-word k=6 search
  status   print load and the running python jobs plus log tails
  ilp8     start the k=8 MILP (6 threads, 4h)
"""

from __future__ import annotations

import os
import subprocess
import sys
import time

HOME = os.path.expanduser("~/hword")
PY = os.path.join(HOME, ".venv", "bin", "python")
ENV1 = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")


def launch(args: list[str], log: str, env: dict[str, str]) -> None:
    out = open(os.path.join(HOME, "logs", log), "w")
    subprocess.Popen([PY, "-u"] + args, cwd=HOME, stdout=out, stderr=subprocess.STDOUT, env=env, start_new_session=True)


def status() -> None:
    print(subprocess.run(["uptime"], capture_output=True, text=True).stdout.strip())
    ps = subprocess.run(["pgrep", "-af", "python -u"], capture_output=True, text=True).stdout
    print("\n".join(l for l in ps.splitlines() if "pgrep" not in l and "bruteforce" not in l))
    print("bruteforce procs:", sum(1 for l in ps.splitlines() if "bruteforce" in l))
    for name in sorted(os.listdir(os.path.join(HOME, "logs"))):
        path = os.path.join(HOME, "logs", name)
        lines = open(path, errors="replace").read().splitlines()
        keep = [l for l in lines if not l.strip().startswith(("0.", "1.", "-0.", "-1.")) and len(l) < 200]
        print(f"=== {name} ({len(lines)} lines)")
        for l in keep[-6:]:
            print("   ", l)


def main() -> None:
    cmd = sys.argv[1]
    os.makedirs(os.path.join(HOME, "logs"), exist_ok=True)
    if cmd == "fix":
        subprocess.run(["pkill", "-f", "bruteforce_rank2.py --all"])
        time.sleep(2)
        launch(["bruteforce_rank2.py", "--all", "8"], "bruteforce_k6.log", ENV1)
        launch(["search_w6_10.py", "10"], "w6_10word.log", ENV1)
        time.sleep(5)
        status()
    elif cmd == "status":
        status()
    elif cmd == "ilp8":
        launch(["run_ilp.py", "8", "14400", "6"], "ilp_k8.log", dict(os.environ))
        time.sleep(3)
        status()
    elif cmd == "cap20":
        # shared box: keep only the two exact searches (8 + 10 processes)
        for pat in ("run_ilp.py 6", "run_ilp.py 7", "substitution.py ilp 5", "substitution.py ilp 4"):
            subprocess.run(["pkill", "-f", pat])
        time.sleep(2)
        status()
    elif cmd == "relaunch_j4":
        launch(["substitution.py", "ilp", "4", "7200", "8"], "subst_j4_rerun.log", dict(os.environ))
        time.sleep(3)
        status()
    elif cmd == "sym2":
        # symmetric-relaxation filter on the mult-4 candidates, n processes
        n = sys.argv[2] if len(sys.argv) > 2 else "2"
        launch(["sym_filter.py", n], "sym_filter.log", ENV1)
        time.sleep(3)
        status()
    elif cmd == "np2l3":
        n = sys.argv[2] if len(sys.argv) > 2 else "10"
        launch(["np2_level3.py", n], "np2_level3.log", ENV1)
        time.sleep(3)
        status()
    elif cmd == "kill6dup":
        subprocess.run(["pkill", "-f", "run_ilp.py 6 10800"])
        time.sleep(1)
        status()
    elif cmd == "restart6":
        # the k=6 MILP died silently next to the 201M-nonzero k=7 model; drop
        # k=7 (its root LP alone is out of reach) and rerun k=6 with 8 threads
        subprocess.run(["pkill", "-f", "run_ilp.py 7"])
        time.sleep(2)
        launch(["run_ilp.py", "6", "10800", "8"], "ilp_k6_rerun.log", dict(os.environ))
        time.sleep(3)
        print(subprocess.run(["free", "-g"], capture_output=True, text=True).stdout)
        status()


if __name__ == "__main__":
    main()
