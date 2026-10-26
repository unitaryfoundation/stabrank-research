"""
Test the multi-fibre nullspace intersection and quadratic shift constraints
for mu_4 M=6 in Regime II (where rank(N_{F_a}) <= 5 for all fibres F_a).
"""
import itertools
import math
import numpy as np

PTS32 = np.array(list(itertools.product([1, -1], repeat=5)), dtype=np.int64)
ROWS32 = np.column_stack([np.ones(32, dtype=np.int64), PTS32])


def int_nullvector_5x6(mat5):
    minors = []
    for col in range(6):
        sub = np.delete(mat5, col, axis=1)
        det = int(round(np.linalg.det(sub.astype(np.float64))))
        minors.append((-1 if (col % 2 == 1) else 1) * det)
    g = 0
    for m in minors:
        g = math.gcd(g, abs(m))
    if g == 0:
        return None
    w = tuple(m // g for m in minors)
    for x in w:
        if x != 0:
            if x < 0:
                w = tuple(-y for y in w)
            break
    return w


def get_surviving_w():
    bad_profiles = {(1, 1, 1, 1, 1, 3), (1, 1, 1, 2, 2, 3)}
    nulls = {}
    for comb in itertools.combinations(range(1, 32), 4):
        mat5 = ROWS32[[0] + list(comb)]
        w = int_nullvector_5x6(mat5)
        if w is not None and w not in nulls:
            prof = tuple(sorted(abs(x) for x in w))
            if prof not in bad_profiles:
                nulls[w] = prof
    return nulls


def v_pi(z):
    re, im = int(round(z.real)), int(round(z.imag))
    if re == 0 and im == 0:
        return 999
    v = 0
    while (re + im) % 2 == 0:
        re, im = (re + im) // 2, (im - re) // 2
        v += 1
    return v


def main():
    nulls = get_surviving_w()
    print(f"Total surviving realisable rank-5 nullvectors (for F_0): {len(nulls)}")
    by_prof = {}
    for w, p in nulls.items():
        by_prof.setdefault(p, []).append(np.array(w, dtype=int))

    for p0, w0_list in sorted(by_prof.items()):
        w0 = w0_list[0]
        max_min_v = 0
        high_cases = []
        for p1, w1_list in sorted(by_prof.items()):
            for w1 in w1_list:
                for u in itertools.product([1, 1j, -1, -1j], repeat=5):
                    d_w0 = np.array([1] + list(u)) * w0
                    vs = []
                    for j in range(6):
                        for l in range(j + 1, 6):
                            det = d_w0[j] * w1[l] - d_w0[l] * w1[j]
                            vp = v_pi(det)
                            if vp < 999:
                                vs.append(vp)
                    if not vs:
                        continue
                    min_v = min(vs)
                    if min_v >= 3:
                        high_cases.append((p1, w1.tolist(), u, min_v))
                    if min_v > max_min_v:
                        max_min_v = min_v
        print(f"Profile w0={p0} (e.g. {w0.tolist()}): max(min_v_pi(Delta)) = {max_min_v}, num cases with min_v>=3: {len(high_cases)}")
        if high_cases:
            for hc in high_cases[:5]:
                print(f"   example min_v={hc[3]}: p1={hc[0]}, w1={hc[1]}, u={hc[2]}")


if __name__ == "__main__":
    main()
