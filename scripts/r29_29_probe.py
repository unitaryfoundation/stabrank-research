"""Round 29 route 29: probe the candidate counts of the aa3 mode on a sample of triples."""
import sys
import time
import numpy as np
sys.argv = [sys.argv[0], "none", "6"]
import r29_29_f2d2 as F  # noqa: E402

t0 = time.time()
tot = cfg = 0
for lab, Bs, U, WT, CT in F.triple_configs():
    cfg += 1
    need = F.G6 & ~U
    sel = (F.FLM & np.uint64(need)) == np.uint64(need)
    tot += int(sel.sum())
    if cfg % 500 == 0:
        print(cfg, tot, f"{time.time() - t0:.1f}s", flush=True)
    if time.time() - t0 > 20:
        break
print("configs", cfg, "candidates", tot)
