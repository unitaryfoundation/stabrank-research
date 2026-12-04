"""Three-term vectors of L_5 with squared norm in (1,2): are they all two-term?

Up to Clifford and a power of i, a three-term vector is p + q + r with p = |0^5>,
q = mu |+^k 0^(5-k)> (normal form of S45740, Lemma 1.2) and r any lattice stabilizer
vector. b is two-term iff some lattice stabilizer vector s has ||b - s||^2 = 1, i.e.
max(|Re z|, |Im z|) = N/2 for z = <s, b> (s runs over one lattice phase per state;
the others are i^j s). All arithmetic is exact: g = 2^(n/2) b is Gaussian-integer.
Run from the repository root.
"""
import sys
import itertools
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")
from bw_short import in_lattice  # noqa: E402

n = 5
D = 2 ** n


def flats(n, k):
    """All k-dim affine subspaces of F_2^n as (2^k,) index arrays, point u -> x0 + uG."""
    out = []
    for piv in itertools.combinations(range(n), k):
        free = [(r, c) for r in range(k) for c in range(n) if c > piv[r] and c not in piv]
        rest = [c for c in range(n) if c not in piv]
        for bits in itertools.product((0, 1), repeat=len(free)):
            G = np.zeros((k, n), int)
            for r in range(k):
                G[r, piv[r]] = 1
            for (r, c), v in zip(free, bits):
                G[r, c] = v
            for off in itertools.product((0, 1), repeat=len(rest)):
                x0 = np.zeros(n, int)
                x0[rest] = off
                U = np.array(list(itertools.product((0, 1), repeat=k)), int).reshape(2 ** k, k)
                X = (x0 + U @ G) % 2
                out.append(X @ (1 << np.arange(n - 1, -1, -1)))
    return out


def phases(k):
    """Rows: i^(a.u) (-1)^(sum_{i<j} q_ij u_i u_j) for all a in Z_4^k, q; columns u."""
    U = np.array(list(itertools.product((0, 1), repeat=k)), int).reshape(2 ** k, k)
    pairs = list(itertools.combinations(range(k), 2))
    rows = []
    for a in itertools.product(range(4), repeat=k):
        lin = U @ np.array(a, int) if k else np.zeros(1, int)
        for q in itertools.product((0, 1), repeat=len(pairs)):
            quad = sum(qq * U[:, i] * U[:, j] for qq, (i, j) in zip(q, pairs)) if pairs else 0
            rows.append(1j ** lin * (-1.0) ** quad)
    return np.array(rows)


def lattice_stabilizers():
    """One lattice phase per stabilizer state, as integer arrays g = 2^(n/2) theta s."""
    blocks = []
    for k in range(n + 1):
        P = phases(k)
        scale = 2 ** ((n - k) // 2) * (1 if (n - k) % 2 == 0 else (1 + 1j))
        for idx in flats(n, k):
            B = np.zeros((len(P), D), complex)
            B[:, idx] = scale * P
            B = np.round(B)
            ok = in_lattice(B, n)
            assert ok.all(), (k, idx)
            blocks.append(B)
    S = np.vstack(blocks)
    return S.real.astype(np.float32), S.imag.astype(np.float32)


def flat_vector(k):
    """Lattice vector of |+^k 0^(n-k)> (qubit 1 = most significant bit)."""
    idx = [sum(u[i] << (n - 1 - i) for i in range(k))
           for u in itertools.product((0, 1), repeat=k)]
    g = np.zeros(D, complex)
    g[idx] = 2 ** ((n - k) // 2) * (1 if (n - k) % 2 == 0 else (1 + 1j))
    assert in_lattice(g[None, :], n)[0]
    return g


def wht(F):
    """Walsh-Hadamard transform along the last axis (length D)."""
    B = F.shape[0]
    h = 1
    while h < D:
        F = F.reshape(B, D // (2 * h), 2, h)
        F = np.concatenate((F[:, :, :1] + F[:, :, 1:], F[:, :, :1] - F[:, :, 1:]), axis=2)
        h *= 2
    return F.reshape(B, D)


def pauli_key(G, w):
    """Hash of the multiset {|<g, X^a Z^c g>|^2}: a Clifford invariant (exact integers)."""
    xs = np.arange(D)
    cols = []
    for a in range(D):
        cols.append(wht(np.conj(G[:, xs ^ a]) * G))
    P = np.stack(cols, axis=1).reshape(len(G), D * D)
    P = np.rint(P.real ** 2 + P.imag ** 2)
    P.sort(axis=1)
    return P @ w


def main():
    Sr, Si = lattice_stabilizers()
    print("lattice stabilizer states:", len(Sr), flush=True)
    rng = np.random.default_rng(11)
    w = rng.random(D * D)
    p = flat_vector(0)
    found = []
    for k in range(n + 1):
        for j in range(4):
            c = p + 1j ** j * flat_vector(k)
            cr, ci = c.real.astype(np.float32), c.imag.astype(np.float32)
            zr = Sr @ cr + Si @ ci          # Re <c, s> * ... : sum conj(c) s, real part
            zi = Sr @ ci - Si @ cr          # minus imag part of sum conj(c) s
            zr, zi = zr.astype(np.float64), -zi.astype(np.float64)
            nc = float(np.vdot(c, c).real)
            for m in range(4):              # r = i^m s, Re <c, r> = Re(i^m z)
                re = (zr, -zi, -zr, zi)[m]
                tot = nc + D + 2 * re       # ||g_c + g_r||^2, b-norm = tot / D
                sel = np.nonzero((tot > D + 0.5) & (tot < 2 * D - 0.5))[0]
                rot = 1j ** m * (Sr[sel] + 1j * Si[sel])
                v = np.rint(c[None, :] + rot)
                found.append(np.hstack([v.real, v.imag]).astype(np.int8))
        print(f"k={k}: {sum(len(f) for f in found)} candidates so far", flush=True)
    Gi = np.unique(np.vstack(found), axis=0)
    del found
    print("distinct candidates:", len(Gi), flush=True)

    def rows(sl):
        return Gi[sl, :D].astype(np.float64) + 1j * Gi[sl, D:].astype(np.float64)

    N2 = np.concatenate([(Gi[s:s + 200000].astype(np.int64) ** 2).sum(1)
                         for s in range(0, len(Gi), 200000)])
    print("norm counts:", dict(zip(*np.unique(N2, return_counts=True))), f"(units of 1/{D})",
          flush=True)
    keys = np.empty(len(Gi))
    for s in range(0, len(Gi), 20000):
        keys[s:s + 20000] = pauli_key(rows(slice(s, s + 20000)), w)
    classes = {}
    for i, (nb, h) in enumerate(zip(N2, np.round(keys, 3))):
        classes.setdefault((int(nb), h), []).append(i)
        if len(classes[(int(nb), h)]) > 3:
            classes[(int(nb), h)].pop()
    print("Pauli-spectrum classes:", len(classes), flush=True)
    reps = [(key, i) for key, idx in classes.items() for i in idx]
    bad, fid = [], {}
    for s in range(0, len(reps), 32):
        part = reps[s:s + 32]
        Gb = rows([i for _, i in part])
        br, bi = Gb.real.T.astype(np.float32), Gb.imag.T.astype(np.float32)
        Zr = Sr @ br + Si @ bi
        Zi = Sr @ bi - Si @ br
        best = np.maximum(np.abs(Zr), np.abs(Zi)).max(0).astype(np.float64)
        ov2 = (Zr.astype(np.float64) ** 2 + Zi.astype(np.float64) ** 2).max(0)
        for t, (key, i) in enumerate(part):
            nb = N2[i]
            fk = (nb / D, round(ov2[t] / nb / D, 6), abs(best[t] - nb / 2) < 1e-6)
            fid[fk] = fid.get(fk, 0) + 1
            if not fk[2]:
                bad.append(Gb[t])
    for key in sorted(fid):
        print(f"N={key[0]:.4f} F={key[1]:.6f} two-term={key[2]} reps {fid[key]}", flush=True)
    print("non-two-term representatives:", len(bad), flush=True)
    for g in bad[:20]:
        print(np.round(g).astype(complex).tolist(), flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
