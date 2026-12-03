"""Anneal over lists of k product stabilizer states on n qubits, keeping only
lists closed against ALL stabilizer states, starting from a given closed list.

A stabilizer state lies in span(L) iff it is orthogonal to the c = 2^n - k
columns of an orthonormal basis Omega of span(L)^perp. So closedness costs c
inner products per stabilizer state (streamed, supports cached).

Usage: cospan_anneal.py n steps seed start.txt [extra letters per word]
start.txt: one word per line over 0 1 + - i j (qubit 1 first); if the words are
shorter than n, each is tensored with every letter in the 5th argument (e.g.
"0+" turns a 4-qubit list into a 5-qubit list of twice the length).
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hyper_anneal import LET, Stab, lam, products, word  # noqa: E402

IPOW = np.array([1, 1j, -1, -1j])


def complement(A):
    U, sv, Vh = np.linalg.svd(A)
    r = int((sv > 1e-9).sum())
    return Vh[r:].conj().T, r  # columns span span(A rows)^perp


def in_span_count(st, Om, cap):
    c = 0
    for r, idx in st.sup:
        E = st.tab[r]
        Oi = Om[idx]
        for s in range(0, len(E), 1 << 15):
            ov = IPOW[E[s:s + (1 << 15)]].conj() @ Oi
            c += int((np.abs(ov).max(1) < 1e-9).sum())
        if c > cap:
            return c
    return c


def main():
    n, steps, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    words = [l.strip() for l in open(sys.argv[4]) if l.strip() and not l.startswith("#")]
    if len(words[0]) < n:
        words = [w + x for w in words for x in sys.argv[5]]
    rng = np.random.default_rng(seed)
    P = products(n)
    N = len(P)
    idx = [sum(LET.index(ch) * 6 ** (n - 1 - q) for q, ch in enumerate(w)) for w in words]
    k = len(idx)
    st = Stab(n)
    Om, r = complement(P[idx])
    assert r == k, "start list is dependent"
    print(f"start: k={k} in-span={in_span_count(st, Om, 10 ** 9)} lambda={lam(P[idx]):.4g}", flush=True)
    cur = lam(P[idx])
    best = (cur, list(idx))
    for t in range(steps):
        if t % 200 == 0:
            print(f"  step {t}: best log2(1/lam)={-np.log2(best[0]):.3f} "
                  f"exponent={-np.log2(best[0]) / np.log2(k):.3f}", flush=True)
        T = 0.7 * (1 - t / steps) + 1e-3
        new = list(idx)
        new[rng.integers(k)] = int(rng.integers(N))
        if len(set(new)) < k:
            continue
        A = P[new]
        l = lam(A)
        if l < 1e-12:
            continue
        d = np.log2(cur) - np.log2(l)
        if not (d > 0 or rng.random() < np.exp(d / T)):
            continue
        Om, _ = complement(A)
        if int((np.abs(P.conj() @ Om).max(1) < 1e-9).sum()) != k:
            continue
        if in_span_count(st, Om, k) != k:
            continue
        idx, cur = new, l
        if cur < best[0]:
            best = (cur, list(idx))
    print(f"BEST n={n} k={k} lambda={best[0]:.6g} log2(1/lam)={-np.log2(best[0]):.3f} "
          f"exponent={-np.log2(best[0]) / np.log2(k):.3f}", flush=True)
    print("words:", " ".join(word(i, n) for i in best[1]), flush=True)


if __name__ == "__main__":
    main()
