"""R15: explicit verification of the new k-uniform tiles T3 (k=3) and T4 (k=4), and of T1 (k=2).

Each identity is checked exactly: every term is tested with dicke_common.is_stabilizer and the
residual of the identity is printed.
"""
import numpy as np
from dicke_common import is_stabilizer, weights


def mod4sieve(v, parity, res):
    """1_{|x| = res mod 4} restricted to the parity flat, as (1_A +- (-1)^{C(|x|,2)} 1_A)/2."""
    w = weights(v)
    A = (w % 2 == parity).astype(np.complex128)
    ph = ((-1.0) ** ((w * (w - 1) // 2) % 2)).astype(np.complex128) * A
    sgn = 1.0 if (res % 4) in (0, 1) else -1.0
    return [0.5 * A, 0.5 * sgn * ph]


def report(name, terms, target, v):
    tot = sum(terms)
    res = float(np.linalg.norm(tot - target) ** 2)
    stab = [is_stabilizer(t, v) for t in terms]
    print(f"{name}: terms={len(terms)}, all stabilizer={all(stab)} {stab}, "
          f"|supp target|={int((np.abs(target)>1e-9).sum())}, residual^2={res:.3e}")


def main():
    # ---- T1 (k=2): K_6 + pendant on 7 vertices, chi <= 3, |E| = 16
    v = 7
    w = weights(v)
    terms = mod4sieve(v, 0, 2)                    # T = {|x| = 2 mod 4} inside V_even(7)
    # restrict the sieve to V_even(6) = {x_7 = 0}
    keep = ((np.arange(1 << v) >> 6) & 1) == 0
    terms = [t * keep for t in terms]
    j = (1 << 6) - 1                              # 1^6
    f = (1 << 5) | (1 << 6)                       # fresh edge {6,7}
    merge = np.zeros(1 << v, dtype=np.complex128); merge[f] = 1.0; merge[j] = -1.0
    E = [x for x in range(1 << v) if bin(x).count("1") == 2 and
         (((x >> 6) & 1) == 0 or x == f)]
    E = [x for x in E if ((x >> 6) & 1) == 0] + [f]
    tgt = np.zeros(1 << v, dtype=np.complex128)
    for x in E: tgt[x] = 1.0
    report(f"T1 (k=2, |E|={len(E)}, eff={len(E)/3:.4f})", terms + [merge], tgt, v)

    # ---- T3 (k=3): D^7_3 + pendant triple on 8 vertices, chi = 3, |E| = 36
    v = 8
    w = weights(v)
    terms = mod4sieve(v, 1, 3)
    keep = ((np.arange(1 << v) >> 7) & 1) == 0     # restrict to V_odd(7)
    terms = [t * keep for t in terms]
    j = (1 << 7) - 1                               # 1^7
    f = 1 | 2 | (1 << 7)                           # fresh triple {1,2,8}
    merge = np.zeros(1 << v, dtype=np.complex128); merge[f] = 1.0; merge[j] = -1.0
    E = [x for x in range(1 << v) if bin(x).count("1") == 3 and ((x >> 7) & 1) == 0] + [f]
    tgt = np.zeros(1 << v, dtype=np.complex128)
    for x in E: tgt[x] = 1.0
    report(f"T3 (k=3, |E|={len(E)}, eff={len(E)/3:.4f})", terms + [merge], tgt, v)

    # ---- T4 (k=4): D^8_4, chi = 3, |E| = 70
    v = 8
    terms = mod4sieve(v, 0, 0)
    j0, j1 = 0, (1 << 8) - 1
    merge = np.zeros(1 << v, dtype=np.complex128); merge[j0] = -1.0; merge[j1] = -1.0
    E = [x for x in range(1 << v) if bin(x).count("1") == 4]
    tgt = np.zeros(1 << v, dtype=np.complex128)
    for x in E: tgt[x] = 1.0
    report(f"T4 (k=4, |E|={len(E)}, eff={len(E)/3:.4f})", terms + [merge], tgt, v)
    print("DONE")


if __name__ == "__main__":
    main()
