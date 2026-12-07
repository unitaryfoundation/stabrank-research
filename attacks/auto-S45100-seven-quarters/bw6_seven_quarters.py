"""Sample vectors of squared norm 7/4 in L_6 and certify two-term-ness by Pauli descent.

Candidates are sums of 3 or 4 lattice stabilizer vectors drawn from correlated random
Clifford walks. For each distinct vector b (g = 8 b is Gaussian-integer) we compute all
Pauli expectations q_Q = <b, Q b>. A Pauli with |q| = 3/4 has a half of norm 1; then the
descent p = (I + eta R) P_- b (S45900) is tried over all anticommuting R and units eta.
||b - p||^2 = 1 certifies b = p + (b - p) two-term (both halves are norm-1 lattice vectors).
Run from the repository root.
"""
import sys
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")
from bw_short import in_lattice  # noqa: E402

n, D = 6, 64
SC = 8.0                      # 2^(n/2)
X = np.arange(D)
BITS = (X[:, None] >> np.arange(n - 1, -1, -1)) & 1     # qubit 0 = most significant
OM = np.exp(1j * np.pi / 4)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)


def gate(v, kind, j, k):
    if kind == 0:                                   # Hadamard on j
        m = 1 << (n - 1 - j)
        lo = (X & m) == 0
        w = v.copy()
        a, b = v[X[lo]], v[X[lo] | m]
        w[X[lo]], w[X[lo] | m] = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)
        return w
    if kind == 1:                                   # phase S on j
        return v * np.where(BITS[:, j] == 1, 1j, 1)
    if kind == 2:                                   # CZ on j, k
        return v * np.where(BITS[:, j] & BITS[:, k], -1, 1)
    m = 1 << (n - 1 - k)                            # CNOT j -> k
    return v[np.where(BITS[:, j] == 1, X ^ m, X)]


def walk(v, steps):
    for _ in range(steps):
        j, k = rng.choice(n, 2, replace=False)
        v = gate(v, rng.integers(4), j, k)
    return v


def lattice_g(s):
    for m in range(8):
        g = SC * OM ** m * s
        r = np.round(g.real) + 1j * np.round(g.imag)
        if np.abs(g - r).max() < 1e-9 and in_lattice(r[None, :], n)[0]:
            return r
    raise AssertionError("no lattice phase")


def paulis():
    """Rows (x, z) as ints and the Hermitian phase i^(x.z)."""
    xs, zs = np.meshgrid(np.arange(D), np.arange(D), indexing="ij")
    xs, zs = xs.ravel(), zs.ravel()
    pc = np.array([bin(a & b).count("1") for a, b in zip(xs, zs)])
    return xs, zs, pc


XS, ZS, PC = paulis()
ZSIGN = (-1.0) ** (np.array([[bin(z & y).count("1") for y in range(D)] for z in range(D)]))


def apply(xi, zi, pci, v):
    """i^(x.z) X^x Z^z v."""
    return (1j ** pci) * (ZSIGN[zi] * v)[X ^ xi]


def spectrum(b):
    return np.array([np.vdot(b, apply(x, z, c, b)).real for x, z, c in zip(XS, ZS, PC)])


def certify(b, q):
    """Two-term certificate by descent over every Q with |q| = 3/4."""
    for t in np.nonzero(np.abs(np.abs(q) - 0.75) < 1e-9)[0]:
        x, z, c = XS[t], ZS[t], PC[t]
        sgn = 1.0 if q[t] > 0 else -1.0
        Qb = sgn * apply(x, z, c, b)
        Pm = (b - Qb) / 2
        for u in range(len(XS)):
            if (bin(x & ZS[u]).count("1") + bin(z & XS[u]).count("1")) % 2 == 0:
                continue
            RPm = apply(XS[u], ZS[u], PC[u], Pm)
            for eta in (1, -1, 1j, -1j):
                d = b - Pm - eta * RPm
                if abs(np.vdot(d, d).real - 1) < 1e-9:
                    return True
    return False


def main():
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    e0 = np.zeros(D, complex)
    e0[0] = 1
    seen, classes = set(), {}
    for tr in range(trials):
        s0 = walk(e0, rng.integers(6, 16))
        terms = [s0] + [walk(s0, rng.integers(1, 5)) for _ in range(rng.integers(2, 5))]
        G = sum(1j ** rng.integers(4) * lattice_g(s) for s in terms)
        if abs(np.vdot(G, G).real - 112) > 1e-6:
            continue
        key = G.tobytes()
        if key in seen:
            continue
        seen.add(key)
        b = G / SC
        q = spectrum(b)
        ck = tuple(np.round(np.sort(np.abs(q)), 6))
        c = classes.setdefault(ck, {"count": 0, "cert": [],
                                    "t1": bool((np.abs(np.abs(q) - 0.75) < 1e-9).any())})
        c["count"] += 1
        if len(c["cert"]) < 3:
            c["cert"].append(certify(b, q))
        if tr % 2000 == 0:
            print(f"trial {tr}: {len(seen)} vectors, {len(classes)} classes", flush=True)
    print(f"distinct norm-7/4 vectors: {len(seen)}", flush=True)
    for ck, c in classes.items():
        vals, cnt = np.unique(np.array(ck), return_counts=True)
        prof = ", ".join(f"{v:g}:{k}" for v, k in zip(vals, cnt))
        print(f"class: {c['count']} vectors, t1-Pauli={c['t1']}, two-term certified={c['cert']}",
              flush=True)
        print(f"  |q| profile {prof}", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
