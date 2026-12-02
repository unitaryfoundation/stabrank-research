"""Test BC(Xi_f, Xi_T) <= max_Q F(f, Q T^n) numerically.

BC = 2^-n sum_{P in {I,X,Y}^n} a_P |<P>_f|, a_P = <P>_T = 2^(-w(P)/2).
F_max = max over Pauli strings Q of |<Q T^n | f>|^2.
Prints, for each n, the largest gap BC - F_max found by random search plus hill climbing,
and for n = 2 the exhaustive check over sign patterns s of lambda_max(O_s) against F_max of the top eigenvector.
"""
import itertools
import sys

import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
T1 = np.array([1, np.exp(1j * np.pi / 4)], dtype=complex) / np.sqrt(2)


def kron_all(ms):
    out = np.array([[1.0 + 0j]])
    for m in ms:
        out = np.kron(out, m)
    return out


def setup(n):
    paulis, weights = [], []
    for word in itertools.product(range(3), repeat=n):
        mats = [(I2, X, Y)[k] for k in word]
        paulis.append(kron_all(mats))
        weights.append(2.0 ** (-sum(1 for k in word if k) / 2))
    Tn = kron_all([T1.reshape(2, 1)] * n).ravel()
    images = []
    for word in itertools.product(range(4), repeat=n):
        mats = [(I2, X, Y, Z)[k] for k in word]
        images.append(kron_all(mats) @ Tn)
    return np.array(paulis), np.array(weights), np.array(images)


def bc(f, paulis, weights, n):
    ev = np.einsum("i,pij,j->p", f.conj(), paulis, f).real
    return np.sum(weights * np.abs(ev)) / 2 ** n


def fmax(f, images):
    return np.max(np.abs(images.conj() @ f) ** 2)


def gap(f, P, w, imgs, n):
    f = f / np.linalg.norm(f)
    return bc(f, P, w, n) - fmax(f, imgs)


def search(n, restarts, steps, rng):
    P, w, imgs = setup(n)
    d = 2 ** n
    best, bestf = -1.0, None
    for _ in range(restarts):
        f = rng.normal(size=d) + 1j * rng.normal(size=d)
        g = gap(f, P, w, imgs, n)
        scale = 0.3
        for _ in range(steps):
            h = f + scale * (rng.normal(size=d) + 1j * rng.normal(size=d))
            gh = gap(h, P, w, imgs, n)
            if gh > g:
                f, g = h, gh
            else:
                scale *= 0.995
            if scale < 1e-4:
                scale = 0.3
        if g > best:
            best, bestf = g, f / np.linalg.norm(f)
    return best, bestf


def exhaustive_n2():
    n = 2
    P, w, imgs = setup(n)
    worst = -1.0
    count = 0
    for signs in itertools.product((1, -1), repeat=len(w) - 1):
        s = np.array((1,) + signs)
        O = np.einsum("p,p,pij->ij", s, w, P) / 2 ** n
        vals, vecs = np.linalg.eigh(O)
        top = vecs[:, -1]
        g = vals[-1] - fmax(top, imgs)
        worst = max(worst, g)
        count += 1
    print(f"n=2 exhaustive: {count} sign patterns, max lambda_max(O_s) - Fmax(top) = {worst:.6f}")


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    exhaustive_n2()
    for n, R, S in ((1, 20, 400), (2, 40, 1500), (3, 30, 2000), (4, 10, 2000)):
        best, f = search(n, R, S, rng)
        print(f"n={n}: max gap BC - Fmax found = {best:.6f}", flush=True)
