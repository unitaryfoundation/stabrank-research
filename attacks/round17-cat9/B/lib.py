"""S_3^t Young model library. Dictionary = (Enc_{P_1} x ... x Enc_{P_t}) phi, phi in Stab_t, P in {Z,X,Y}^t, as grid functions
on {0..3}^t (amplitude per bit string as a function of block weights).  Target omega^{w_1+...+w_t}."""
import itertools, numpy as np
w8 = np.exp(1j * np.pi / 4)
w = np.arange(4)
ENC = {'Z': np.array([[1, 0], [0, 0], [0, 0], [0, 1]], complex),
       'X': np.stack([np.ones(4), (-1.0) ** w], 1).astype(complex),
       'Y': np.stack([1j ** w, (-1j) ** w], 1)}
MULT = np.array([1, 3, 3, 1.0])          # number of bit strings per block weight


def subspaces(n, k):
    """all k-dim subspaces of F_2^n as RREF bases (lists of int bitmasks)."""
    out = []
    for piv in itertools.combinations(range(n), k):
        free = [(i, c) for i, p in enumerate(piv) for c in range(p + 1, n) if c not in piv]
        for bits in itertools.product([0, 1], repeat=len(free)):
            rows = [1 << (n - 1 - p) for p in piv]
            for (i, c), b in zip(free, bits):
                if b: rows[i] |= 1 << (n - 1 - c)
            out.append(rows)
    return out


def stab_states(n):
    """all stabilizer states of n qubits (one vector per ray), shape (N, 2^n)."""
    out = []
    for k in range(n + 1):
        for basis in subspaces(n, k):
            span = [0] * (1 << k)
            for y in range(1 << k):
                v = 0
                for j in range(k):
                    if y >> j & 1: v ^= basis[j]
                span[y] = v
            spanset = set(span); shifts = []; seen = set()
            for s in range(1 << n):
                if s in seen: continue
                shifts.append(s); seen |= {s ^ v for v in spanset}
            ys = np.array([[y >> j & 1 for j in range(k)] for y in range(1 << k)]).reshape(1 << k, k)
            pairs = list(itertools.combinations(range(k), 2))
            for a in itertools.product(range(4), repeat=k):
                lin = (ys @ np.array(a, dtype=int)) if k else np.zeros(1, int)
                for b in itertools.product([0, 1], repeat=len(pairs)):
                    q = np.zeros(1 << k, int)
                    for (i, j), bb in zip(pairs, b):
                        if bb: q += ys[:, i] * ys[:, j]
                    ph = (1j ** lin) * ((-1.0) ** q)
                    for s in shifts:
                        v = np.zeros(1 << n, complex); v[[s ^ x for x in span]] = ph; out.append(v)
    return np.array(out)


def patterns(t): return list(itertools.product('ZXY', repeat=t))


def enc(P):
    M = np.ones((1, 1), complex)
    for p in P: M = np.kron(M, ENC[p])
    return M                                   # (4^t, 2^t)


def target(t):
    W = np.indices((4,) * t).sum(0); return (w8 ** W).ravel()


def weights(t):
    m = np.ones(1)
    for _ in range(t): m = np.kron(m, MULT)
    return m


def is_stabilizer(v, tol=1e-9):
    """exact-ish stabilizer test of a 2^n vector: support affine, amplitudes i^l (-1)^q."""
    n = int(np.log2(len(v))); nz = np.flatnonzero(np.abs(v) > tol)
    if len(nz) == 0 or len(nz) & (len(nz) - 1): return False
    s = nz[0]; sup = set((nz ^ s).tolist())
    if any((a ^ b) not in sup for a in sup for b in sup): return False
    # check all 2^n x ... Pauli expectation: count stabilizer group size
    u = v / np.linalg.norm(v); cnt = 0
    for x in range(1 << n):
        for z in range(1 << n):
            idx = np.arange(1 << n); sign = np.array([(-1) ** bin(i & z).count('1') for i in idx])
            pv = np.zeros_like(u); pv[idx ^ x] = sign * u
            e = abs(np.vdot(u, pv))
            if abs(e - 1) < 1e-7: cnt += 1
            elif e > 1e-7: return False
    return cnt == (1 << n)
