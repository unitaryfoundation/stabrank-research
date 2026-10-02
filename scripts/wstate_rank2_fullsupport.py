"""Independent check of the (full, full) rank-2 case: t_m = c_1 u + c_2 v with supp u = supp v = F_2^m forces
w = u/v (a stabilizer phase function i^{alpha}(-1)^Q, alpha in RM(1,m), Q in RM(2,m)) to be constant off B and
different from that constant on all of B.  Enumerate all 4 * 4^m * 2^{C(m,2)} phase functions and count those constant
off B (m = 3: should exist [F1]; m >= 4: should be none).  Also reports deg_F2(1_B).
Run: uv run --with numpy python scripts/wstate_rank2_fullsupport.py
"""
import itertools, time
import numpy as np


def run(m):
    t0 = time.time()
    D = 1 << m
    xs = np.arange(D)
    Z = ((xs[:, None] >> np.arange(m)) & 1).astype(np.int64)
    B = np.zeros(D, dtype=bool)
    B[0] = True
    for i in range(m):
        B[1 << i] = True
    off = ~B
    # first digit: alpha in RM(1,m) (2^{m+1}); second digit: Q in RM(2,m) (2^{1+m+C(m,2)})
    F1 = np.concatenate([np.ones((D, 1), np.int64), Z], axis=1)
    pairs = list(itertools.combinations(range(m), 2))
    F2 = np.concatenate([F1] + ([np.stack([Z[:, i] * Z[:, j] for i, j in pairs], axis=1)] if pairs else []), axis=1)
    n1, n2 = F1.shape[1], F2.shape[1]
    A = ((np.arange(1 << n1)[:, None] >> np.arange(n1)) & 1).astype(np.int64)
    a_vals = (A @ F1.T) % 2                                   # (2^n1, D)
    Qc = ((np.arange(1 << n2)[:, None] >> np.arange(n2)) & 1).astype(np.int64)
    count = 0
    good = 0
    for chunk in range(0, Qc.shape[0], 1 << 14):
        q_vals = (Qc[chunk:chunk + (1 << 14)] @ F2.T) % 2          # (c, D)
        w = (a_vals[:, None, :] + 2 * q_vals[None, :, :]) % 4     # (2^n1, c, D)
        w = w.reshape(-1, D)
        const_off = (w[:, off] == w[:, [0 if not B[0] else np.nonzero(off)[0][0]]]).all(axis=1)
        count += int(const_off.sum())
        if const_off.any():
            ww = w[const_off]
            cst = ww[:, np.nonzero(off)[0][0]]
            good += int((ww[:, B] != cst[:, None]).all(axis=1).sum())
    # degree of 1_B over F_2 via Moebius inversion
    f = B.astype(np.int64)
    for i in range(m):
        f = f.reshape(-1, 2, 1 << i)
        f[:, 1, :] ^= f[:, 0, :]
        f = f.reshape(D)
    deg = max(bin(x).count("1") for x in range(D) if f[x])
    print(f"m = {m}: {(1 << n1) * (1 << n2)} phase functions; constant off B: {count}; of those also != const on all of B: {good}; "
          f"deg_F2(1_B) = {deg}   [{time.time()-t0:.1f}s]")


if __name__ == "__main__":
    for m in (3, 4, 5, 6):
        run(m)
