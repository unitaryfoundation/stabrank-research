"""Re-run of the 3,330 stage H3 items of the rank-4 exclusion (NOTES.md 8.11)
with the hidden matcher after the candidate-memo fix of 2026-10-03
(H2_SOUNDNESS.md, sections 9 and 10; referee report S0328, items F7 and
F2).

    python h3_rank4_rerun.py K            # item K in 0..3329 -> results/D72_rank4_h3_rerun/item_K.json
    python h3_rank4_rerun.py compare      # the records against the pod batches 353 to 410

Items, in a fixed order: the 3,317 independent full 3-covers of
data/census_D72_3.json, the dependent 3-cover, and the twelve (a, a, b)
multisets of data/degenerate_D72.json (the 3,330 H3 bases of the rank-4
run, NOTES 6 and 8.11), each with one hidden term, decided by
HiddenMatcher.run(cover, 1) with no cap and no second matcher. The record
keeps the cover, the point-solution counts, the exact decision of every
hit (deep_common.hit_record), the seconds, the memory, and a content hash
over the decision fields. `compare` reads the records, the pod batch
records of batches 353 to 410 (the 58 H3 batches, 3,330 covers, whose
`solution_hist` is the histogram of point-solution strings over the
items of the batch, the items themselves not being named), and reports:
hits here and on the pod; the histogram of point-solution strings here
against the union of the pod histograms (an item-by-item comparison is
not possible from the pod records, which name no item; the histograms
over all 3,330 items are compared as multisets); and, for the twelve
(a, a, b) items, the matcher that decided each (the eight of referee
section 4.3 were decided on the pod by the two-pass matcher alone).
"""
import glob
import json
import os
import resource
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402

OUT = os.path.join(cm.RESULTS, "D72_rank4_h3_rerun")
POD_H3_BATCHES = range(353, 411)
PAULI_ONLY = [(167, 167, 1285), (167, 167, 21746), (3744, 3744, 10472), (3744, 10472, 10472), (3745, 3745, 10503),
              (3745, 10503, 10503), (3808, 3808, 10469), (3808, 10469, 10469)]


def items():
    c3 = json.load(open(os.path.join(cm.DATA, "census_D72_3.json")))
    deg = cm.load_degenerate("D72")
    out = [tuple(c) for c in c3["covers"]] + [tuple(c) for c in deg["dependent3"]] + [tuple(c) for c in deg["repeated3"]]
    assert len(out) == 3330 and len(set(out)) == 3330
    return out


def run(k):
    cover = items()[k]
    path = os.path.join(OUT, f"item_{k}.json")
    if os.path.exists(path):
        print(f"item {k}: record exists")
        return 0
    geom = cm.geometry("D72")
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    HM = hm.HiddenMatcher(E)
    t0 = time.time()
    hits, st = HM.run(cover, 1)
    dets = [cm.hit_record(h, "H3", cover, 1, geom)[0] for h in hits]
    rec = {"item": k, "cover": list(cover), "hidden": 1, "rank": 4, "matcher": "hidden (memo fix of 2026-10-03)",
           "point_solutions": st["point_solutions"], "candidates": st.get("candidates"), "final_states": st.get("final_states"),
           "hits": dets, "decompositions": sum(d["decomposition"] for d in dets), "seconds": time.time() - t0,
           "max_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 if sys.platform == "darwin" else 1) / 1024,
           "git": cm.git_commit()}
    rec["content_sha256"] = cm.sha256_json({kk: rec[kk] for kk in ("item", "cover", "hidden", "rank", "point_solutions", "hits",
                                                                  "decompositions")})
    os.makedirs(OUT, exist_ok=True)
    json.dump(rec, open(path, "w"), indent=1)
    print(f"item {k} cover {cover}: point solutions {st['point_solutions']}, {len(hits)} hits, {rec['decompositions']} "
          f"rank-4 decompositions, {rec['seconds']:.0f}s, {rec['max_rss_mb']:.0f} MB, content {rec['content_sha256'][:16]}")
    return 2 if rec["decompositions"] else 0


def compare():
    its = items()
    recs = {}
    for fn in glob.glob(os.path.join(OUT, "item_*.json")):
        r = json.load(open(fn))
        recs[r["item"]] = r
    missing = [k for k in range(len(its)) if k not in recs]
    here = Counter(",".join(str(v) for v in r["point_solutions"]) for r in recs.values())
    hits_here = sum(len(r["hits"]) for r in recs.values())
    decs_here = sum(r["decompositions"] for r in recs.values())
    pod = Counter()
    pod_hits = pod_covers = 0
    used = Counter()
    for b in POD_H3_BATCHES:
        d = json.load(open(os.path.join(cm.RESULTS, "D72", f"batch_{b}.json")))
        pod.update(d["solution_hist"])
        pod_hits += d["hit_count"]
        pod_covers += d["covers"]
        used.update(d["matcher_used"])
    pod_hidden = Counter({k: v for k, v in pod.items() if not k.startswith("skeletons")})
    only_here = here - pod_hidden
    only_pod = pod_hidden - here
    print(f"records: {len(recs)} of {len(its)} items ({len(missing)} missing); hits here {hits_here}, rank-4 decompositions "
          f"{decs_here}; seconds total {sum(r['seconds'] for r in recs.values()):.0f}, max {max((r['seconds'] for r in recs.values()), default=0):.0f}")
    print(f"pod batches {POD_H3_BATCHES.start} to {POD_H3_BATCHES.stop - 1}: {pod_covers} covers, {pod_hits} hits, matchers {dict(used)}; "
          f"{sum(pod_hidden.values())} items with a hidden-matcher point-solution string, {sum(pod.values()) - sum(pod_hidden.values())} "
          f"two-pass-only ('skeletons' strings)")
    print(f"point-solution histograms: {len(here)} distinct strings here, {len(pod_hidden)} on the pod; "
          f"strings here not on the pod (or with a larger count): {sum(only_here.values())}; on the pod not here: {sum(only_pod.values())}")
    if only_here or only_pod:
        print("  here only:", dict(list(only_here.items())[:20]))
        print("  pod only:", dict(list(only_pod.items())[:20]))
    for cov in [tuple(c) for c in its[3318:]]:
        k = its.index(cov)
        r = recs.get(k)
        tag = "two-pass only on the pod" if cov in PAULI_ONLY else "hidden on the pod"
        print(f"  (a,a,b) item {k} {cov} [{tag}]: " + (f"hidden here: point solutions {r['point_solutions']}, {len(r['hits'])} hits, "
                                                       f"{r['seconds']:.0f}s, {r['max_rss_mb']:.0f} MB" if r else "NO RECORD"))
    verdict = "NO CHANGE" if (not missing and decs_here == 0 and hits_here == pod_hits and not only_here and not only_pod) else "SEE ABOVE"
    print(f"H3 RERUN {verdict}")
    return 0 if verdict == "NO CHANGE" else 1


if __name__ == "__main__":
    raise SystemExit(compare() if sys.argv[1] == "compare" else run(int(sys.argv[1])))
