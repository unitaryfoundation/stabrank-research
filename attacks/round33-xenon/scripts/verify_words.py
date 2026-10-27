"""Independent re-verification of product-word decompositions of the pi/8 state.

Usage: verify_words.py file.json ...   (keys: k, words over '01+-ij', coefs [[re,im],...])
For each file: rank of the word matrix, least-squares residual of u^{(x)k}, E_k, O_k
in the span, and the residual of the stored coefficients. A file passes only if all
four residuals are below 1e-9; the process exits 1 if any file fails.
"""
import json
import sys
import numpy as np

LET = {'0': [1, 0], '1': [0, 1], '+': [1, 1], '-': [1, -1], 'i': [1, 1j], 'j': [1, -1j]}
W8 = np.exp(1j * np.pi / 4)


def vec(word):
    v = np.array([1], complex)
    for ch in word:
        v = np.kron(v, np.array(LET[ch], complex))
    return v


def main():
    allok = True
    for path in sys.argv[1:]:
        rec = json.load(open(path))
        k, words = int(rec["k"]), rec["words"]
        A = np.stack([vec(w) for w in words], 1)
        u = np.array([1], complex)
        for _ in range(k):
            u = np.kron(u, np.array([1, W8]))
        wt = np.array([bin(x).count("1") for x in range(2 ** k)])
        E = np.where(wt % 2 == 0, 1j ** (wt // 2), 0)
        O = np.where(wt % 2 == 1, 1j ** ((wt - 1) // 2), 0)
        assert np.allclose(E + W8 * O, u)

        def res(t):
            c = np.linalg.lstsq(A, t, rcond=None)[0]
            return np.linalg.norm(A @ c - t) / np.linalg.norm(t)
        # the stored coefficients must reproduce u^{(x)k} too; a missing or
        # mismatched coefficient list is a failure, not a NaN to ignore
        stored = float("inf")
        if "coefs" in rec and len(rec["coefs"]) == len(words):
            c = np.array([complex(a, b) for a, b in rec["coefs"]])
            stored = np.linalg.norm(A @ c - u) / np.linalg.norm(u)
        ok = res(u) < 1e-9 and res(E) < 1e-9 and res(O) < 1e-9 and stored < 1e-9
        allok &= ok
        print(f"{path.split('/')[-1]}: k={k} words={len(words)} distinct={len(set(words))} "
              f"rank={np.linalg.matrix_rank(A)} res(u)={res(u):.1e} res(E)={res(E):.1e} "
              f"res(O)={res(O):.1e} stored={stored:.1e} {'OK' if ok else 'FAIL'}")
    print("ALL OK" if allok else "SOME FAILED")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
