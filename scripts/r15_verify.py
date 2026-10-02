"""R15: rigorous verification of a candidate decomposition psi = sum_l c_l s_l.

Checks, for every term: (a) the support is an affine flat over F_2, (b) after dividing by one
amplitude all amplitudes are 4th roots of unity, (c) the phase exponent is in RM(1,d)+2RM(2,d) in
affine coordinates -- i.e. dicke_common.is_stabilizer, which is the exact stabilizer test.
Then it re-solves the least squares in exact-ish arithmetic and reports the residual.

usage: uv run --with numpy python -u scripts/r15_verify.py FILE.npy dicke:8:3
"""
import sys
import numpy as np
from dicke_common import is_stabilizer
from r15_pursuit import make_target


def clean(s, tol=1e-7):
    """Snap a numerically-produced stabilizer state to exact support and 8th-root phases."""
    s = np.asarray(s).ravel()
    m = np.abs(s)
    keep = m > tol * m.max()
    a = s.copy()
    a[~keep] = 0
    a0 = a[np.flatnonzero(keep)[0]]
    ph = a / a0
    out = np.zeros_like(a)
    for i in np.flatnonzero(keep):
        z = ph[i]
        k = int(np.round(np.angle(z) / (np.pi / 4))) % 8
        out[i] = np.exp(1j * np.pi * k / 4)
    return out


def main():
    f, spec = sys.argv[1], sys.argv[2]
    S = np.load(f)
    psi, n = make_target(spec)
    print(f"target {spec}: n={n}, |supp psi|={int((np.abs(psi)>0).sum())}, terms={S.shape[0]}")
    C = np.array([clean(S[i]) for i in range(S.shape[0])])
    for i in range(C.shape[0]):
        supp = np.flatnonzero(np.abs(C[i]) > 0)
        ok = is_stabilizer(C[i], n)
        print(f"  term {i}: |supp|={len(supp)} (2^{np.log2(len(supp)):.3f}), is_stabilizer={ok}")
        if not ok:
            print(f"    support = {sorted(int(x) for x in supp)}")
    c, *_ = np.linalg.lstsq(C.T, psi, rcond=None)
    r = C.T @ c - psi
    print(f"  coefficients = {np.round(c, 8)}")
    print(f"  RESIDUAL^2 after snapping to exact stabilizer states = {float(np.linalg.norm(r)**2):.3e}")
    allstab = all(is_stabilizer(C[i], n) for i in range(C.shape[0]))
    print(f"VERDICT: all terms exact stabilizer states = {allstab}; "
          f"exact identity = {float(np.linalg.norm(r)**2) < 1e-18}")
    print("DONE")


if __name__ == "__main__":
    main()
