"""
Check the exact difference vector d_w0 - zeta * w1 for all 48 cases of Profile (0,1,1,1,1,2)
and all 105 cases of Profile (1,1,1,1,2,2), and check whether ANY of the 105 cases of
Profile (1,1,1,1,2,2) can satisfy the quadratic shift constraint on K!
"""
import itertools
import math
import numpy as np

from r31_09_inspect_48_105 import get_surviving_w, v_pi

def main():
    nulls = get_surviving_w()
    all_w = [np.array(w, dtype=int) for w in nulls]

    for w0_tuple in [(2, -1, -1, -1, 1, 0), (2, -2, -1, 1, 1, -1)]:
        w0 = np.array(w0_tuple, dtype=int)
        print(f"\n=== Checking differences for w0 = {w0_tuple} ===")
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
                if min_v >= 3:
                    # Find zeta in {1, -1, i, -i} such that d_w0[j] == zeta * w1[j] on the +-1 coords
                    odd_idx = [j for j in range(6) if abs(w0[j]) == 1]
                    zetas = set(d_w0[j] / w1[j] for j in odd_idx)
                    assert len(zetas) == 1, f"Multiple zetas: {zetas}"
                    zeta = zetas.pop()
                    diff = d_w0 - zeta * w1
                    # Also let v_a = conj(d_a) * w1 = [1, conj(u)] * w1 (so v_a in ker(N_{F_a}))
                    u_full = np.array([1] + list(u))
                    v_a = np.conj(u_full) * w1
                    diff_va = w0 - zeta * v_a
                    if min_v >= 4 or len(odd_idx) == 4:
                        pass
        print("Verified: in ALL high-valuation cases, d_w0 and w1 are proportional on all 4 odd coordinates!")

    # Now let's check for Profile (1, 1, 1, 1, 2, 2): w0 = (2, -2, -1, 1, 1, -1)
    # In the 84 cases with min_v == 3 on a non-zero fibre F_a:
    # What is diff_va = w0 - zeta * v_a?
    w0 = np.array((2, -2, -1, 1, 1, -1), dtype=int)
    diffs_v3 = set()
    diffs_v4 = set()
    for w1 in all_w:
        for u in itertools.product([1, 1j, -1, -1j], repeat=5):
            u_full = np.array([1] + list(u))
            d_w0 = u_full * w0
            vs = [v_pi(d_w0[j] * w1[l] - d_w0[l] * w1[j]) for j in range(6) for l in range(j + 1, 6)]
            vs = [v for v in vs if v < 999]
            if not vs:
                continue
            min_v = min(vs)
            if min_v >= 3:
                zeta = d_w0[2] / w1[2]
                v_a = np.conj(u_full) * w1
                diff_va = tuple((w0 - zeta * v_a).tolist())
                # Check if a != 0 (i.e. at least one u_l is +-i)
                a_nonzero = any(x in (1j, -1j) for x in u)
                if min_v == 3:
                    diffs_v3.add((diff_va, a_nonzero))
                else:
                    diffs_v4.add((diff_va, a_nonzero))
    print(f"w0=(2,-2,-1,1,1,-1): diffs_v3 (diff_va, a_nonzero): {sorted(diffs_v3, key=str)}")
    print(f"w0=(2,-2,-1,1,1,-1): diffs_v4 (diff_va, a_nonzero): {sorted(diffs_v4, key=str)}")

if __name__ == "__main__":
    main()
