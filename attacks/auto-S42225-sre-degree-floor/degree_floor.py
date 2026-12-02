"""Degree floor for SRE_poly (S42219, S42221): small Psi_2 at small stabilizer rank.

Part 1: rank 2, family A  f = |0^r> + c|+^r>  (closed form, checked by brute force).
Part 2: rank 2, family B  f = a|0>|0^r> + b e^{it}|1>|+^r>  (brute force).
Part 3: s-term superpositions of blocks of tensor powers of the six single-qubit
        stabilizer states, complex coefficients optimised by Nelder-Mead.
Degree of a state written with s terms: log2(1/Psi_2)/log2(s).
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(20261202)

def psi2_brute(f):
    """Psi_2 = 2^-n sum_P <P>^4 for a unit vector f, via Walsh-Hadamard transforms."""
    f = f / np.linalg.norm(f)
    N = f.size; n = N.bit_length() - 1
    idx = np.arange(N); tot = 0.0
    for a in range(N):
        g = np.conj(f) * f[idx ^ a]
        h = g.copy()
        k = 1
        while k < N:
            h = h.reshape(-1, 2, k)
            h = np.stack([h[:, 0] + h[:, 1], h[:, 0] - h[:, 1]], axis=1).reshape(-1)
            k *= 2
        tot += np.sum(np.abs(h) ** 4)
    return tot / N

def psi2_A(r, c):
    """Closed form for f = |0^r> + c|+^r>, c = x + iy (README, Part 1)."""
    x, y = c.real, c.imag; rho = x * x + y * y
    u = 2.0 ** (1 - r / 2) * x; Nn = 1 + rho + u
    E = (4.0 ** r + 2.0 ** r) / 2 - 2.0 ** (r + 1) + 1; O = (4.0 ** r - 2.0 ** r) / 2
    S = Nn ** 4 + (2.0 ** r - 1) * ((1 + u) ** 4 + (rho + u) ** 4) \
        + 2.0 ** (4 - 2 * r) * (x ** 4 * E + y ** 4 * O)
    return 2.0 ** (-r) * S / Nn ** 4

def prod_state(vecs):
    out = np.array([1.0 + 0j])
    for v in vecs:
        out = np.kron(out, v)
    return out

s2 = 1 / math.sqrt(2)
ONE = [np.array([1, 0j]), np.array([0, 1 + 0j]), np.array([s2, s2 + 0j]),
       np.array([s2, -s2 + 0j]), np.array([s2, 1j * s2]), np.array([s2, -1j * s2])]
NAMES = ['0', '1', '+', '-', '+i', '-i']
PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
M = np.array([[[np.vdot(ONE[j], P @ ONE[k]) for k in range(6)] for j in range(6)] for P in PAULI])

def block_tables(states, r):
    """For one block of length r: list of (multiplicity, s x s matrix) over Pauli count tuples."""
    s = len(states); Ms = M[:, states][:, :, states]
    mult, mats = [], []
    for nI in range(r, -1, -1):  # identity tuple (nI = r) first
        for nX in range(r + 1 - nI):
            for nY in range(r + 1 - nI - nX):
                nZ = r - nI - nX - nY
                mult.append(math.factorial(r) // (math.factorial(nI) * math.factorial(nX)
                                                   * math.factorial(nY) * math.factorial(nZ)))
                mats.append(Ms[0] ** nI * Ms[1] ** nX * Ms[2] ** nY * Ms[3] ** nZ)
    return np.array(mult, dtype=float), np.array(mats)

class BlockState:
    def __init__(self, assign, sizes):
        # assign[j][b] = single-qubit state index of term j on block b
        self.sizes = sizes; self.n = sum(sizes); self.s = len(assign)
        self.tabs = [block_tables([assign[j][b] for j in range(self.s)], sizes[b])
                     for b in range(len(sizes))]
    def psi2(self, c):
        (m1, V1) = self.tabs[0]
        if len(self.tabs) == 1:
            vals, mult = np.einsum('j,ajk,k->a', np.conj(c), V1, c).real, m1
        else:
            (m2, V2) = self.tabs[1]
            vals = np.einsum('j,ajk,bjk,k->ab', np.conj(c), V1, V2, c).real
            mult = np.outer(m1, m2)
        norm2 = vals.flat[0]  # all-identity tuple comes first in both tables
        return float(np.sum(mult * vals ** 4) / norm2 ** 4 / 2.0 ** self.n)

def nelder_mead(fun, x0, step=0.3, iters=1500):
    d = len(x0); pts = [x0] + [x0 + step * np.eye(d)[i] for i in range(d)]
    vals = [fun(p) for p in pts]
    for _ in range(iters):
        o = np.argsort(vals); pts = [pts[i] for i in o]; vals = [vals[i] for i in o]
        cen = np.mean(pts[:-1], axis=0); xr = cen + (cen - pts[-1]); fr = fun(xr)
        if fr < vals[0]:
            xe = cen + 2 * (cen - pts[-1]); fe = fun(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = cen + 0.5 * (pts[-1] - cen); fc = fun(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0] + 0.5 * (p - pts[0]) for p in pts]; vals = [fun(p) for p in pts]
    i = int(np.argmin(vals)); return pts[i], vals[i]

def opt_coeffs(bs, starts=6):
    s = bs.s
    def fun(z):
        c = np.concatenate([[1.0], z[:s - 1] + 1j * z[s - 1:]])
        v = bs.psi2(c)
        return v if np.isfinite(v) else 10.0
    best = (None, 10.0)
    for _ in range(starts):
        z, v = nelder_mead(fun, rng.normal(size=2 * (s - 1)))
        z, v = nelder_mead(fun, z, step=0.05)
        if v < best[1]:
            best = (z, v)
    z = best[0]; return np.concatenate([[1.0], z[:s - 1] + 1j * z[s - 1:]]), best[1]

def part1():
    print("== Part 1: family A, f = |0^r> + c|+^r>, |c| <= 1 (H swaps c and 1/c)")
    for r in (1, 2, 3, 4, 5, 6):
        for c in (0.3 - 0.4j, -1.0, -0.7 + 0.2j):
            f = prod_state([ONE[0]] * r) + c * prod_state([ONE[2]] * r)
            assert abs(psi2_brute(f) - psi2_A(r, c)) < 1e-10, (r, c)
    print("closed form agrees with brute force for r <= 6")
    rad = np.linspace(0, 1, 1001); ang = np.linspace(0, 2 * np.pi, 2001)
    C = rad[:, None] * np.exp(1j * ang[None, :])
    best = (None, None, 10.0)
    for r in range(1, 41):
        P = psi2_A(r, C); i = np.unravel_index(np.argmin(P), P.shape)
        print(f"r={r:2d} min Psi2 ~ {P[i]:.7f} at c = {C[i]:.4f}")
        if P[i] < best[2]:
            best = (r, C[i], P[i])
    r, c0, _ = best
    # refine
    fun = lambda z: psi2_A(r, complex(z[0], z[1]))
    z, v = nelder_mead(fun, np.array([c0.real, c0.imag]), step=0.01, iters=4000)
    print(f"BEST family A: r={r}, c={z[0]:.10f}{z[1]:+.10f}i, Psi2={v:.12f}, degree={-math.log2(v):.6f}")
    return v

def part2():
    print("== Part 2: family B, f = a|0>|0^r> + b e^{it}|1>|+^r>")
    for r in (1, 2, 3, 4):
        best = 10.0
        for th in np.linspace(0, np.pi / 2, 91):
            for t in np.linspace(0, 2 * np.pi, 73):
                f = np.cos(th) * np.kron(ONE[0], prod_state([ONE[0]] * r)) \
                    + np.sin(th) * np.exp(1j * t) * np.kron(ONE[1], prod_state([ONE[2]] * r))
                best = min(best, psi2_brute(f))
        print(f"r={r} min Psi2 ~ {best:.7f} (lower bound (1-2^-r)/8 = {(1 - 2.0 ** -r) / 8:.7f})")

def part3(maxr=14, per_s=40):
    print("== Part 3: s-term block superpositions, one or two blocks")
    for assign, sizes in (([[0], [2], [4], [3]], [5]), ([[0, 0], [2, 5], [4, 1]], [3, 4])):
        c = rng.normal(size=len(assign)) + 1j * rng.normal(size=len(assign))
        f = sum(c[j] * prod_state([ONE[assign[j][b]] for b in range(len(sizes))
                                   for _ in range(sizes[b])]) for j in range(len(assign)))
        assert abs(BlockState(assign, sizes).psi2(c) - psi2_brute(f)) < 1e-10
    print("block evaluator agrees with brute force")
    for s in (2, 3, 4, 5, 6):
        best = (None, 10.0, 0.0)
        for trial in range(per_s):
            nb = 1 if trial % 2 == 0 else 2
            sizes = [int(rng.integers(1, maxr + 1))] if nb == 1 else \
                [int(rng.integers(1, 9)), int(rng.integers(1, 9))]
            assign = [[0] * nb] + [list(rng.integers(0, 6, size=nb)) for _ in range(s - 1)]
            if len({tuple(a) for a in assign}) < s:
                continue
            bs = BlockState(assign, sizes); c, v = opt_coeffs(bs, starts=3)
            deg = -math.log2(v) / math.log2(s)
            if deg > best[2]:
                best = ((sizes, [[NAMES[i] for i in a] for a in assign], np.round(c, 4)), v, deg)
                print(f"  s={s} new best degree {deg:.4f} Psi2={v:.6g} {best[0]}", flush=True)
        print(f"s={s}: best degree {best[2]:.4f}", flush=True)

def part4(maxr=14):
    print("== Part 4: every symmetric superposition sum_j c_j |s_j>^r over subsets of the six states")
    for s in (3, 4, 5, 6):
        best = (None, 10.0, 0.0)
        for sub in itertools.combinations(range(6), s):
            if sub[0] != 0:
                continue  # the local Clifford group is transitive on the six states
            for r in range(2, maxr + 1):
                bs = BlockState([[j] for j in sub], [r]); c, v = opt_coeffs(bs, starts=3)
                deg = -math.log2(v) / math.log2(s)
                if deg > best[2]:
                    best = ((r, [NAMES[j] for j in sub], np.round(c, 4)), v, deg)
        print(f"s={s}: best degree {best[2]:.4f} Psi2={best[1]:.6g} at {best[0]}", flush=True)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sym":
        part4(maxr=int(sys.argv[2]) if len(sys.argv) > 2 else 14)
    else:
        part1(); part2()
        part3(maxr=int(sys.argv[1]) if len(sys.argv) > 1 else 14)
