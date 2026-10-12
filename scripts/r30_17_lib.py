#!/usr/bin/env python3
"""Round 30 route 17: exact 2-covers by flats.  Library: GF(2^e), flats of F_2^n as bitmasks,
F2 degree (Moebius), flat test, exact flat partition number pi(U), rho_2 <= R by SAT (route 06's
encoder, scripts/r30_06_sat.py, on an arbitrary 0/1 target, kissat), exactness checks."""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MOD = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011,
       8: 0x11D, 9: (1 << 9) | 0b10001, 11: (1 << 11) | 0b101, 13: (1 << 13) | 0b11011}


def gmul(a, b, e):
    r, m = 0, MOD[e]
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> e:
            a ^= m
    return r


def gpow(a, k, e):
    r = 1
    k %= (1 << e) - 1
    while k:
        if k & 1:
            r = gmul(r, a, e)
        a = gmul(a, a, e)
        k >>= 1
    return r if a or k else r


def ginv(a, e):
    return gpow(a, (1 << e) - 2, e)


def subspaces(n, k):
    """all k-dim subspaces of F_2^n as lists of RREF basis rows (ints)."""
    out = []

    def rec(rows, piv, start):
        if len(rows) == k:
            out.append(list(rows))
            return
        for p in range(start, n):
            free = [c for c in range(p) if c not in piv]
            for bits in range(1 << len(free)):
                v = 1 << p
                for i, c in enumerate(free):
                    if (bits >> i) & 1:
                        v |= 1 << c
                if any((v >> q) & 1 for q in piv):
                    continue
                rows2 = [r ^ (1 << p) if (r >> p) & 1 else r for r in rows]
                rec(rows2 + [v], piv + [p], p + 1)
    rec([], [], 0)
    return out


def span(rows):
    S = [0]
    for r in rows:
        S = S + [s ^ r for s in S]
    return S


def all_flats(n, maxdim=None):
    """dict dim -> list of bitmasks of all flats of F_2^n (n <= 6)."""
    N, out = 1 << n, {}
    for k in range(n + 1 if maxdim is None else maxdim + 1):
        seen = set()
        for rows in subspaces(n, k):
            sp = span(rows)
            for a in range(N):
                m = 0
                for s in sp:
                    m |= 1 << (a ^ s)
                seen.add(m)
        out[k] = sorted(seen)
    return out


def pts(mask):
    out, x = [], 0
    while mask:
        if mask & 1:
            out.append(x)
        mask >>= 1
        x += 1
    return out


def is_flat_mask(mask):
    P = pts(mask)
    if not P or len(P) & (len(P) - 1):
        return False
    S, x0 = set(P), P[0]
    return all((a ^ b ^ x0) in S for a in P for b in P)


def f2_degree(vals, n):
    """F2 degree of the function x -> vals[x] (list of 0/1), Moebius transform."""
    a = list(vals)
    for i in range(n):
        for x in range(1 << n):
            if (x >> i) & 1:
                a[x] ^= a[x ^ (1 << i)]
    return max((bin(x).count("1") for x in range(1 << n) if a[x]), default=-1)


def partition_number(U, flats_by_dim, limit=None, nodes=2_000_000):
    """least number of disjoint flats with union U (DFS, lowest point first, branch and bound);
    returns (value, exact?) -- exact False if the node budget ran out."""
    fl = sorted((m for d in flats_by_dim for m in flats_by_dim[d]), key=lambda m: -bin(m).count("1"))
    best = [bin(U).count("1") if limit is None else limit]
    cnt = [0]
    by_low = {}
    for m in fl:
        by_low.setdefault((m & -m).bit_length() - 1, []).append(m)
    big = max(bin(m).count("1") for m in fl if m & U == m) if U else 1

    def rec(rest, k):
        cnt[0] += 1
        if cnt[0] > nodes:
            return
        if rest == 0:
            best[0] = min(best[0], k)
            return
        if k + -(-bin(rest).count("1") // big) >= best[0]:
            return
        x = (rest & -rest).bit_length() - 1
        for m in fl:
            if (m >> x) & 1 and m & rest == m:
                rec(rest & ~m, k + 1)
    rec(U, 0)
    return best[0], cnt[0] <= nodes


def rho2_le(n, mask, R, timeout=600):
    """is the F2 flat rank of 1_mask at most R?  Route 06's encoder (r30_06_sat.encode) with
    target mask, R flats (flat 0 used and through the least support point, the rest optional and
    lex ordered).  Returns ('SAT', flats) verified, ('UNSAT', None) or ('TIMEOUT', None)."""
    import r30_06_sat as S
    import r30_06_lib as F
    if mask == 0:
        return "SAT", []
    tgt = [(mask >> x) & 1 for x in range(1 << n)]
    x1 = (mask & -mask).bit_length() - 1
    C, inn = S.encode(n, tgt, R, 0, x1)
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    C.dump(path)
    try:
        out = subprocess.run(F.SOLVER + [path], capture_output=True, text=True,
                             timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        os.remove(path)
        return "TIMEOUT", None
    os.remove(path)
    if "s UNSATISFIABLE" in out:
        return "UNSAT", None
    assert "s SATISFIABLE" in out
    model = set()
    for line in out.splitlines():
        if line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    fl = [[x for x in range(1 << n) if inn[j][x] in model] for j in range(R)]
    fl = [G for G in fl if G]
    acc = 0
    for G in fl:
        m = sum(1 << x for x in G)
        assert is_flat_mask(m)
        acc ^= m
    assert acc == mask, "decoded solution fails"
    return "SAT", fl


def rho2_exact(n, mask, hi, timeout=600):
    """least R <= hi with rho_2 <= R, or (None, status) if undecided."""
    for R in range(1, hi + 1):
        st, fl = rho2_le(n, mask, R, timeout)
        if st == "SAT":
            return R, "exact"
        if st == "TIMEOUT":
            return None, "timeout at R=%d" % R
    return None, "> %d" % hi


def check_exact_cover(pieces):
    """pieces: list of bitmasks; returns U if every point is in 0 or 2 pieces, else None."""
    c1 = c2 = c3 = 0
    for m in pieces:
        c1, c2, c3 = ((c1 & ~m) | (m & ~c1 & ~c2 & ~c3), (c2 & ~m) | (c1 & m), c3 | (c2 & m))
    return c2 if (c1 == 0 and c3 == 0) else None
