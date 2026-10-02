"""Run a research script under a hard memory watchdog.

    uv run --with numpy python -u scripts/run_capped.py --gib 3 scripts/foo.py ARGS...

The child is killed (SIGKILL) as soon as EITHER
  * its resident set exceeds --gib gibibytes, OR
  * the machine's free+inactive memory drops below --floor gibibytes,
and the reason is printed to stderr and to the log.

macOS refuses setrlimit(RLIMIT_AS), so this external watchdog is the only
reliable cap.  On 12 Sept 2026 five concurrent dense searches took the laptop
down; nothing in this repo should be launched without it.
"""
import argparse, os, signal, subprocess, sys, time


def mem_gib(pid):
    """(resident, virtual) size of pid in GiB."""
    try:
        out = subprocess.run(["ps", "-o", "rss=,vsz=", "-p", str(pid)],
                             capture_output=True, text=True).stdout.split()
        if len(out) < 2:
            return 0.0, 0.0
        return int(out[0]) / (1 << 20), int(out[1]) / (1 << 20)
    except Exception:
        return 0.0, 0.0


def free_gib():
    """free + inactive + speculative pages, in GiB (macOS vm_stat)."""
    try:
        out = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
        page = 4096
        vals = {}
        for line in out.splitlines():
            if line.startswith("Mach Virtual Memory Statistics"):
                if "page size of" in line:
                    page = int(line.split("page size of")[1].split()[0])
                continue
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip().rstrip(".")
                if v.isdigit():
                    vals[k.strip()] = int(v)
        pages = vals.get("Pages free", 0) + vals.get("Pages inactive", 0) + vals.get("Pages speculative", 0)
        return pages * page / (1 << 30)
    except Exception:
        return 1e9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gib", type=float, default=3.0, help="max RSS of the child, GiB")
    ap.add_argument("--floor", type=float, default=6.0, help="kill if system free memory drops below this, GiB")
    ap.add_argument("--poll", type=float, default=0.5)
    ap.add_argument("--vsz", type=float, default=0,
                    help="max virtual size of the child, GiB; 0 (default) disables the check. "
                         "Use 0 to disable (numpy on macOS routinely reserves "
                         "hundreds of GiB of address space, which is harmless: "
                         "the RSS cap and the free-memory floor are the real guards).")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        sys.exit("nothing to run")
    if cmd[0].endswith(".py"):
        cmd = [sys.executable, "-u"] + cmd
    env = dict(os.environ)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
              "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        env.setdefault(v, "1")
    p = subprocess.Popen(cmd, env=env)
    peak = 0.0
    try:
        while p.poll() is None:
            time.sleep(a.poll)
            r, v = mem_gib(p.pid)
            peak = max(peak, r)
            if r > a.gib:
                os.kill(p.pid, signal.SIGKILL)
                print(f"\n[run_capped] KILLED: RSS {r:.2f} GiB > cap {a.gib} GiB", flush=True)
                sys.exit(137)
            vcap = a.vsz
            if vcap > 0 and v > vcap:
                os.kill(p.pid, signal.SIGKILL)
                print(f"\n[run_capped] KILLED: virtual size {v:.2f} GiB (reservation runaway)", flush=True)
                sys.exit(137)
            f = free_gib()
            if f < a.floor:
                os.kill(p.pid, signal.SIGKILL)
                print(f"\n[run_capped] KILLED: system free memory {f:.2f} GiB < floor {a.floor} GiB "
                      f"(child RSS {r:.2f} GiB)", flush=True)
                sys.exit(137)
    except KeyboardInterrupt:
        p.kill(); raise
    print(f"[run_capped] done, peak RSS {peak:.2f} GiB, exit {p.returncode}", flush=True)
    sys.exit(p.returncode)


if __name__ == "__main__":
    main()
