"""Gram conditioning of the exact stabilizer decompositions we hold.

For each decomposition psi = sum_j c_j s_j (unit stabilizer terms s_j, unit
target psi) this script reports the Gram matrix G = (<s_i|s_j>), its smallest
eigenvalue, its condition number, and the split of the identity
    1 = b^* G^{-1} b = sum_k |(U^* b)_k|^2 / lambda_k,   b_i = <s_i|psi>,
G = U diag(lambda) U^*, that is, how much of the certificate sits on each
eigenvalue of G.  It also reports b^2 = sum_i |<s_i|psi>|^2, the largest
single overlap max_i |<s_i|psi>|^2, and a^2 = sum_j |c_j|^2, the squared
2-norm of the coefficient vector on unit terms (a = G^{-1} b).  These are
numerics on small ranks and prove nothing.

Sources:
  * Dicke witnesses of Appendix A of main.tex, rebuilt here from their
    formulas (u_{n,e}, v_{n,e}, GHZ, Bell pairs) and checked against the
    target by an exact-to-rounding linear solve;
  * W_n pairing and symmetric decompositions, n <= 8;
  * magic-state witnesses of the public board, read from the stabrank
    checkout at origin/main with `git show` (read only): orbits qubit_H
    (the H-type state, Clifford equivalent to (|0> + e^{i pi/4}|1>)/sqrt 2)
    and qubit_T (the Bravyi-Kitaev face state), m <= 6.

Run with the stabrank .venv python (numpy).  Output is markdown.
"""

import json
import subprocess
import sys
from math import comb

import numpy as np

STABRANK = "/Users/vincent.russo/Projects/genesis/stabrank"


# ------------------------------------------------------------ vectors -------

def basis(n, bits):
    v = np.zeros(2 ** n, dtype=complex)
    v[int("".join(map(str, bits)), 2)] = 1
    return v


def weights(n):
    return np.array([bin(i).count("1") for i in range(2 ** n)])


def delta(n, k):
    return (weights(n) == k).astype(complex)


def u_vec(n, eps):
    return (weights(n) % 2 == eps).astype(complex)


def v_vec(n, eps):
    w = weights(n)
    return np.where(w % 2 == eps, 1j ** w, 0).astype(complex)


def ghz(n):
    v = np.zeros(2 ** n, dtype=complex)
    v[0] = 1
    v[-1] = 1
    return v


def bell_pair(n, j):
    """|01> + |10> on qubits (2j-1, 2j), |0> elsewhere; 1-indexed j."""
    a = [0] * n
    b = [0] * n
    a[2 * j - 2] = 1
    b[2 * j - 1] = 1
    return basis(n, a) + basis(n, b)


def kron(*vs):
    out = np.array([1], dtype=complex)
    for v in vs:
        out = np.kron(out, v)
    return out


def x_all(v):
    return v[::-1].copy()


def ket(bits):
    return basis(len(bits), bits)


# ------------------------------------------------------- decompositions -----

def dicke_decompositions():
    D = {}
    D["W_3 (u,v symmetric)"] = (delta(3, 1), [u_vec(3, 1), v_vec(3, 1)], "optimal, chi = 2")
    D["W_3 (pair + point)"] = (delta(3, 1), [bell_pair(3, 1), ket([0, 0, 1])], "optimal, chi = 2")
    D["W_4 (pairs)"] = (delta(4, 1), [bell_pair(4, 1), bell_pair(4, 2)], "optimal, chi = 2")
    D["W_5 (pairs + point)"] = (delta(5, 1), [bell_pair(5, 1), bell_pair(5, 2), ket([0, 0, 0, 0, 1])], "optimal, chi = 3")
    D["W_5 (u,v symmetric)"] = (delta(5, 1), [u_vec(5, 1), v_vec(5, 1), ket([1] * 5)], "optimal, chi = 3")
    D["W_6 (pairs)"] = (delta(6, 1), [bell_pair(6, j) for j in (1, 2, 3)], "optimal, chi = 3")
    D["W_7 (pairs + point)"] = (delta(7, 1), [bell_pair(7, j) for j in (1, 2, 3)] + [ket([0] * 6 + [1])], "optimal, chi = 4")
    D["W_8 (pairs)"] = (delta(8, 1), [bell_pair(8, j) for j in (1, 2, 3, 4)], "optimal, chi = 4")
    D["D(4,2)"] = (delta(4, 2), [u_vec(4, 0), ghz(4)], "optimal, chi = 2")
    D["D(5,2)"] = (delta(5, 2), [u_vec(5, 0), v_vec(5, 0)], "optimal, chi = 2 (unique)")
    D["D(6,2)"] = (delta(6, 2), [u_vec(6, 0), v_vec(6, 0), ket([1] * 6)], "optimal, chi = 3 (unique)")
    D["D(6,3)"] = (delta(6, 3), [u_vec(6, 1), v_vec(6, 1)], "optimal, chi = 2")
    D["D(7,3)"] = (delta(7, 3), [u_vec(7, 1), v_vec(7, 1), ket([1] * 7)], "optimal, chi = 3 (unique)")
    D["D(8,4)"] = (delta(8, 4), [u_vec(8, 0), v_vec(8, 0), ghz(8)], "optimal, chi = 3 (unique)")
    zero, one = ket([0]), ket([1])
    D["D(7,2) (rank 6 witness)"] = (
        delta(7, 2),
        [kron(zero, u_vec(6, 0)), kron(zero, v_vec(6, 0)), kron(zero, ket([1] * 6))]
        + [kron(one, bell_pair(6, j)) for j in (1, 2, 3)],
        "best known 6, chi in {5, 6}")
    D["D(8,3) (rank 6 witness)"] = (
        delta(8, 3),
        [u_vec(8, 1), v_vec(8, 1)] + [x_all(bell_pair(8, j)) for j in (1, 2, 3, 4)],
        "best known 6, chi in {5, 6}")
    bell2 = bell_pair(2, 1)
    D["D(8,2) (rank 7 witness)"] = (
        delta(8, 2),
        [kron(ket([0, 0]), u_vec(6, 0)), kron(ket([0, 0]), v_vec(6, 0)), kron(ket([0, 0]), ket([1] * 6))]
        + [kron(bell2, bell_pair(6, j)) for j in (1, 2, 3)]
        + [kron(ket([1, 1]), ket([0] * 6))],
        "best known 7, chi in {5, 6, 7}")
    return D


def term_vector(term, n):
    """Qubit witness term: sum_y i^{l.y} (-1)^{Q(y)} |x0 + W y>, Q upper triangular."""
    k = int(term["k"])
    x0 = [int(a) % 2 for a in term["x0"]]
    W = [[int(a) % 2 for a in row] for row in term.get("W", [])]
    Q = [[int(a) % 2 for a in row] for row in term.get("Q", [[0] * k for _ in range(k)])]
    l = [int(a) % 4 for a in term.get("l", [0] * k)]
    v = np.zeros(2 ** n, dtype=complex)
    for idx in range(2 ** k):
        y = [(idx >> r) & 1 for r in range(k)]
        x = [(x0[c] + sum(y[r] * W[r][c] for r in range(k))) % 2 for c in range(n)]
        pos = int("".join(map(str, x)), 2)
        q = sum(Q[i][j] * y[i] * y[j] for i in range(k) for j in range(i, k))
        ph = sum(l[i] * y[i] for i in range(k))
        v[pos] += (1j ** ph) * ((-1) ** q)
    return v


def board_decompositions():
    D = {}
    beta = np.arccos(1 / np.sqrt(3)) / 2
    single = {
        "qubit_H": np.array([1, np.sqrt(2) - 1], dtype=complex),
        "qubit_T": np.array([np.cos(beta), np.exp(1j * np.pi / 4) * np.sin(beta)]),
    }
    files = {
        ("qubit_H", 2, 2): "optimal, chi = 2",
        ("qubit_H", 3, 3): "optimal, chi = 3",
        ("qubit_H", 4, 4): "optimal, chi = 4",
        ("qubit_H", 5, 6): "optimal, chi = 6",
        ("qubit_H", 6, 6): "optimal, chi = 6 (QPG cat)",
        ("qubit_H", 6, 7): "non-optimal historical rank 7 (BSS)",
        ("qubit_T", 2, 2): "optimal, chi = 2",
        ("qubit_T", 3, 3): "optimal, chi = 3",
        ("qubit_T", 4, 3): "optimal, chi = 3",
        ("qubit_T", 5, 6): "optimal, chi = 6",
        ("qubit_T", 6, 6): "optimal, chi = 6 (products)",
    }
    for (orbit, m, r), label in files.items():
        path = f"origin/main:bounds/{orbit}-m{m}-upper-{r}.json"
        raw = subprocess.run(["git", "-C", STABRANK, "show", path],
                             capture_output=True, text=True, check=True).stdout
        d = json.loads(raw)
        terms = [term_vector(t, m) for t in d["witness"]["terms"]]
        target = kron(*([single[orbit]] * m))
        D[f"{orbit} m={m} rank {r}"] = (target, terms, label)
    return D


# ------------------------------------------------------------ analysis ------

def analyze(target, terms):
    psi = target / np.linalg.norm(target)
    S = np.array([t / np.linalg.norm(t) for t in terms]).T          # columns
    r = S.shape[1]
    coef, res, rank, _ = np.linalg.lstsq(S, psi, rcond=None)
    resid = np.linalg.norm(S @ coef - psi)
    G = S.conj().T @ S
    lam, U = np.linalg.eigh(G)
    b = S.conj().T @ psi
    share = np.abs(U.conj().T @ b) ** 2 / lam
    assert abs(share.sum() - 1) < 1e-8, share.sum()
    return dict(r=r, resid=resid, rank=rank, lam=lam, share=share,
                bnorm2=float(np.vdot(b, b).real), fid=float(np.max(np.abs(b) ** 2)),
                coef=coef, anorm2=float(np.vdot(coef, coef).real))


def main():
    rows = []
    allD = list(dicke_decompositions().items()) + list(board_decompositions().items())
    print("| decomposition | r | status | lambda_min | lambda_max | cond | share of lambda_min | shares (ascending lambda) | b^2 | max b_i^2 | a^2 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for name, (target, terms, label) in allD:
        a = analyze(target, terms)
        assert a["resid"] < 1e-9, (name, a["resid"])
        assert a["rank"] == a["r"], (name, a["rank"], a["r"])
        lam, sh = a["lam"], a["share"]
        shares = " ".join(f"{s:.3f}" for s in sh)
        print(f"| {name} | {a['r']} | {label} | {lam[0]:.4f} | {lam[-1]:.4f} | "
              f"{lam[-1] / lam[0]:.2f} | {sh[0]:.3f} | {shares} | {a['bnorm2']:.4f} | {a['fid']:.4f} | {a['anorm2']:.4f} |")
        rows.append((name, a["r"], lam[0]))
    print()
    print("lambda_min against r (all rows), with r^{-1}, r^{-3/2}, r^{-2} for scale:")
    print("| decomposition | r | lambda_min | r^-1 | r^-3/2 | r^-2 |")
    print("|---|---|---|---|---|---|")
    for name, r, lm in rows:
        print(f"| {name} | {r} | {lm:.4f} | {1 / r:.4f} | {r ** -1.5:.4f} | {r ** -2:.4f} |")


if __name__ == "__main__":
    main()
