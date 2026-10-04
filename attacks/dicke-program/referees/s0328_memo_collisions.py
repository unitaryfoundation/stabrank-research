"""Does the old candidate-memo key of HiddenMatcher collide at stage H3?

    s0328_memo_collisions.py [--count N] [--seed S] [--cap SEC]

Until commit 9b74b78 the memo of HiddenMatcher.solve_point_group was keyed
on (points, per born term (position, option-code list), pinned
coefficients mod 65521); the fix adds each born term's base state and base
point. H2_SOUNDNESS.md section 9 says the defect can arise only at H2.
This script runs random H3 items with the fixed matcher and, after each
run, projects the memo keys to the old key: an old key that is the image
of two or more new keys is a collision, that is, a point group at which
the old matcher would have handed one state the candidate list of
another. Requires the pipeline at 9b74b78 or later.
"""
import json
import os
import signal
import sys
import time

import s0328_env
import numpy as np

import dicke_lib as dl
import dicke_cover as dc
import hidden_match as hm


def arg(name, default, cast):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def old_key(key):
    (points, born, coeffs), k = key
    return (points, tuple((i, codes) for i, idx, base, codes in born), coeffs), k


def main():
    count, seed, cap = arg("--count", 40, int), arg("--seed", 328, int), arg("--cap", 60.0, float)
    data = os.path.join(s0328_env.PIPE, "data")
    c3 = json.load(open(os.path.join(data, "census_D72_3.json")))
    covers = [tuple(c) for c in c3["covers"]]
    rng = np.random.default_rng(seed)
    pick = sorted(int(v) for v in rng.choice(len(covers), size=count, replace=False))
    E = dc.DickeCoverEnumerator(dc.Geometry(7, 2, 3), 0, D=dl.load_dictionary(4))
    M = hm.HiddenMatcher(E)
    signal.signal(signal.SIGALRM, _alarm)
    items_with, total_coll, total_keys, finished = 0, 0, 0, 0
    for j in pick:
        cover = covers[j]
        signal.setitimer(signal.ITIMER_REAL, cap)
        t = time.time()
        status = "done"
        try:
            hits, st = M.run(cover, 1)
            finished += 1
        except Timeout:
            hits, status = [], "over cap (memo so far)"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        groups = {}
        for key in M.memo:
            groups.setdefault(old_key(key), set()).add(key)
        coll = {ok: ks for ok, ks in groups.items() if len(ks) > 1}
        # a collision matters when the colliding entries hold different candidate lists
        differ = sum(1 for ks in coll.values() if len({repr(M.memo[k]) for k in ks}) > 1)
        total_coll += len(coll)
        total_keys += len(M.memo)
        items_with += bool(differ)
        print(f"  cover {cover}: {status}, {len(hits)} hits, {len(M.memo)} memo keys, {len(coll)} old keys shared by "
              f"several states' keys, {differ} of them with different candidate lists, {time.time() - t:.0f}s", flush=True)
    print(f"H3 sample: {len(pick)} items ({finished} finished), {total_keys} memo keys, {total_coll} old-key collisions, "
          f"{items_with} items with a collision whose candidate lists differ")


if __name__ == "__main__":
    main()
