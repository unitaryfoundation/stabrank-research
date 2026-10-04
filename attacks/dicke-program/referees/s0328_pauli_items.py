"""Re-decision of the stage H3 items that the two-pass matcher decided alone.

    s0328_pauli_items.py [--first SEC] [--long SEC] [--batches K K ...]
    s0328_pauli_items.py --long SEC --candidates a b c  a b c ...   (last option)

Eleven H3 batch records of results/D72 carry one item each with
matcher_used "pauli" (solution_hist key "skeletons 0"): the hidden matcher
exceeded the 60 s first cap on the pod and the two-pass matcher
(pauli_match.py) returned no skeleton. The records do not name these
items. This script finds them and decides them again with the hidden
matcher alone: for every item of those batches that is not listed under
`fallbacks` (those were decided by the hidden matcher on the pod), the
hidden matcher runs under --first seconds; the items over that cap are the
candidates, and each is then run under --long seconds. An item is decided
when the run finishes; a hit would be printed.

The H3 item list is rebuilt from data/census_D72_3.json and
data/degenerate_D72.json in the order of deep_common.stage_items; the H3
ids are consecutive, so id - (first H3 id) indexes that list.
"""
import glob
import json
import os
import signal
import sys
import time

import s0328_env
import numpy as np  # noqa: F401

import dicke_lib as dl
import dicke_cover as dc
import hidden_match as hm


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def main():
    first = float(sys.argv[sys.argv.index("--first") + 1]) if "--first" in sys.argv else 40.0
    long_cap = float(sys.argv[sys.argv.index("--long") + 1]) if "--long" in sys.argv else 3000.0
    only = None
    if "--batches" in sys.argv and "--candidates" not in sys.argv:
        only = {int(v) for v in sys.argv[sys.argv.index("--batches") + 1:]}
    data = os.path.join(s0328_env.PIPE, "data")
    deg = json.load(open(os.path.join(data, "degenerate_D72.json")))
    c3 = json.load(open(os.path.join(data, "census_D72_3.json")))
    c3set = {tuple(c) for c in c3["covers"]}
    h3 = [tuple(c) for c in c3["covers"]] + [tuple(c) for c in deg["dependent3"] if tuple(c) not in c3set] \
        + [tuple(c) for c in deg["repeated3"]]
    recs = {}
    for f in glob.glob(os.path.join(s0328_env.PIPE, "results", "D72", "batch_*.json")):
        r = json.load(open(f))
        if r["batch"]["stage"] == "H3":
            recs[r["batch"]["index"]] = r
    first_id = min(min(r["batch"]["item_ids"]) for r in recs.values())
    assert sum(len(r["batch"]["item_ids"]) for r in recs.values()) == len(h3) == 3330
    targets = sorted(k for k, r in recs.items() if r["matcher_used"].get("pauli"))
    print(f"H3 batches with a two-pass-only decision: {targets} "
          f"({sum(recs[k]['matcher_used']['pauli'] for k in targets)} items)", flush=True)
    if only is not None:
        targets = [k for k in targets if k in only]
    geom = dc.Geometry(7, 2, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    M = hm.HiddenMatcher(E)
    signal.signal(signal.SIGALRM, _alarm)
    slow = []
    total_hits = 0
    if "--candidates" in sys.argv:
        # covers given directly as triples (a first pass already found them): skip the first pass
        flat = [int(v) for v in sys.argv[sys.argv.index("--candidates") + 1:]]
        slow = [(-1, -1, tuple(flat[j:j + 3])) for j in range(0, len(flat), 3)]
        targets = []
    for k in targets:
        r = recs[k]
        fb = {tuple(sorted(x["cover"])) for x in r.get("fallbacks", [])}
        n_fast = 0
        t_batch = time.time()
        for i in r["batch"]["item_ids"]:
            cover = h3[i - first_id]
            if tuple(sorted(cover)) in fb:
                continue
            signal.setitimer(signal.ITIMER_REAL, first)
            t = time.time()
            try:
                hits, st = M.run(cover, 1)
                n_fast += 1
                total_hits += len(hits)
                if hits or st["refused"]:
                    print(f"  batch {k} item {i} cover {cover}: {len(hits)} HITS, refused {st['refused']}", flush=True)
            except Timeout:
                slow.append((k, i, cover))
                print(f"  batch {k} item {i} cover {cover}: over {first:.0f}s (candidate)", flush=True)
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        print(f"batch {k}: {n_fast} items decided by the hidden matcher under {first:.0f}s with no hit, "
              f"{len(fb)} pod fallbacks skipped, {time.time() - t_batch:.0f}s", flush=True)
    print(f"candidates: {len(slow)}", flush=True)
    for k, i, cover in slow:
        signal.setitimer(signal.ITIMER_REAL, long_cap)
        t = time.time()
        try:
            hits, st = M.run(cover, 1)
            total_hits += len(hits)
            print(f"  batch {k} item {i} cover {cover}: hidden matcher decided, {len(hits)} hits, refused "
                  f"{st['refused']}, point solutions {st['point_solutions']}, {time.time() - t:.0f}s", flush=True)
        except Timeout:
            print(f"  batch {k} item {i} cover {cover}: UNDECIDED, over {long_cap:.0f}s", flush=True)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    print(f"total hits {total_hits}")


if __name__ == "__main__":
    main()
