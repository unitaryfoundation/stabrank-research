"""Re-run of the six stage H2 items of the rank-4 exclusion (NOTES.md 8.11)
with the hidden matcher after the memo fix of 2026-10-03 (the candidate
cache of solve_point_group is now keyed on the born terms' base states as
well as on their option codes and coefficients; before, two pair births
from one residual with equal coefficients could share a candidate list,
which can only lose solutions, never add any).

    python h2_rank4_recheck.py K        # item K in 0..5 -> results/D72_h2_rerun/item_K.json
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402

k = int(sys.argv[1])
deg = cm.load_degenerate("D72")
cover = tuple(deg["covers2"][k])
geom = cm.geometry("D72")
E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
HM = hm.HiddenMatcher(E)
t0 = time.time()
hits, st = HM.run(cover, 2)
dets = [cm.hit_record(h, "H2", cover, 2, geom)[0] for h in hits]
rec = {"item": k, "cover": list(cover), "hidden": 2, "rank": 4, "point_solutions": st["point_solutions"],
       "candidates": st["candidates"], "final_states": st["final_states"], "hits": dets,
       "decompositions": sum(d["decomposition"] for d in dets), "seconds": time.time() - t0, "git": cm.git_commit()}
rec["content_sha256"] = cm.sha256_json({kk: rec[kk] for kk in ("item", "cover", "hidden", "rank", "hits", "decompositions")})
out = os.path.join(cm.RESULTS, "D72_h2_rerun")
os.makedirs(out, exist_ok=True)
json.dump(rec, open(os.path.join(out, f"item_{k}.json"), "w"), indent=1)
print(f"item {k} cover {cover}: point solutions {st['point_solutions']}, {len(hits)} hits, {rec['decompositions']} "
      f"rank-4 decompositions, {rec['seconds']:.0f}s, content {rec['content_sha256'][:16]}")
