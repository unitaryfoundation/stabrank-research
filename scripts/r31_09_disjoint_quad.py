"""
Check quadratic realisability of Profile (0,1,1,1,1,2) and Profile (1,1,1,1,2,2),
and check whether ANY pair (F_0, F_a) with min_v_pi(Delta) >= 3 can ever occur!
"""
import itertools
import numpy as np

def main():
    # In Profile (0,1,1,1,1,2) with w0 = (2, -1, -1, -1, 1, 0):
    # On K, q_2(z) + q_3(z) + q_4(z) = q_5(z) in Z (with q_j(0) = 0).
    # Since q_j(z) in {0,1}, this means q_2, q_3, q_4 have PAIRWISE DISJOINT supports!
    # Wait: for ANY quadratic form q on F_2^m with q(0) = 0:
    # Let's check for m = 2, 3, 4 if three non-zero quadratic forms q_2, q_3, q_4 (with q(0)=0)
    # can EVER have pairwise disjoint supports!
    for m in [2, 3, 4]:
        # Basis of quadratic forms on F_2^m with q(0) = 0: x_i (linear) and x_i x_j (i < j)
        pts = np.array(list(itertools.product([0, 1], repeat=m)), dtype=int)
        # pts[0] = (0,...,0)
        monomials = []
        for i in range(m):
            monomials.append(pts[:, i])
        for i in range(m):
            for j in range(i + 1, m):
                monomials.append(pts[:, i] * pts[:, j])
        monomials = np.array(monomials, dtype=int)  # d_quad x 2^m
        d_quad = len(monomials)
        # All non-zero quadratic forms
        all_q = []
        for coeffs in itertools.product([0, 1], repeat=d_quad):
            if any(coeffs):
                q = (np.array(coeffs) @ monomials) % 2
                all_q.append(q)
        all_q = np.array(all_q, dtype=int)
        print(f"m={m}: {len(all_q)} non-zero quadratic forms")
        # Find all pairs with disjoint support (q_a * q_b == 0 everywhere)
        disjoint_pairs = []
        for i in range(len(all_q)):
            for j in range(i + 1, len(all_q)):
                if np.all(all_q[i] * all_q[j] == 0):
                    disjoint_pairs.append((i, j))
        print(f"  m={m}: number of disjoint non-zero pairs: {len(disjoint_pairs)}")
        # Find all triples with pairwise disjoint supports
        adj = {}
        for i, j in disjoint_pairs:
            adj.setdefault(i, set()).add(j)
            adj.setdefault(j, set()).add(i)
        triples = 0
        for i, j in disjoint_pairs:
            common = adj[i].intersection(adj[j])
            for k in common:
                if k > j:
                    triples += 1
        print(f"  m={m}: number of pairwise disjoint non-zero triples: {triples}")

if __name__ == "__main__":
    main()
