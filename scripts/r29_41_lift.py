"""Route 41 (round 29): lift complete lists of optimal 3-term decompositions of t_{3,j} through
the slice lemma S0373 item 4, from n qubits to n+1 qubits, up to NMAX.

T = t^(n+1)_{3,j}; slice x_new = 0 is t^(n)_{3,j}, slice x_new = 1 is t^(n)_{3,j-1}.  If a slice
c has chi(c) = 3 with complete list L(c), then (S0373 (4)) chi(T) = 3 iff some D in L(c) admits
v_k in {0} u {mu P u_k} with sum_k c_k v_k = other slice, and the lifts are ALL optimal
decompositions of T.  Empty lift list => chi(T) >= 4.  Coefficients are inherited, so depths are.
Base lists: data/r29_41_rank3_n4_mod{J}.json (scripts/r29_41_rank3.py 4 mod J).
Usage: uv run --with numpy python scripts/r29_41_lift.py NMAX
"""
import sys, os, json
from fractions import Fraction as Fr
import numpy as np

DATA = "attacks/round29-depth/data"
VAL = np.array([0, 1, 1j, -1, -1j])


def parse(cs):
    # format "a+bi" (r29_41_exact.cstr) with a, b Fractions possibly negative ("a+-bi")
    a, b = cs[:-1].rsplit("+", 1)
    return (Fr(a), Fr(b))


def tgt(n, j):
    w = np.array([bin(x).count("1") for x in range(1 << n)])
    return (w % 3 == j % 3).astype(np.complex128)


def orbit(u, n):
    N = 1 << n
    xs = np.arange(N)
    par = np.array([[bin(z & x).count("1") & 1 for x in range(N)] for z in range(N)])
    out = {}
    for a in range(N):
        ua = u[xs ^ a]
        for z in range(N):
            v = ((-1.0) ** par[z][xs ^ a]) * ua
            for mu in (1, 1j, -1, -1j):
                w = mu * v
                out[(w.round(6) + 0.0).tobytes()] = w
    return list(out.values())


def lift(D, n, other, base_is_1):
    """D: dict with states (codes) and coeffs; returns list of lifted decompositions."""
    us = [VAL[np.array(s)] for s in D["states"]]
    cs = [parse(c) for c in D["coeffs"]]
    den = 1
    for c in cs:
        den = np.lcm(np.lcm(den, c[0].denominator), c[1].denominator)
    cz = [complex(float(c[0] * den), float(c[1] * den)) for c in cs]
    W = []
    for u, c in zip(us, cz):
        vs = [np.zeros(1 << n, complex)] + orbit(u, n)
        W.append((np.array(vs), c))
    tgtv = other * den
    rng = np.random.default_rng(7)
    h1, h2 = rng.integers(-2**62, 2**62, size=(2, 1 << n), dtype=np.int64)

    def hsh(M):
        return np.rint(M.real).astype(np.int64) @ h1 + np.rint(M.imag).astype(np.int64) @ h2
    V0, c0 = W[0]; V1, c1 = W[1]; V2, c2 = W[2]
    H2 = hsh(c2 * V2)
    look = {}
    for k, hv in enumerate(H2):
        look.setdefault(int(hv), []).append(k)
    res = []
    for i0 in range(len(V0)):
        R = tgtv - c0 * V0[i0] - c1 * V1          # rows: residual for each choice of v_1
        for i1, hv in enumerate(hsh(R)):
            for i2 in look.get(int(hv), []):
                if np.allclose(R[i1], c2 * V2[i2], atol=1e-9):
                    vs = [V0[i0], V1[i1], V2[i2]]
                    st = []
                    for u, v in zip(us, vs):
                        full = np.concatenate([v, u] if base_is_1 else [u, v])
                        st.append([int(np.argmin(np.abs(VAL - z))) for z in full])
                    res.append({"states": st, "coeffs": D["coeffs"], "depth": D["depth"]})
    return res


def canon_key(D):
    return tuple(sorted(tuple(s) for s in D["states"]))


if __name__ == "__main__":
    nmax = int(sys.argv[1])
    lists = {}
    f0, f1 = f"{DATA}/r29_41_rank3_n4_mod0.json", f"{DATA}/r29_41_rank3_n4_mod1.json"
    if os.path.exists(f0) and not os.path.exists(f1):
        # t^(4)_{3,1} = X^{(x)4} t^(4)_{3,0}: permute indices x -> x ^ 15 in every state
        B = json.load(open(f0))
        for key in ("rank2", "rank3"):
            for D in B[key]:
                D["states"] = [[s[x ^ 15] for x in range(16)] for s in D["states"]]
        B["target"] = "mod 1 (X image of mod 0)"
        json.dump(B, open(f1, "w"))
    for j in (0, 1, 2):
        fn = f"{DATA}/r29_41_rank3_n4_mod{j}.json"
        if os.path.exists(fn):
            L = json.load(open(fn))["rank3"]
            if json.load(open(fn))["rank2"] == []:
                lists[(4, j)] = L
    print("base n=4:", {k: len(v) for k, v in lists.items()}, flush=True)
    for n in range(4, nmax):
        for j in (0, 1, 2):
            s0, s1 = tgt(n, j), tgt(n, j - 1)
            results = {}
            for side, base_key, other in ((0, (n, j), s1), (1, (n, (j - 1) % 3), s0)):
                if base_key in lists:
                    out = []
                    for D in lists[base_key]:
                        out += lift(D, n, other, base_is_1=(side == 1))
                    results[side] = out
            if not results:
                print(f"n={n+1} j={j}: no rank-3 slice list, skipped", flush=True)
                continue
            keysets = {side: set(map(canon_key, out)) for side, out in results.items()}
            if len(keysets) == 2:
                assert keysets[0] == keysets[1], "slice cross-check failed"
            out = next(iter(results.values()))
            depths = sorted(set(D["depth"] for D in out))
            print(f"n={n+1} j={j}: lifted from sides {sorted(results)}: {len(out)} optimal "
                  f"3-term decompositions; depths {depths}; "
                  + ("chi = 3, e_min = %d" % min(depths) if out else "chi >= 4"), flush=True)
            if out:
                lists[(n + 1, j)] = out
                with open(f"{DATA}/r29_41_lift_n{n+1}_mod{j}.json", "w") as fh:
                    json.dump(out, fh)
