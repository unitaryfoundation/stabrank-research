"""
Check whether ANY realisable family of quadratic forms q_1=0, q_2, ..., q_6 on K = F_2^m
with rank(N_{F_0}) = 5 and nullvector w_0 in Profile (0,1,1,1,1,2) or Profile (1,1,1,1,2,2)
can have a shifted fibre F_a = x_a + K (where q_{l,a}(z) = q_l(z) ^ beta_{l}(z) ^ c_l)
whose nullvector w_a gives min_v_pi(Delta(w_0, w_a, a)) >= 3!
"""
import itertools
import numpy as np

from r31_09_inspect_48_105 import get_surviving_w, v_pi

def main():
    # Let's check what happens on K = F_2^m (for any m >= 2) when:
    # 1) On F_0 = K, (-1)^{q_l(z)} is orthogonal to w_0 for all z in K, and spans w_0^perp (rank 5).
    # 2) On F_a = x_a + K, q_{l,a}(z) = q_l(z) ^ beta_l(z) ^ c_l, and (-1)^{q_{l,a}(z)} is orthogonal
    #    to w_a (so (-1)^{q_l(z) ^ beta_l(z)} is orthogonal to w_1, where w_1[l] = (-1)^{c_l} w_a[l]),
    #    where (w_1, u) is one of the high-valuation pairs (min_v >= 3)!
    # WAIT A SECOND!
    # Look at what w_1 is in ALL high-valuation pairs (min_v >= 3):
    # For w0 = (2, -1, -1, -1, 1, 0):
    #   w1 is one of:
    #     (2, -1, -1, -1, 1, 0)
    #     (2, -1, -1, 1, -1, 0)
    #     (2, -1, 1, -1, -1, 0)
    #     (2, 1, -1, -1, -1, 0)
    # In ALL FOUR of those vectors w1:
    #   On F_0 = K: 2 - (-1)^{q_2(z)} - (-1)^{q_3(z)} - (-1)^{q_4(z)} + (-1)^{q_5(z)} = 0 for all z in K.
    #   As we proved: this holds IFF q_2, q_3, q_4 are pairwise disjoint on K and q_5 = q_2 ^ q_3 ^ q_4 on K!
    #   Now on F_a = x_a + K:
    #   Let q'_{l}(z) = q_l(z) ^ beta_l(z) (where beta_l(z) is a LINEAR form on K, with beta_1 = 0).
    #   For (-1)^{q'_l(z)} to be orthogonal to w1 on K:
    #   Since w1 is (2, +-1, +-1, +-1, +-1, 0) with three -1s and one +1 on coords {2,3,4,5},
    #   we must ALSO have:
    #     q'_2(z) ^ q'_3(z) ^ q'_4(z) ^ q'_5(z) = 0  for all z in K,
    #   AND three of (q'_2, q'_3, q'_4, q'_5) (depending on which coord of w1 has +1) must be
    #   PAIRWISE DISJOINT on K!
    # WAIT A SECOND!
    # Since q_2 ^ q_3 ^ q_4 ^ q_5 = 0 on K AND q'_2 ^ q'_3 ^ q'_4 ^ q'_5 = 0 on K,
    # we have beta_5 = beta_2 ^ beta_3 ^ beta_4 on K!
    # And what about pairwise disjointness of (q_2 ^ beta_2, q_3 ^ beta_3, q_4 ^ beta_4)
    # (or replacing one of them by q_5 ^ beta_5 = (q_2^q_3^q_4) ^ (beta_2^beta_3^beta_4))?!
    # Let's check for m = 2, 3, 4 which linear shifts (beta_2, beta_3, beta_4) can preserve
    # pairwise disjointness!
    for m in [2, 3]:
        pts = np.array(list(itertools.product([0, 1], repeat=m)), dtype=int)
        lin_forms = [(pts @ np.array(c)) % 2 for c in itertools.product([0, 1], repeat=m)]
        quad_monomials = [pts[:, i] for i in range(m)] + [
            pts[:, i] * pts[:, j] for i in range(m) for j in range(i + 1, m)
        ]
        quad_monomials = np.array(quad_monomials, dtype=int)
        quad_forms = [(np.array(c) @ quad_monomials) % 2 for c in itertools.product([0, 1], repeat=len(quad_monomials))]

        # Find all triples (q2, q3, q4) of non-zero quadratic forms with pairwise disjoint supports
        # such that with q5 = q2 ^ q3 ^ q4, the 5 columns (1, (-1)^q2, (-1)^q3, (-1)^q4, (-1)^q5) have rank 4!
        valid_q_triples = []
        n_q = len(quad_forms)
        for i in range(1, n_q):
            q2 = quad_forms[i]
            for j in range(i + 1, n_q):
                q3 = quad_forms[j]
                if np.any(q2 * q3):
                    continue
                for k in range(j + 1, n_q):
                    q4 = quad_forms[k]
                    if np.any(q2 * q4) or np.any(q3 * q4):
                        continue
                    valid_q_triples.append((q2, q3, q4))
        print(f"m={m}: {len(valid_q_triples)} pairwise disjoint triples (q2, q3, q4)")

        # For the first valid triple (q2, q3, q4), find all linear shifts (b2, b3, b4)
        # such that (q2^b2, q3^b3, q4^b4, (q2^q3^q4)^(b2^b3^b4)) satisfies ANY of the 4 w1 relations!
        q2, q3, q4 = valid_q_triples[0]
        q5 = q2 ^ q3 ^ q4
        w1_list = [
            (2, -1, -1, -1, 1),
            (2, -1, -1, 1, -1),
            (2, -1, 1, -1, -1),
            (2, 1, -1, -1, -1),
        ]
        good_shifts = []
        for b2 in lin_forms:
            for b3 in lin_forms:
                for b4 in lin_forms:
                    b5 = b2 ^ b3 ^ b4
                    qp2, qp3, qp4, qp5 = q2 ^ b2, q3 ^ b3, q4 ^ b4, q5 ^ b5
                    s = np.column_stack([
                        np.ones(1 << m, dtype=int),
                        1 - 2 * qp2,
                        1 - 2 * qp3,
                        1 - 2 * qp4,
                        1 - 2 * qp5,
                    ])
                    for w1_5 in w1_list:
                        if np.all(s @ np.array(w1_5) == 0):
                            good_shifts.append((b2.tolist(), b3.tolist(), b4.tolist(), w1_5))
        print(f"  m={m}: number of valid linear shifts (b2, b3, b4) for triple 0: {len(good_shifts)}")
        for gs in good_shifts:
            print(f"    w1={gs[3]}: b2={gs[0]}, b3={gs[1]}, b4={gs[2]}")

if __name__ == "__main__":
    main()
