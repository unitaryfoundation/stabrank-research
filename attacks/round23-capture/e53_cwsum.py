"""Best cw energy per (h, m, k) log."""
import glob
import os
import re
import sys

d = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/e53/out4")
rows = []
for f in glob.glob(os.path.join(d, "cw_*.log")):
    m = re.search(r"cw_h(\d+)_m(\d+)_k(\d+)", f)
    es = [int(x) for x in re.findall(r"E=(\d+)", open(f).read())]
    rows.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), min(es) if es else None, os.path.basename(f)))
for r in sorted(rows):
    print(*r)
