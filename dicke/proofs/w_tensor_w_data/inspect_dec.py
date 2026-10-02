"""Inspect a found decomposition of W_a x W_b: exact refit, term dimensions, block
structure on the layer, and the loss profile of every Pauli projection with a
same-side weight-2 X-part (how many terms are annihilated or merged, and the
dimension of the span of the projected terms)."""
import sys, itertools
import numpy as np
sys.path.insert(0, "/Users/vincent.russo/Projects/genesis/stabrank/verify_challenge")
from to_witness import term_from_vector
from exclude import bits, wvec

def main():
    path, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    n = a + b; N = 1 << n
    z = np.load(path)
    terms = [z[k] for k in sorted(z.files, key=lambda s: int(s.split("_")[1]))]
    psi = np.kron(wvec(a), wvec(b))
    A = np.stack(terms, axis=1)
    c, *_ = np.linalg.lstsq(A, psi, rcond=None)
    print(f"{len(terms)} terms, residual {np.linalg.norm(A @ c - psi):.2e}")
    keep = [k for k in range(len(terms)) if abs(c[k]) > 1e-8]
    if len(keep) < len(terms):
        A2 = A[:, keep]; c2, *_ = np.linalg.lstsq(A2, psi, rcond=None)
        print(f"  {len(terms) - len(keep)} term(s) have zero coefficient; {len(keep)} terms give residual {np.linalg.norm(A2 @ c2 - psi):.2e}")
        np.savez(path.replace('.npz', '_pruned.npz'), *[terms[k] for k in keep])
        terms = [terms[k] for k in keep]; A = A2; c = c2
    # print each term as its point set with phases (left string | right string)
    def pt(x):
        return ''.join(str((x >> (b + i)) & 1) for i in range(a)) + '|' + ''.join(str((x >> j) & 1) for j in range(b))
    B = bits(n)
    # anneal_ww target is kron(w_a, w_b): left side = high a bits (positions b..n-1)
    wl = B[:, b:].sum(1); wr = B[:, :b].sum(1)
    for k, t in enumerate(terms):
        w = term_from_vector(t, 2, n)
        supp = np.flatnonzero(np.abs(t) > 1e-9)
        lay = [x for x in supp if wl[x] == 1 and wr[x] == 1]
        bideg = sorted(set((int(wl[x]), int(wr[x])) for x in supp))
        rows = sorted(set(int(np.flatnonzero(B[x, b:])[0]) for x in lay))
        cols = sorted(set(int(np.flatnonzero(B[x, :b])[0]) for x in lay))
        tn = t / t[supp[0]]
        print(f" term {k}: dim {w['k']}, |supp| {len(supp)}, layer points {len(lay)} rows {rows} cols {cols}, "
              f"bidegrees {bideg}, coeff {c[k] * t[supp[0]]:.4f}")
        if len(supp) <= 16:
            print("    points: " + ", ".join(f"{pt(int(x))}:{tn[x]:.0f}".replace("+0j", "").replace("-0j", "").replace("(", "").replace(")", "") for x in supp))
    # loss profile
    def pauli_apply(v, aa, bb):
        x = np.arange(N)
        ab4 = bin(aa & bb).count("1") % 4
        return (1j) ** ab4 * (1 - 2 * ((B @ B[bb]) & 1)) * v[x ^ aa]
    xparts = []
    for i, j in itertools.combinations(range(b, n), 2):
        xparts.append(("L", (1 << i) | (1 << j)))
    for i, j in itertools.combinations(range(b), 2):
        xparts.append(("R", (1 << i) | (1 << j)))
    best = []
    for side, aa in xparts:
        for bb in range(N):
            for e in (+1, -1):
                imgs = [(t + e * pauli_apply(t, aa, bb)) / 2 for t in terms]
                nz = [im for im in imgs if np.linalg.norm(im) > 1e-9]
                killed = len(terms) - len(nz)
                if nz:
                    M = np.stack(nz, axis=1)
                    rank = np.linalg.matrix_rank(M, tol=1e-8)
                else:
                    rank = 0
                best.append((len(terms) - rank, killed, side, aa, bb, e))
    best.sort(reverse=True)
    print("largest rank drops (r - dim span of projected terms), killed, side, X-part, Z-part, sign:")
    for row in best[:8]:
        print("  ", row[0], row[1], row[2], f"{row[3]:0{n}b}", f"{row[4]:0{n}b}", "+" if row[5] > 0 else "-")
    print("max rank drop", best[0][0], "max killed", max(r[1] for r in best))

if __name__ == "__main__":
    main()
