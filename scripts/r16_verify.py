"""R16: certify a claimed spanning set for Sym_m.

Checks, in C^{2^m} (no grid/quotient shortcuts):
  1. every term is a stabilizer state  (dicke_common.is_stabilizer),
  2. the terms are linearly independent (so the count is the true span dimension),
  3. every Dicke layer D^m_k, k=0..m, lies in their span (least-squares residual),
  4. controls: a random symmetric state is in the span, a random vector of C^{2^m} is not.

usage: uv run --with numpy python scripts/r16_verify.py m file.npz
"""
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import is_stabilizer
from r16_common import weights


def main():
    m = int(sys.argv[1])
    f = sys.argv[2]
    z = np.load(f, allow_pickle=True)
    A = np.asarray(z["vecs"], dtype=np.complex128)
    if A.shape[0] == (1 << m):
        A = A.T
    r = A.shape[0]
    assert A.shape[1] == (1 << m), A.shape
    print(f"m={m} terms={r}  log2(r)/m={math.log2(r)/m:.6f}", flush=True)
    bad = [k for k in range(r) if not is_stabilizer(A[k], m)]
    print(f"non-stabilizer terms: {len(bad)} {bad[:10]}", flush=True)
    # independent, complete affine-support check (is_stabilizer only samples 64 points)
    aff = 0
    for k in range(r):
        S = np.flatnonzero(np.abs(A[k]) > 1e-9)
        n = len(S)
        if n & (n - 1):
            aff += 1
            continue
        a0 = int(S[0])
        Sset = set(int(s) for s in S)
        # affine iff A = a0 + span(basis) with |A| = 2^d: build the span from a basis, O(|A|)
        basis, span = [], {0}
        for y in S:
            u = int(y) ^ a0
            if u not in span:
                basis.append(u)
                span = span | {t ^ u for t in span}
        if len(span) != n or {t ^ a0 for t in span} != Sset:
            aff += 1
        amp = A[k][S] / A[k][a0]
        if np.abs(np.abs(amp) - 1).max() > 1e-9:
            aff += 1
        ang = np.angle(amp) / (np.pi / 2)
        if np.abs(ang - np.round(ang)).max() > 1e-7:
            aff += 1
    print(f"terms failing the full affine-support / mu_4-amplitude check: {aff}", flush=True)
    An = A / np.linalg.norm(A, axis=1)[:, None]
    sv = np.linalg.svd(An, compute_uv=False)
    print(f"singular values: max {sv[0]:.3e} min {sv[-1]:.3e} -> rank "
          f"{int((sv > 1e-9 * sv[0]).sum())} of {r}", flush=True)
    Q = np.linalg.qr(An.conj().T)[0]          # 2^m x r orthonormal, columns span the row space
    w = weights(m)
    mx = 0.0
    for k in range(m + 1):
        t = (w == k).astype(np.complex128)
        t /= np.linalg.norm(t)
        res = np.linalg.norm(t - Q @ (Q.conj().T @ t))
        mx = max(mx, res)
    print(f"max residual of D^m_k over k=0..{m}: {mx:.3e}", flush=True)
    rng = np.random.default_rng(0)
    g = rng.standard_normal(m + 1) + 1j * rng.standard_normal(m + 1)
    t = sum(g[k] * (w == k) for k in range(m + 1)).astype(np.complex128)
    t /= np.linalg.norm(t)
    print(f"random symmetric state residual: {np.linalg.norm(t - Q @ (Q.conj().T @ t)):.3e}",
          flush=True)
    t = rng.standard_normal(1 << m) + 1j * rng.standard_normal(1 << m)
    t /= np.linalg.norm(t)
    print(f"CONTROL random vector residual: {np.linalg.norm(t - Q @ (Q.conj().T @ t)):.3e}",
          flush=True)
    ok = (len(bad) == 0) and (aff == 0) and (int((sv > 1e-9 * sv[0]).sum()) == r) and mx < 1e-8
    print(f"VERDICT: S({m}) <= {r} certified: {ok}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
