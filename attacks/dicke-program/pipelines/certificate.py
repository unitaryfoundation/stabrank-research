"""Certificates for chi(D(7,2)) >= 5 and chi(W_9) >= 5 from the deep-stage
aggregates (NOTES.md, section 6).

    certificate.py D72 [aggregate options]
    certificate.py W9  [aggregate options]

D72: runs aggregate.py D72 (all batches present, hashes verify, lists
re-enumerated, no undecided or refused item, no hit a rank-4
decomposition, re-runs match on their decision content) and, when it
passes, prints the content hashes of the batch records and the statement
of which fields the re-run check compared (NOTES.md 8.10; the legacy
deterministic_sha256, which also covers matcher settings and paths, is
informational), then checks that stage 0
(data/stage0_D72_*_hits.json is absent or empty, i.e. the 171 s run of
step_i_stage0.py D72 found no decomposition; its log line is the record)
and prints `CERTIFIED chi(D(7,2)) >= 5`.

W9: runs aggregate.py W7 (same checks; hits are the rank-4 decompositions
of W_7 without a coordinate fixed to 1), requires the stage-0 files for
W_7 with presence patterns up to 3 (data/stage0_W7_0_272_p3_hits.json, or
the p2 file plus the pattern-3 files) and lifts every rank-4 decomposition
of W_7 found, stage 0 and deep stage together, to W_8 = |0> W_7 + |1> |0^7>
and every lift to W_9 = |0> W_8 + |1> |0^8> with dicke_lib.lift_all_to
(Lemma 5.4 of the notes). Prints `CERTIFIED chi(W_9) >= 5` when the
aggregate passes, stage 0 is complete, and no lift to W_9 exists; a lift
found is printed as a rank-4 decomposition of W_9. Exit 0 when certified,
1 otherwise.
"""
import glob
import json
import os
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import dicke_lib as dl  # noqa: E402
from stabrank_verify import stabilizer_vector  # noqa: E402


def run_aggregate(which, extra):
    """Runs aggregate.py, forwards its output, and, when it passed, repeats
    under the certificate's own heading the content hashes of the batch
    records and the statement of which fields the re-run check compared
    (NOTES.md 8.10), so that the certificate shows what it rests on."""
    cmd = [sys.executable, os.path.join(cm.HERE, "aggregate.py"), which] + extra
    proc = subprocess.run(cmd, cwd=cm.ROOT, text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    if proc.stderr:
        sys.stdout.write(proc.stderr[-2000:])
    if proc.returncode == 0:
        lines = proc.stdout.splitlines()
        hashes = [ln for ln in lines if ln.startswith("content hashes:")]
        compares = [ln for ln in lines if ln.startswith("recheck compares:")]
        rechecks = [ln.strip() for ln in lines if ln.startswith("  batch ") and "content hash" in ln]
        print(f"certificate basis ({which} aggregate):")
        for ln in hashes + rechecks:
            print(f"  {ln.strip()}")
        for ln in compares:
            print(f"  the re-run check compares the decision content only: {ln[len('recheck compares: '):]}")
        if not hashes or not compares:
            print("NOT CERTIFIED: the aggregate output carries no content hashes or compared-field statement")
            return 1
    return proc.returncode


def main(argv):
    what = argv[1]
    extra = argv[2:]
    t0 = time.time()
    if what == "D72":
        rc = run_aggregate("D72", extra)
        if rc != 0:
            print(f"NOT CERTIFIED: aggregate exit {rc}")
            return 1
        files = glob.glob(os.path.join(cm.DATA, "stage0_D72_*_hits.json"))
        hits = sum(len(json.load(open(f))) for f in files)
        if hits:
            print(f"NOT CERTIFIED: stage 0 recorded {hits} rank-4 decompositions of D(7,2)")
            return 1
        print("stage 0 for D(7,2): no decomposition with a coordinate fixed to 1 (step_i_stage0.py D72, 16,974,593 "
              "residuals, none a stabilizer state)")
        print("CERTIFIED chi(D(7,2)) >= 5")
        return 0
    if what != "W9":
        raise SystemExit("usage: certificate.py D72|W9")
    rc = run_aggregate("W7", extra)
    if rc != 0:
        print(f"NOT CERTIFIED: aggregate exit {rc}")
        return 1
    # stage 0 completeness: presence patterns up to 3 for all 272 bases
    p3 = sorted(glob.glob(os.path.join(cm.DATA, "stage0_W7_*_p3_hits.json")))
    p2 = sorted(glob.glob(os.path.join(cm.DATA, "stage0_W7_*_p2_hits.json")))
    ranges = []
    for fn in p3:
        parts = os.path.basename(fn).split("_")
        ranges.append((int(parts[2]), int(parts[3])))
    ranges.sort()
    covered = ranges and ranges[0][0] == 0 and ranges[-1][1] == 272 and all(
        ranges[i][1] == ranges[i + 1][0] for i in range(len(ranges) - 1))
    if not covered:
        print(f"NOT CERTIFIED: stage 0 for W_7 with presence patterns up to 3 does not cover the 272 bases "
              f"(pattern-3 files: {ranges})")
        return 1
    decs = []
    for fn in p3 + p2:
        for dec in json.load(open(fn)):
            decs.append([np.array([complex(x) for x in stabilizer_vector(t, 2, 7)]) for t in dec])
    deep = json.load(open(os.path.join(cm.RESULTS, "W7", "deep_decompositions.json")))
    if not deep["complete"]:
        print("NOT CERTIFIED: the deep-stage decomposition list is partial")
        return 1
    for codes in deep["decompositions"]:
        decs.append([cm.term_from_codes(c) for c in codes])
    seen = {}
    for terms in decs:
        seen.setdefault(dl.dec_key(terms), terms)
    decs = list(seen.values())
    print(f"{len(decs)} distinct rank-4 decompositions of W_7 (stage 0 and deep stage); lifting to W_8 and W_9")
    w7, w8 = dl.dicke(7, 1), dl.dicke(8, 1)
    zero7 = np.zeros(1 << 7, dtype=complex)
    zero7[0] = 1.0
    zero8 = np.zeros(1 << 8, dtype=complex)
    zero8[0] = 1.0
    scale7 = np.sqrt(7 / 8)                      # W_8 = sqrt(7/8) |0> W_7 + sqrt(1/8) |1> |0^7>
    lifts8, gap8 = dl.lift_all_to(decs, w8, scale7 * w7, np.sqrt(1 / 8) * zero7, 7, 0, label="W_7 -> W_8")
    print(f"{len(lifts8)} rank-4 decompositions of W_8 from the lifts")
    if not lifts8:
        print("CERTIFIED chi(W_9) >= 5")
        return 0
    w9 = dl.dicke(9, 1)
    lifts9, gap9 = dl.lift_all_to(lifts8, w9, np.sqrt(8 / 9) * w8, np.sqrt(1 / 9) * zero8, 8, 0, label="W_8 -> W_9")
    if lifts9:
        print(f"DECOMPOSITION FOUND: {len(lifts9)} rank-4 decompositions of W_9; chi(W_9) = 4")
        return 1
    print(f"no lift to W_9 (every rejected assignment misses by at least {gap9:.2e}); {time.time() - t0:.0f}s")
    print("CERTIFIED chi(W_9) >= 5")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
