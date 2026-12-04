"""Norm-7/4 vectors of L_{m+1} whose Z_1 split is (7/4,7/4) or (3/2,2): b = (A, A + phi C)/sqrt2.

A runs over random Clifford frames of the two-term seeds of norm 7/4 or 3/2 on m qubits,
C over random frames of stabilizer and norm-3/2 seeds; keep ||A + phi C||^2 = 7/2 - ||A||^2.
For each b: does some Pauli have |<b,Qb>| = 3/4 (a half of norm 1), and is b certified
two-term by Pauli descent (bw7_lift.certify)? Usage: script <m> <seed> <trials>.
Run from the repository root.
"""
import sys
import numpy as np

sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3]]
sys.path.insert(0, "attacks/auto-S45100-seven-quarters")
import bw7_lift as L  # noqa: E402  (reads m, seed, trials from argv)

m, n, Dm = L.m, L.n, L.Dm


def seed(k, mu):
    v = np.zeros(Dm, complex)
    v[0] += 1
    idx = [sum(u[i] << (m - 1 - i) for i in range(k)) for u in np.ndindex(*(2,) * k)]
    v[idx] += mu * 2 ** (-k / 2)
    return v


def lat(v):
    _, g = L.lattice_phase(v, m)
    return None if g is None else g / 2 ** (m / 2)


A_SEEDS = [seed(3, np.exp(3j * np.pi / 4)), seed(3, np.exp(-3j * np.pi / 4)), seed(4, -1.0)]
if m >= 5:
    A_SEEDS += [seed(5, np.exp(3j * np.pi / 4)), seed(5, np.exp(-3j * np.pi / 4))]
if m >= 6:
    A_SEEDS += [seed(6, -1.0)]
e0 = np.zeros(Dm, complex)
e0[0] = 1
C_SEEDS = [e0] + A_SEEDS[:3]


def main():
    seen, st, bad = set(), {"b": 0, "no_t1": 0, "cert": 0}, []
    for tr in range(L.TRIALS):
        A = lat(L.walk(A_SEEDS[L.rng.integers(len(A_SEEDS))], L.rng.integers(4, 30)))
        if A is None:
            continue
        nA = np.vdot(A, A).real
        for _ in range(6):
            C = lat(L.walk(C_SEEDS[L.rng.integers(len(C_SEEDS))], L.rng.integers(2, 30)))
            if C is None:
                continue
            Ap = A + (1 + 1j) * 1j ** L.rng.integers(4) * C
            if abs(np.vdot(Ap, Ap).real + nA - 3.5) > 1e-9:
                continue
            b = np.concatenate([A, Ap]) / np.sqrt(2)
            g = 2 ** (n / 2) * b
            r = np.round(g.real) + 1j * np.round(g.imag)
            if np.abs(g - r).max() > 1e-9 or not L.in_lattice(r[None, :], n)[0]:
                continue
            key = r.tobytes()
            if key in seen:
                continue
            seen.add(key)
            st["b"] += 1
            ok, t1 = L.certify(b)
            st["no_t1"] += not t1
            st["cert"] += ok
            if not ok:
                bad.append(r)
        if tr % 2000 == 0:
            print(f"trial {tr}: {st}, uncertified {len(bad)}", flush=True)
    print(f"final: {st}, uncertified {len(bad)}", flush=True)
    for r in bad[:3]:
        print(r.astype(complex).tolist(), flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
