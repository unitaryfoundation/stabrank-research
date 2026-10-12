#!/usr/bin/env python3
"""compare per-trial (M, a_max, |Sigma|) of an r28_02_chain log with an r29_02_chain log.
Usage: python3 scripts/r29_02_cmp.py r28.log r29.log"""
import sys, re


def parse(path):
    out = {}
    for line in open(path):
        mt = re.match(r"trial (\d+): (?:lev=\S+ m=\S+ n=\S+ )?M=(\d+) (?:mult=\S+ int=\S+ )?a_max=(\S+) \|Sigma\|=(\d+)", line)
        if mt:
            out[int(mt.group(1))] = (int(mt.group(2)), mt.group(3), int(mt.group(4)))
    return out


a, b = parse(sys.argv[1]), parse(sys.argv[2])
common = sorted(set(a) & set(b))
diff = [t for t in common if a[t] != b[t]]
print("trials: r28 %d, r29 %d, common %d, differing %d" % (len(a), len(b), len(common), len(diff)))
for t in diff[:10]:
    print("  trial", t, a[t], b[t])
