"""R16: the symmetric stabilizer states on b qubits, as weight-functions f:{0..b}->C.

A permutation-invariant stabilizer state on b qubits is 1_A * i^phi with A an
S_b-invariant affine subspace of F_2^b.  Those are exactly
    {0}, {1^b}, {0,1^b}, E (even weight), O (odd weight), V = F_2^b
(proof: the S_b-submodules of F_2^b are 0, <1^b>, E, V, and an invariant coset v+U
needs v+sigma(v) in U for all sigma).  Given A we enumerate every function that is
constant on the weight levels of A with values in mu_4 and test it with
dicke_common.is_stabilizer.  That is exhaustive.

usage: uv run --with numpy python scripts/r16_symstab.py [bmax] [--check]
  --check  also cross-checks against the full stabilizer enumeration for b<=4.
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import is_stabilizer

I4 = np.array([1, 1j, -1, -1j])


def ray_key(f, tol=1e-9):
    j = int(np.argmax(np.abs(f) > tol))
    u = np.round(f / f[j] * 1e6)
    return tuple(u.real.astype(np.int64).tolist() + u.imag.astype(np.int64).tolist())


def weights_b(b):
    x = np.arange(1 << b)
    w = np.zeros(1 << b, dtype=np.int64)
    for i in range(b):
        w += (x >> i) & 1
    return w


def sym_states(b, verbose=False):
    """All symmetric stabilizer states on b qubits, as weight-functions of length b+1."""
    n = np.arange(b + 1)
    w = weights_b(b)
    e2 = (n * (n - 1) // 2) % 2
    supports = {
        "zero": (n == 0),
        "one": (n == b),
        "ghz": (n == 0) | (n == b),
        "even": (n % 2 == 0),
        "odd": (n % 2 == 1),
        "full": np.ones(b + 1, bool),
    }
    out, seen, desc = [], set(), []

    def add(f, d):
        f = np.asarray(f, dtype=np.complex128)
        if np.abs(f).max() < 1e-9:
            return
        k = ray_key(f)
        if k not in seen:
            seen.add(k)
            out.append(f)
            desc.append(d)

    for name, S in supports.items():
        lv = np.flatnonzero(S)
        if name == "full":
            # analytic: phase i^{a n} (-1)^{c C(n,2)}
            for a in range(4):
                for c in range(2):
                    add((1j ** (a * n)) * ((-1.0) ** (c * e2)) * S, f"full a={a} c={c}")
            continue
        for ph in itertools.product(range(4), repeat=len(lv)):
            if ph[0] != 0:
                continue  # fix the first amplitude to 1 (rays)
            f = np.zeros(b + 1, dtype=np.complex128)
            f[lv] = I4[list(ph)]
            v = f[w]
            if is_stabilizer(v, b):
                add(f, f"{name} {ph}")
    if verbose:
        for f, d in zip(out, desc):
            print("   ", d, np.round(f, 3), flush=True)
    return np.array(out), desc


def main():
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    check = "--check" in sys.argv
    for b in range(1, bmax + 1):
        F, desc = sym_states(b)
        # sanity: every one really is a stabilizer state
        w = weights_b(b)
        bad = sum(0 if is_stabilizer(f[w], b) else 1 for f in F)
        print(f"b={b}: |F_b|={len(F)}  dim span={np.linalg.matrix_rank(F)} of {b+1}  "
              f"non_stabilizer={bad}", flush=True)
    if check:
        from dtop_common import iter_stab_chunks
        for b in range(1, 5):
            w = weights_b(b)
            seen = set()
            for V, _ in iter_stab_chunks(b):
                ok = np.ones(V.shape[0], bool)
                for k in range(b + 1):
                    cols = np.flatnonzero(w == k)
                    if len(cols) > 1:
                        blk = V[:, cols]
                        ok &= np.abs(blk - blk[:, :1]).max(axis=1) < 1e-9
                for row in V[ok]:
                    f = np.array([row[np.flatnonzero(w == k)[0]] for k in range(b + 1)])
                    seen.add(ray_key(f))
            F, _ = sym_states(b)
            mine = {ray_key(f) for f in F}
            print(f"CHECK b={b}: exhaustive {len(seen)} mine {len(mine)} equal={seen == mine}",
                  flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
