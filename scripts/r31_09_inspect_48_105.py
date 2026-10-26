"""
Inspect the 48 cases for Profile (0,1,1,1,1,2) and 105 cases for Profile (1,1,1,1,2,2)
where min_v_pi(Delta) >= 3, and check what they require on q_{l,a}(z) = q_l(z) ^ beta_{l,a}(z) ^ c_{l,a}!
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
    all_w = [np.array(w, dtype=int) for w in nulls]

    for w0_tuple in [(2, -1, -1, -1, 1, 0), (2, -2, -1, 1, 1, -1)]:
        w0 = np.array(w0_tuple, dtype=int)
        print(f"\n=== Inspecting w0 = {w0_tuple} ===")
        # Remember: on F_a = x_a + K, the real matrix N_{F_a}^R has entries (-1)^{q_{l,a}(z)},
        # and D_a = diag(i^{a_1}, ..., i^{a_6}) with a_l in {0, 1}, a_1 = 0.
        # At z = 0, (-1)^{q_{l,a}(0)} = (-1)^{c_l} in {1} x {-1, 1}^5.
        # So ANY rank-5 nullvector w_a of N_{F_a}^R is of the form w_a[l] = (-1)^{c_l} w1[l]
        # where w1 is in `all_w`!
        # Thus D_a^{-1} w_a has l-th entry i^{-a_l} (-1)^{c_l} w1[l], which is why u_l = i^{a_l} (-1)^{c_l} in {1, -1, i, -i}.
        cases_v3 = []
        cases_v4 = []
        for w1 in all_w:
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
                if min_v == 3:
                    cases_v3.append((w1.tolist(), u))
                elif min_v >= 4:
                    cases_v4.append((w1.tolist(), u, min_v))
        print(f"Total cases with min_v == 3: {len(cases_v3)}, with min_v >= 4: {len(cases_v4)}")
        # Print distinct w1 that appear in cases_v3 and cases_v4!
        w1_v3 = sorted(set(tuple(c[0]) for c in cases_v3))
        w1_v4 = sorted(set(tuple(c[0]) for c in cases_v4))
        print(f"Distinct w1 in min_v == 3: {w1_v3}")
        print(f"Distinct w1 in min_v >= 4: {w1_v4}")
        for w1_t, u, mv in cases_v4:
            print(f"  v={mv}: w1={w1_t}, u={u}")

if __name__ == "__main__":
    main()
