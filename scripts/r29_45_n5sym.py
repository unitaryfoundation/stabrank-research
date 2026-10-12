"""Route 45: re-run of the n = 5 symmetric part of S1487 (degrees only) against route 44's log.

Usage: uv run --with numpy python scripts/r29_45_n5sym.py
For each nonconstant symmetric f = h(|x|) on F_2^5: exact degree, distances to RM(d,5):
d = 0, 1, 2 by brute force (RM(2,5) has 2^16 words), d = 3 by syndromes against RM(1,5)
(RM(3,5) = RM(1,5)^perp is extended Hamming, covering radius 2), d = 4 by parity.
Prints mismatches against attacks/round29-depth/logs/r29_44_n5.log and the per-chi maxima
using the chi labels of that log (chi <= 2 test of route 44, validated at n <= 4 by r29_45_n4).
"""
import itertools
import re
import numpy as np
from r29_45_lib import span

n, N = 5, 32
pts = np.arange(N)
w = np.array([bin(p).count("1") for p in range(N)])
POP = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)


def pop32(a):
    return POP[a & 0xFFFF] + POP[(a >> 16) & 0xFFFF]


def mon(T):
    return sum(1 << p for p in range(N) if all((p >> t) & 1 for t in T))


def rm(d):
    return np.array(span([mon(T) for k in range(d + 1) for T in itertools.combinations(range(n), k)]),
                    dtype=np.int64)


W = [rm(0), rm(1), rm(2)]
G1 = [mon(T) for k in range(2) for T in itertools.combinations(range(n), k)]


def syn(m):
    return tuple(bin(m & g).count("1") % 2 for g in G1)


point_syn = {syn(1 << p) for p in range(N)}
log = {}
for line in open("attacks/round29-depth/logs/r29_44_n5.log"):
    mm = re.match(r"h=(\d{6}) .*chi=(\S+) deg=(\d+) deg_eps\(1/16,1/8,1/4\)=\[(\d), (\d), (\d)\]", line)
    if mm:
        log[mm.group(1)] = (mm.group(2), int(mm.group(3)), [int(mm.group(k)) for k in (4, 5, 6)])
bad, best = 0, {}
for hb in itertools.product((0, 1), repeat=6):
    if sum(hb) in (0, 6):
        continue
    m = int(sum(1 << p for p in range(N) if hb[w[p]]))
    dist = [int(pop32(m ^ Wd).min()) for Wd in W]
    s = syn(m)
    dist.append(0 if not any(s) else (1 if s in point_syn else 2))
    dist.append(bin(m).count("1") % 2)
    dist.append(0)
    exact = min(d for d in range(6) if dist[d] == 0)
    de = [min(d for d in range(6) if dist[d] <= e * N) for e in (1 / 16, 1 / 8, 1 / 4)]
    key = "".join(map(str, hb))
    chi, ldeg, lde = log[key]
    if (ldeg, lde) != (exact, de):
        bad += 1
        print("mismatch", key, (exact, de), (ldeg, lde))
    best[chi] = [max(a, b) for a, b in zip(best.get(chi, [0, 0, 0]), de)]
print(f"{len(log)} logged functions, mismatches {bad}, per-chi max deg_eps (1/16,1/8,1/4): {best}")
