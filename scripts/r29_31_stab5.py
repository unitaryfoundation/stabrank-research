"""Round 29 route 31: copies of r26_01_five.enum_stab_fast / keys / normalise (verbatim logic),
so that the box needs only r26_01_stab.py.  All n-qubit stabilizer rays, first nonzero entry 1."""
import itertools
import numpy as np
import r26_01_stab as st


def enum_stab_fast(n):
    out = []
    for A in st.flats(n):
        x0, gens = st.basis_of(A)
        k = len(gens)
        ys = np.array(list(itertools.product([0, 1], repeat=k)), dtype=np.int64).reshape(-1 if k else 1, k)
        pts = np.full(len(ys), x0, dtype=np.int64)
        for j in range(k):
            pts ^= ys[:, j] * gens[j]
        pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
        mono = np.concatenate([ys] + [(ys[:, a] * ys[:, b])[:, None] for a, b in pairs], axis=1) \
            if pairs else ys
        lin = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.int64).reshape(-1 if k else 1, k)
        quad = 2 * np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64).reshape(2 ** len(pairs), len(pairs))
        coef = np.concatenate([np.repeat(lin, len(quad), axis=0), np.tile(quad, (len(lin), 1))], axis=1)
        E = (coef @ mono.T) % 4 if k > 0 else np.zeros((1, 1), np.int64)
        V = np.zeros((len(coef), 2 ** n), dtype=np.complex64)
        V[:, pts] = (1j ** E).astype(np.complex64)
        out.append(V)
    S = np.concatenate(out)
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    return np.round(S.real) + 1j * np.round(S.imag)


def keys(S):
    re = np.rint(S.real).astype(np.int64)
    im = np.rint(S.imag).astype(np.int64)
    code = np.zeros(re.shape, np.int64)
    code[(re == 1)] = 1
    code[(im == 1)] = 2
    code[(re == -1)] = 3
    code[(im == -1)] = 4
    half = S.shape[1] // 2
    w = 5 ** np.arange(half, dtype=np.int64)
    return code[:, :half] @ w, code[:, half:] @ w


def normalise(S):
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    return np.round(S.real) + 1j * np.round(S.imag)
