"""
Check the structure of ANY pair of non-zero quadratic forms q2, q3 on F_2^m (with q(0)=0)
that have disjoint supports: q2(z) * q3(z) == 0 for all z in F_2^m!
"""
import itertools
import numpy as np

def main():
    for m in [2, 3, 4]:
        pts = np.array(list(itertools.product([0, 1], repeat=m)), dtype=int)
        monomials = [pts[:, i] for i in range(m)] + [
            pts[:, i] * pts[:, j] for i in range(m) for j in range(i + 1, m)
        ]
        monomials = np.array(monomials, dtype=int)
        all_q = []
        for coeffs in itertools.product([0, 1], repeat=len(monomials)):
            if any(coeffs):
                all_q.append((np.array(coeffs) @ monomials) % 2)
        all_q = np.array(all_q, dtype=int)

        weights = set()
        for i in range(len(all_q)):
            for j in range(i + 1, len(all_q)):
                if np.all(all_q[i] * all_q[j] == 0):
                    w_i = int(np.sum(all_q[i]))
                    w_j = int(np.sum(all_q[j]))
                    weights.add(tuple(sorted((w_i, w_j))))
        print(f"m={m} (2^m={1<<m}): possible weight pairs (|supp(q2)|, |supp(q3)|) for disjoint q2, q3: {sorted(weights)}")

if __name__ == "__main__":
    main()
