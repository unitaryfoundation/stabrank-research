"""Summarise ptcap logs: best 2^h c per (h, p) over all seeds; flag capture 1 and violations of p^2."""
import glob
import os
import re
import sys

d = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/e53/out")
best = {}
for f in glob.glob(os.path.join(d, "*.log")):
    for line in open(f):
        m = re.match(r"FAM h=(\d+) p=(\d+) c=([\d.]+) 2\^hc=([\d.]+) ratio_p2=([\d.]+)", line)
        if m:
            h, p = int(m.group(1)), int(m.group(2))
            c = float(m.group(3))
            if (h, p) not in best or c > best[(h, p)][0]:
                best[(h, p)] = (c, os.path.basename(f))
for (h, p) in sorted(best):
    c, f = best[(h, p)]
    flag = ""
    if c > 1 - 1e-9:
        flag += " EXACT"
    if c * 2 ** h > p * p + 1e-6:
        flag += " VIOLATES_p2"
    print(f"h={h:2d} p={p:2d} c={c:.9f} 2^hc={c * 2 ** h:9.4f} /p^2={c * 2 ** h / p / p:.4f} {f}{flag}")
