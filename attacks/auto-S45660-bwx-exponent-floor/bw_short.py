"""Short vectors of the Barnes-Wall lattice L_n (n <= 3) and their stabilizer extent.

g-coordinates: g = 2^(n/2) b in Z[i]^(2^n). b in L_n iff the Moebius transform
mu_g(T) is divisible by phi^|T|, phi = 1+i (monomial basis phi^|T| x_T of 2^(n/2) L_n).
Usage: bw_short.py n Nmax   -> classes of vectors with 1 < ||b||^2 <= Nmax.
"""
import sys
import itertools
import numpy as np
import cvxpy as cp

sys.path.insert(0, ".")


def in_lattice(G, n):
    """G: (k, 2^n) complex integer array. Boolean mask of rows in 2^(n/2) L_n."""
    re = np.rint(G.real).astype(np.int64)
    im = np.rint(G.imag).astype(np.int64)
    ok = (np.abs(G.real - re) < 1e-9).all(1) & (np.abs(G.imag - im) < 1e-9).all(1)
    re, im = re.copy(), im.copy()
    for i in range(n):
        bit = 1 << (n - 1 - i)
        for x in range(2 ** n):
            if x & bit:
                re[:, x] -= re[:, x ^ bit]
                im[:, x] -= im[:, x ^ bit]
    for x in range(2 ** n):
        k = bin(x).count("1")
        j = k // 2
        a, b = re[:, x], im[:, x]
        good = (a % (1 << j) == 0) & (b % (1 << j) == 0)
        if k % 2:
            good &= ((a >> j) + (b >> j)) % 2 == 0
        ok &= good
    return ok


def shell(n, M):
    """Rows g of 2^(n/2) L_n with ||b||^2 = ||g||^2 / 2^n <= M."""
    if n == 0:
        r = int(np.floor(np.sqrt(M)))
        pts = [a + 1j * b for a in range(-r, r + 1) for b in range(-r, r + 1)
               if a * a + b * b <= M + 1e-9]
        return np.array(pts, complex).reshape(-1, 1)
    S = shell(n - 1, 2 * M)
    nrm = (np.abs(S) ** 2).sum(1) / 2 ** (n - 1)
    out = []
    for u, nu in zip(S, nrm):
        W = S[nrm <= 2 * M - nu + 1e-9]
        G = np.hstack([np.tile(u, (len(W), 1)), W])
        out.append(G[in_lattice(G, n)])
    return np.vstack(out)


def stabilizer_states(n):
    from importlib.util import spec_from_file_location, module_from_spec
    p = "attacks/auto-S42120-rank-extent-adversary/rank2_extent.py"
    spec = spec_from_file_location("r2", p)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.stabilizer_states(n)


def extent(v, A):
    c = cp.Variable(A.shape[0], complex=True)
    prob = cp.Problem(cp.Minimize(cp.norm1(c)), [A.T @ c == v])
    prob.solve()
    return prob.value ** 2


def main():
    n, Nmax = int(sys.argv[1]), float(sys.argv[2])
    G = shell(n, Nmax)
    B = G / 2 ** (n / 2)
    N = (np.abs(B) ** 2).sum(1)
    A = stabilizer_states(n)
    print(f"n={n}: {len(B)} vectors with ||b||^2 <= {Nmax}; {len(A)} stabilizer states",
          flush=True)
    for val in sorted(set(np.round(N, 6))):
        print(f"  shell {val}: {np.sum(np.abs(N - val) < 1e-6)}", flush=True)
    classes = {}
    for b, nb in zip(B, N):
        if nb < 1 + 1e-9:
            continue
        ov = np.sort(np.round(np.abs(A.conj() @ b) ** 2, 6))
        key = (round(nb, 6), tuple(ov[-40:]), round(float(np.sum(ov ** 2)), 6))
        classes.setdefault(key, b)
    print(f"{len(classes)} fingerprint classes with 1 < N <= {Nmax}", flush=True)
    for key, b in sorted(classes.items(), key=lambda kv: kv[0][0]):
        nb = key[0]
        F = max(key[1]) / nb
        xi = extent(b, A)
        c = np.log(xi) / np.log(nb)
        print(f"N={nb:.4f} maxov2={max(key[1]):.4f} F={F:.4f} xi={xi:.5f} "
              f"kappa={xi / nb:.5f} c=log xi/log N={c:.4f} b*2^(n/2)={np.round(b * 2 ** (n / 2), 3)}",
              flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
