#!/usr/bin/env python3
"""Base lists for the one-up lift at the rotated four-qubit slice phi4 of g_2 (x) g_4.

Input: the chain record of test_phi4 (entry with verdict "phi4 rank 5"). The rotated
phi4 is sliced along qubit 0 into A = phi3 (rank 4) and B = the other slice.

Output (JSON): A, B, the complete list of optimal (four-term) decompositions of A, and
the complete list of independent five-term decompositions of A with all coefficients
nonzero (the one-up case B1). Every decomposition is confirmed by an exact solve over
Q(i); candidates come from exact residue arithmetic (Gaussian integers), with parallel
residues detected through a canonical form that is exact for parallel rows (numerators
and denominators below 2^43, IEEE division correctly rounded) and every candidate
re-checked exactly.

Completeness of the five-term enumeration: for an independent five-set {a<b<c<d<e}
with A in its span and all five coefficients nonzero, the residues of d and e modulo
span(A, a, b, c) are nonzero and parallel, and modulo span(a, b, c) they are nonzero
and not parallel; conversely such a pair with the exact solve confirming nonzero
coefficients is such a set. Sets with a zero coefficient (an optimal four-subset plus a
state) are rejected by the solve; dependent five-sets are rejected by the second test.
"""
import json
import sys
import time
import hashlib

import numpy as np

SCRATCH = "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank-research/0f34af33-b60b-4c56-93eb-86965d09b070/scratchpad"
sys.path.insert(0, SCRATCH)
import scan_g24_chain as sc  # noqa: E402
import test_phi4 as tp  # noqa: E402

CHAIN_FILE = sys.argv[1] if len(sys.argv) > 1 else f"{SCRATCH}/test_phi4_seed11.json"
TRY = int(sys.argv[2]) if len(sys.argv) > 2 else 2
PROCS = int(sys.argv[3]) if len(sys.argv) > 3 else 4
OUT = f"{SCRATCH}/alldec5_try{TRY}.json"

_rng = np.random.default_rng(4242)
FH1 = _rng.integers(-(1 << 62), 1 << 62, size=8, dtype=np.int64)
FH2 = _rng.integers(-(1 << 62), 1 << 62, size=8, dtype=np.int64)


def fcanon(R):
    """Float canonical form of Gaussian-integer rows (|entries| <= 2^21): row times the
    conjugate of its leading entry, divided by the squared modulus of that entry.
    Parallel rows give identical float rows. Returns (hash, has_nonzero, cre, cim)."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    if max(np.abs(re).max(initial=0), np.abs(im).max(initial=0)) >= (1 << 21):
        gg = np.gcd.reduce(np.concatenate([np.abs(re), np.abs(im)], axis=1), axis=1)
        gg[gg == 0] = 1
        re = re // gg[:, None]
        im = im // gg[:, None]
    assert np.abs(re).max(initial=0) < (1 << 25) and np.abs(im).max(initial=0) < (1 << 25)
    nz = (re != 0) | (im != 0)
    has = nz.any(axis=1)
    lead = np.argmax(nz, axis=1)
    rows = np.arange(len(R))
    lr = re[rows, lead]
    li = im[rows, lead]
    r2 = (re * lr[:, None] + im * li[:, None]).astype(np.float64)
    i2 = (im * lr[:, None] - re * li[:, None]).astype(np.float64)
    d = (lr * lr + li * li).astype(np.float64)
    d[d == 0] = 1.0
    cre = r2 / d[:, None]
    cim = i2 / d[:, None]
    xr = cre.view(np.int64)
    xi = cim.view(np.int64)
    xr = xr ^ (xr >> 31)
    xi = xi ^ (xi >> 31)
    h = xr @ (FH1 | 1) + xi @ (FH2 | 1)
    return h, has, cre, cim


def chain_vectors(rec):
    """Rebuild phi4, the rotated frame, and its two slices A (phi3) and B."""
    phi4 = np.array(rec["phi4_re"], dtype=complex) + 1j * np.array(rec["phi4_im"])
    w = phi4
    for gt in rec["g4"]:
        w = sc.apply_gate(w, tuple(gt), 4)
    b = rec["b4"]
    A = sc.slice_at(w, 0, 4, b)
    B = sc.slice_at(w, 0, 4, 1 - b)
    c = sc.content(np.concatenate([A, B]))
    return phi4, w / c, A / c, B / c


_G = {}


def _worker5(s1):
    D, Rv, has1, N = _G["D"], _G["Rv"], _G["has1"], _G["N"]
    if not has1[s1]:
        return [], 0
    later = np.arange(s1 + 1, N)
    R2 = sc.content_rows(sc.residues(Rv, s1))[later]
    R20 = sc.content_rows(sc.residues(D, s1))[later]
    _, has2, _, _ = fcanon(R2)
    _, has20, _, _ = fcanon(R20)
    idx2 = np.flatnonzero(has2 & has20)
    cands = []
    work = 0
    for i in idx2:
        tail = np.arange(i + 1, len(later))
        if len(tail) < 3:
            continue
        R3 = sc.content_rows(sc.residues(R2, i))[tail]
        R30 = sc.content_rows(sc.residues(R20, i))[tail]
        _, has3, _, _ = fcanon(R3)
        _, has30, _, _ = fcanon(R30)
        idx3 = np.flatnonzero(has3 & has30)
        L = len(tail)
        jj = np.arange(L)[None, :]
        CH = 128
        for c0 in range(0, len(idx3), CH):
            sub = idx3[c0:c0 + CH]
            P = R3[sub]
            pnz = (np.rint(P.real) != 0) | (np.rint(P.imag) != 0)
            q = np.argmax(pnz, axis=1)
            lead = P[np.arange(len(P)), q]
            C = R3[:, q].T
            R4 = lead[:, None, None] * R3[None, :, :] - C[:, :, None] * P[:, None, :]
            m = len(sub)
            h4, has4, cre4, cim4 = fcanon(sc.content_rows(R4.reshape(m * L, 8)))
            del R4
            P0 = R30[sub]
            p0nz = (np.rint(P0.real) != 0) | (np.rint(P0.imag) != 0)
            q0 = np.argmax(p0nz, axis=1)
            lead0 = P0[np.arange(len(P0)), q0]
            C0 = R30[:, q0].T
            R40 = lead0[:, None, None] * R30[None, :, :] - C0[:, :, None] * P0[:, None, :]
            _, has40, cre40, cim40 = fcanon(sc.content_rows(R40.reshape(m * L, 8)))
            del R40
            work += m * L
            h4 = h4.reshape(m, L)
            has4 = has4.reshape(m, L)
            has40 = has40.reshape(m, L)
            cre4 = cre4.reshape(m, L, 8)
            cim4 = cim4.reshape(m, L, 8)
            cre40 = cre40.reshape(m, L, 8)
            cim40 = cim40.reshape(m, L, 8)
            valid = has4 & (jj > sub[:, None])
            sentinel = np.iinfo(np.int64).min + np.arange(m, dtype=np.int64)[:, None]
            hv = np.where(valid, h4, sentinel)
            hs = np.sort(hv, axis=1)
            dups = (hs[:, 1:] == hs[:, :-1]) & (hs[:, 1:] != sentinel)
            for r in np.flatnonzero(dups.any(axis=1)):
                vals = np.unique(hs[r][np.flatnonzero(dups[r])])
                for val in vals:
                    js = [int(x) for x in np.flatnonzero((hv[r] == val) & valid[r])]
                    for a in range(len(js)):
                        for b2 in range(a + 1, len(js)):
                            ja, jb = js[a], js[b2]
                            if not (np.array_equal(cre4[r, ja], cre4[r, jb]) and np.array_equal(cim4[r, ja], cim4[r, jb])):
                                continue
                            if not (has40[r, ja] and has40[r, jb]):
                                continue
                            if np.array_equal(cre40[r, ja], cre40[r, jb]) and np.array_equal(cim40[r, ja], cim40[r, jb]):
                                continue
                            cands.append((int(s1), int(later[i]), int(later[tail[sub[r]]]),
                                          int(later[tail[ja]]), int(later[tail[jb]])))
    return cands, work


def alldec5(A, D, procs):
    import multiprocessing as mp
    N = len(D)
    Rv = sc.content_rows(sc.residues(np.vstack([A[None, :], D]), 0)[1:])
    _, has1, _, _ = fcanon(Rv)
    _G.update(D=D, Rv=Rv, has1=has1, N=N)
    decs = []
    ncand = 0
    nzero = 0
    work = 0
    t0 = time.time()
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for k, (cands, w) in enumerate(pool.imap(_worker5, range(N), chunksize=2)):
            work += w
            for q in cands:
                ncand += 1
                sol = tp.solve_exact([D[a] for a in q], A)
                if sol is None:
                    continue
                if any(sc.qi_zero(c) for c in sol):
                    nzero += 1
                    continue
                decs.append((q, sol))
            if k % 60 == 0:
                print(f"   s1 {k}/{N}: {len(decs)} five-term decompositions, {ncand} candidates, "
                      f"{nzero} with a zero coefficient, {work/1e9:.2f}e9 residue rows ({time.time()-t0:.0f}s)", flush=True)
    return decs, dict(candidates=ncand, zero_coefficient=nzero, residue_rows=work, secs=round(time.time() - t0, 1))


def qi_str(c):
    return [str(c[0]), str(c[1])]


def main():
    recs = json.load(open(CHAIN_FILE))
    rec = next(r for r in recs if r["try"] == TRY and r["verdict"] == "phi4 rank 5")
    D = sc.stabilizer_dictionary(3)
    phi4, rot4, A, B = chain_vectors(rec)
    print(f"try {TRY}: A (phi3) = {np.rint(A.real).astype(int).tolist()} + i {np.rint(A.imag).astype(int).tolist()}", flush=True)
    print(f"        B        = {np.rint(B.real).astype(int).tolist()} + i {np.rint(B.imag).astype(int).tolist()}", flush=True)
    t0 = time.time()
    opt4, c4 = tp.all_opt4(A, D, procs=PROCS)
    assert opt4 is not None
    print(f"optimal four-term decompositions of A: {len(opt4)} ({time.time()-t0:.0f}s)", flush=True)
    assert len(opt4) == rec["n_opt4_phi3"]
    decs5, stats = alldec5(A, D, PROCS)
    print(f"independent five-term decompositions of A with nonzero coefficients: {len(decs5)}; {stats}", flush=True)
    # controls: every recorded set re-verified; distinct sets
    keys = set()
    for q, sol in decs5:
        assert len(set(q)) == 5
        keys.add(q)
        s = sum(complex(float(c[0]), float(c[1])) * D[a] for c, a in zip(sol, q))
        assert np.allclose(s, A)
    assert len(keys) == len(decs5)
    out = {"chain_file": CHAIN_FILE, "try": TRY, "phi4_re": rec["phi4_re"], "phi4_im": rec["phi4_im"],
           "g4": rec["g4"], "b4": rec["b4"],
           "A_re": np.rint(A.real).astype(int).tolist(), "A_im": np.rint(A.imag).astype(int).tolist(),
           "B_re": np.rint(B.real).astype(int).tolist(), "B_im": np.rint(B.imag).astype(int).tolist(),
           "opt4": [{"idx": list(q), "coef": [qi_str(c) for c in sol]} for q, sol in opt4],
           "dec5": [{"idx": list(q), "coef": [qi_str(c) for c in sol]} for q, sol in decs5],
           "stats5": stats}
    blob = json.dumps(out, sort_keys=True).encode()
    out["sha256"] = hashlib.sha256(blob).hexdigest()
    with open(OUT, "w") as fh:
        json.dump(out, fh)
    print(f"wrote {OUT} sha256 {out['sha256'][:16]}", flush=True)


if __name__ == "__main__":
    main()
