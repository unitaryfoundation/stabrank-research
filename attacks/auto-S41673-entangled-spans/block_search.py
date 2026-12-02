"""Adversary for SA_T (S41673) over block-product spans.

A word is a tuple of m letters; a letter is a b-qubit stabilizer state (all of them:
6, 60 or 1080 for b = 1, 2, 3, entangled ones included). The word is the tensor
product of its letters, an n = b*m qubit stabilizer state. For R words spanning W,
  ratio = cap_W(T^n) / (dim W * F^n),
computed exactly from the multiplicative Gram matrix and overlaps (no 2^n vectors).
SA_T says ratio <= 1.

usage: block_search.py b m R steps restarts seed [T0] [init]
  init: top (default: words of top product letters) or rand
"""
import sys
import numpy as np

W8 = np.exp(1j * np.pi / 4)
F = np.cos(np.pi / 8) ** 2


def stab_states(b):
    """All b-qubit stabilizer states, by closure of |0..0> under H, S, CNOT."""
    def key(v):
        i = np.flatnonzero(np.abs(v) > 1e-9)[0]
        v = v * np.exp(-1j * np.angle(v[i]))
        return tuple(np.round(v, 8).view(float)), v

    def gates(v):
        s = v.reshape([2] * b)
        out = []
        for q in range(b):
            for U in (np.array([[1, 1], [1, -1]]) / np.sqrt(2), np.diag([1, 1j])):
                t = np.moveaxis(np.tensordot(U, np.moveaxis(s, q, 0), axes=([1], [0])), 0, q)
                out.append(t.reshape(-1))
        for a in range(b):
            for c in range(b):
                if a != c:
                    t = s.copy()
                    i0 = [slice(None)] * b
                    i1 = [slice(None)] * b
                    i0[a] = i1[a] = 1
                    i0[c], i1[c] = 0, 1
                    tmp = t[tuple(i0)].copy()
                    t[tuple(i0)] = t[tuple(i1)]
                    t[tuple(i1)] = tmp
                    out.append(t.reshape(-1))
        return out

    v0 = np.zeros(2 ** b, complex)
    v0[0] = 1
    k0, v0 = key(v0)
    seen = {k0: v0}
    stack = [v0]
    while stack:
        v = stack.pop()
        for w in gates(v):
            k, w = key(w)
            if k not in seen:
                seen[k] = w
                stack.append(w)
    return np.array(list(seen.values()))


def setup(b):
    S = stab_states(b)
    t = np.array([1.0 + 0j])
    for _ in range(b):
        t = np.kron(t, np.array([1, W8]) / np.sqrt(2))
    tt = (S.conj() @ t) / np.sqrt(F ** b)     # normalised overlaps <a|T^b>/F^(b/2)
    G1 = S.conj() @ S.T                        # letter Gram <a|c>
    return S, tt, G1


def ratio(words, tt, G1):
    G = np.prod(G1[words[:, None, :], words[None, :, :]], axis=-1)
    t = np.prod(tt[words], axis=-1)
    lam, U = np.linalg.eigh(G)
    keep = lam > 1e-9 * lam[-1]
    r = int(keep.sum())
    cap = float(np.sum(np.abs(U[:, keep].conj().T @ t) ** 2 / lam[keep]))
    return cap / r, r, float(lam[keep][0])


def main():
    b, m, R, steps, restarts, seed = (int(a) for a in sys.argv[1:7])
    T0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.05
    init = sys.argv[8] if len(sys.argv) > 8 else "top"
    S, tt, G1 = setup(b)
    L = len(S)
    fid = np.abs(tt) ** 2
    top = np.flatnonzero(fid > 1 - 1e-9)
    print(f"b={b}: {L} letters, {len(top)} top letters, n={b*m}, R={R}, R F^n={R*F**(b*m):.4f}")
    rng = np.random.default_rng(seed)
    best = (-1, None)
    for rs in range(restarts):
        pool = top if init == "top" else np.arange(L)
        w = pool[rng.integers(len(pool), size=(R, m))]
        cur = ratio(w, tt, G1)[0]
        bl = (cur, w.copy())
        for it in range(steps):
            T = T0 * (1 - it / steps) + 1e-4
            w2 = w.copy()
            w2[rng.integers(R), rng.integers(m)] = rng.integers(L)
            val = ratio(w2, tt, G1)[0]
            if val >= cur or rng.random() < np.exp((val - cur) / T):
                w, cur = w2, val
                if cur > bl[0]:
                    bl = (cur, w.copy())
        v, r, lmin = ratio(bl[1], tt, G1)
        print(f"restart {rs}: ratio {v:.6f} dim {r} lam_min {lmin:.3e}", flush=True)
        if v > best[0]:
            best = bl
    v, r, lmin = ratio(best[1], tt, G1)
    print(f"OVERALL ratio {v:.6f} dim {r} lam_min {lmin:.3e}")
    for row in best[1]:
        print(" ".join(f"{a}:{fid[a]:.3f}" for a in row))


if __name__ == "__main__":
    main()
