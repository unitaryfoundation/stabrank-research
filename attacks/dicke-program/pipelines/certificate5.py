"""Certificate for chi(D(7,2)) >= 6 from the rank-5 aggregate (deep5.py).

    certificate5.py D72 [aggregate5 options]

Runs aggregate5.py D72 (partition complete; census summary complete at
min_depth 2 with every unit file present and hashed; lists hashed and
re-checked; every batch present, hashed, tiling the items and the census
units; no undecided or refused item; every flat configuration of every
item decided; every hit re-decided and none a rank-5 decomposition; K
batches re-run and equal on their decision content), repeats under
"certificate basis" the content hashes and the compared-field statement,
then states the inputs from the rank-4 certificate it rests on (the
census of the 4-term and 3-term bases, the degenerate lists, the depth
theorem for filters F1 to F3) and prints `CERTIFIED chi(D(7,2)) >= 6`.
Exit 0 when certified, 1 otherwise.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import deep5 as d5  # noqa: E402


def main(argv):
    which = argv[1]
    extra = argv[2:]
    cmd = [sys.executable, os.path.join(cm.HERE, "aggregate5.py"), which] + extra
    proc = subprocess.run(cmd, cwd=cm.ROOT, text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    if proc.stderr:
        sys.stdout.write(proc.stderr[-2000:])
    if proc.returncode == 2:
        print("NOT CERTIFIED: a rank-5 decomposition was found; chi(D(7,2)) = 5")
        return 1
    if proc.returncode != 0:
        print(f"NOT CERTIFIED: aggregate exit {proc.returncode}")
        return 1
    lines = proc.stdout.splitlines()
    hashes = [ln for ln in lines if ln.startswith("content hashes:")]
    compares = [ln for ln in lines if ln.startswith("recheck compares:")]
    rechecks = [ln.strip() for ln in lines if ln.startswith("  batch ") and "content hash" in ln]
    stages = [ln for ln in lines if ln.startswith("stage ")]
    if not hashes or not compares:
        print("NOT CERTIFIED: the aggregate output carries no content hashes or compared-field statement")
        return 1
    print(f"certificate basis ({which} rank-5 aggregate):")
    for ln in stages + hashes + rechecks:
        print(f"  {ln.strip()}")
    for ln in compares:
        print(f"  the re-run check compares the decision content only: {ln[len('recheck compares: '):]}")
    part = cm.load_hashed(os.path.join(d5.DATA, f"partition5_{which}.json"), "partition")
    print(f"  census: {part['census5_survivors']} independent full 5-covers of depth >= 2 over {len(part['census5_units'])} "
          f"units ({part['census5_discarded']} of depth <= 1 discarded by filter F1; depth histogram "
          f"{part['census5_depth_hist']}); lists {part['lists5_counts']}")
    print("  rests on: the rank-4 certificate's censuses of the 4-term and 3-term bases and its degenerate lists "
          "(CERTIFIED chi(D(7,2)) >= 5, results/D72_logs); the depth theorem of Note 08f for filters F1, F2, F3; "
          "the slice structure and symmetry lemmas of Note 05b")
    print("CERTIFIED chi(D(7,2)) >= 6")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
