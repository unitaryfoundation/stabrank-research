"""Laptop control: reproduce W_k <= k+1 for k <= 5 by gluing + pool ILP + local
search starting from W_1 = {0, 1}."""

from __future__ import annotations

import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import glue  # noqa: E402
import localsearch  # noqa: E402
import poolilp  # noqa: E402


def main() -> None:
    rng = random.Random(0)
    import itertools

    pool_k = [glue.Decomp.from_words(1, [a, b]) for a, b in itertools.combinations(core.LETTERS, 2)]
    for k in range(1, 5):
        t0 = time.time()
        # orbit-expand the pool (bounded)
        supports: dict[tuple[str, ...], list[str]] = {}
        for D in pool_k:
            for ws in core.orbit_sample(D.words, k, 10, rng, include_small=(k <= 3)):
                supports[tuple(ws)] = ws
            if len(supports) > 150:
                break
        pool = [glue.Decomp.from_words(k, ws) for ws in supports.values()]
        res = glue.glue_search(pool, max_results=100)
        best_cnt = res[0][0]
        print(f"k={k}->{k+1}: pool {len(pool)}, glue best {best_cnt} ({res[0][2]}), {len(res)} kept, {time.time()-t0:.1f}s")
        words_union = sorted({w for _, ws, _ in res for w in ws})
        r = poolilp.solve_pool(words_union, k + 1, time_limit=20, warm=res[0][1], threads=4)
        print(f"   pool ILP over {len(words_union)} words: {len(r.words)} words, status {r.status}, {r.wall:.1f}s, maxcoef {r.max_abs_coef:.3f}")
        best_ws = r.words if r.words and len(r.words) <= best_cnt else res[0][1]
        assert core.spans(best_ws, core.u_power(k + 1))
        hits = localsearch.remove2_add1(best_ws, k + 1, localsearch.neighbors(best_ws), max_hits=3)
        print(f"   remove2_add1 hits from {len(best_ws)} words: {len(hits)}")
        # annealing from a random start at the known optimum size, balanced ansatz
        f, ws = localsearch.anneal([], k + 1, k + 2, [], iters=20000, seed=1, max_mult=1 if k + 1 <= 5 else None)
        print(f"   anneal from scratch at n={k+2}: objective {f:.2e} {'HIT ' + ' '.join(ws) if f < 1e-8 else ''}")
        pool_k = [glue.Decomp.from_words(k + 1, ws) for ws in [best_ws] + [t[1] for t in res[:60]]]
        if f < 1e-8:
            pool_k.append(glue.Decomp.from_words(k + 1, ws))
        assert len(best_ws) <= k + 2, "control failed"
    print("control passed: W_k <= k+1 reproduced for k <= 5")


if __name__ == "__main__":
    main()
