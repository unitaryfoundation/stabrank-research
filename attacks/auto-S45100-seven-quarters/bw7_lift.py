"""Norm-7/4 vectors of L_{m+1} with a Pauli half of norm 1, built from the 3/2 shell of L_m.

By the Z_1 picture of README section 01, such b is (a, a')/sqrt2 with a' a stabilizer vector,
a = a' + phi h, h in L_m. After a Clifford, a' = theta |0^m>. Two-term b with ||h||^2 = 1 are
trivial, so we take h of norm 3/2: h = U (v (x) |0^(m-k)>) for random Clifford walks U and
v in {v_*, conj v_*, b_0}, keep those with ||a||^2 = 5/2, and certify b two-term by Pauli
descent over every Pauli Q with |<b,Qb>| = 3/4 (vectorized over all anticommuting R).
Usage: script <m> <seed> <trials>. Run from the repository root.
"""
import sys
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")
from bw_short import in_lattice  # noqa: E402

m = int(sys.argv[1])
rng = np.random.default_rng(int(sys.argv[2]))
TRIALS = int(sys.argv[3])
n, D, Dm = m + 1, 2 ** (m + 1), 2 ** m
OM = np.exp(1j * np.pi / 4)


def bits(N, k):
    X = np.arange(2 ** k)
    return X, (X[:, None] >> np.arange(k - 1, -1, -1)) & 1


XM, BM = bits(None, m)


def gate(v, kind, j, k):
    if kind == 0:
        msk = 1 << (m - 1 - j)
        lo = XM[(XM & msk) == 0]
        w = v.copy()
        a, b = v[lo], v[lo | msk]
        w[lo], w[lo | msk] = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)
        return w
    if kind == 1:
        return v * np.where(BM[:, j] == 1, 1j, 1)
    if kind == 2:
        return v * np.where(BM[:, j] & BM[:, k], -1, 1)
    msk = 1 << (m - 1 - k)
    return v[np.where(BM[:, j] == 1, XM ^ msk, XM)]


def walk(v, steps):
    for _ in range(steps):
        j, k = rng.choice(m, 2, replace=False)
        v = gate(v, rng.integers(4), j, k)
    return v


def lattice_phase(v, k):
    """theta with 2^(k/2) theta v Gaussian-integer and in L_k; returns (theta, g)."""
    for t in range(8):
        g = 2 ** (k / 2) * OM ** t * v
        r = np.round(g.real) + 1j * np.round(g.imag)
        if np.abs(g - r).max() < 1e-9 and in_lattice(r[None, :], k)[0]:
            return OM ** t, r
    return None, None


def seeds():
    """v_*, conj v_*, b_0 tensored with |0...0> on m qubits (unnormalized, norm 3/2)."""
    out = []
    for k, mu in ((3, np.exp(3j * np.pi / 4)), (3, np.exp(-3j * np.pi / 4)), (4, -1.0)):
        v = np.zeros(Dm, complex)
        v[0] += 1
        idx = [sum(u[i] << (m - 1 - i) for i in range(k)) for u in np.ndindex(*(2,) * k)]
        v[idx] += mu * 2 ** (-k / 2)
        out.append(v)
    return out


XN = np.arange(D)
POP = np.array([bin(t).count("1") & 1 for t in range(D)])
HAD = (-1.0) ** POP[XN[:, None] & XN[None, :]]          # HAD[z, y] = (-1)^(z.y)
XZ = POP[XN[:, None] & XN[None, :]]                     # parity of x.z, [x, z]
PH = 1j ** np.array([[bin(x & z).count("1") for z in XN] for x in XN])   # i^(x.z)


def pairing(A, B):
    """T[x, z] = <A, i^(x.z) X^x Z^z B> for all Paulis."""
    M = np.conj(A)[None, :] * B[XN[:, None] ^ XN[None, :]]   # M[x, y] = conj A(y) B(y^x)
    return PH * (-1.0) ** XZ * (M @ HAD.T)


def certify(b):
    """Two-term by descent: some Q with q = +-3/4, anticommuting R, eta with ||b - p||^2 = 1."""
    q = pairing(b, b).real
    for x, z in zip(*np.nonzero(np.abs(np.abs(q) - 0.75) < 1e-9)):
        s = 1.0 if q[x, z] > 0 else -1.0
        Qb = s * PH[x, z] * ((-1.0) ** POP[z & XN] * b)[XN ^ x]
        Pm = (b - Qb) / 2
        A = b - Pm
        T = pairing(A, Pm)
        anti = (POP[x & XN][None, :] + POP[z & XN][:, None]) % 2 == 1   # [x', z']
        base = np.vdot(A, A).real + np.vdot(Pm, Pm).real
        for eta in (1, -1, 1j, -1j):
            if (np.abs(base - 2 * (eta * T).real - 1) < 1e-9)[anti].any():
                return True, bool((np.abs(np.abs(q) - 0.75) < 1e-9).any())
    return False, bool((np.abs(np.abs(q) - 0.75) < 1e-9).any())


def main():
    th = 1.0 if m % 2 == 0 else OM
    ap = np.zeros(Dm, complex)
    ap[0] = th
    seen, stats, bad = set(), {"b": 0, "z1fail": 0, "cert": 0}, []
    sd = seeds()
    for tr in range(TRIALS):
        h = walk(sd[rng.integers(3)], rng.integers(4, 30))
        _, gh = lattice_phase(h, m)
        if gh is None:
            continue
        for j in range(4):
            a = ap + (1 + 1j) * 1j ** j * gh / 2 ** (m / 2)
            if abs(np.vdot(a, a).real - 2.5) > 1e-9:
                continue
            b = np.concatenate([a, ap]) / np.sqrt(2)
            g = 2 ** (n / 2) * b
            r = np.round(g.real) + 1j * np.round(g.imag)
            if np.abs(g - r).max() > 1e-9 or not in_lattice(r[None, :], n)[0]:
                continue
            key = r.tobytes()
            if key in seen:
                continue
            seen.add(key)
            stats["b"] += 1
            z = np.conj(th) * a
            if np.max(np.maximum(np.abs(z.real), np.abs(z.imag))) < 0.75 - 1e-9:
                stats["z1fail"] += 1
                ok, _ = certify(b)
                stats["cert"] += ok
                if not ok:
                    bad.append(r)
        if tr % 5000 == 0:
            print(f"trial {tr}: {stats}, uncertified {len(bad)}", flush=True)
    print(f"final: {stats}, uncertified {len(bad)}", flush=True)
    for r in bad[:5]:
        print(r.astype(complex).tolist(), flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
