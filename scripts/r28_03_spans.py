"""r28_03_spans.py -- round 28 route 03: exact chi, all rank-attaining spans and their
lattice depths for 0/1 targets on 3 (and selected 4) qubits.

For a target t with chi(t) = M every rank-attaining stabilizer span V (dim M, t in V,
spanned by stabilizer rays) is span(t, s_1, ..., s_{M-1}) with s_i rays of V, and some
ray of V covers any fixed support point x0 of t.  Spans are found by grouping all rays
by their exact image in Q(i)^N / span(t, s_1, ..., s_{M-2}).  Sigma(V) = rays with image
0 in Q(i)^N / V.  Exact Gaussian-integer arithmetic throughout (small integers in
complex128, verified by Python-int elimination).  Lattice quantities over the DVR
R = Z[i]_(1+i): a_max(V) = largest Smith exponent of the generator matrix of Sigma(V),
e_min(V,t) = length(L_S) - length(L_S + R t) (order of t in L_V / L_S(V)).

Usage: python3 scripts/r28_03_spans.py n3            (all AGL(3,2)-classes of 0/1 targets)
       python3 scripts/r28_03_spans.py n4 MAXM         (4 qubits, spans up to dim MAXM)
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, canon, exact_rank
from r26_04_amax import smith_exponents


def gint(z):
    return (int(round(z.real)), int(round(z.imag)))


def pivots(B):
    """B: k x N integer-complex array of independent rows.  Returns (P, D, adj) with P a
    list of k pivot columns, D = det B[:,P] (complex int), adj the exact adjugate (k x k)."""
    k, N = B.shape
    for P in itertools.combinations(range(N), k):
        Mx = B[:, P]
        D = exact_det(Mx)
        if D != 0:
            adj = exact_adjugate(Mx)
            return list(P), D, adj
    raise ValueError("rows dependent")


def exact_det(Mx):
    k = Mx.shape[0]
    tot = 0
    for perm in itertools.permutations(range(k)):
        sgn = 1
        for a in range(k):
            for b in range(a + 1, k):
                if perm[a] > perm[b]:
                    sgn = -sgn
        p = sgn
        for a in range(k):
            p *= complex(Mx[a, perm[a]])
        tot += p
    return complex(round(tot.real), round(tot.imag))


def exact_adjugate(Mx):
    k = Mx.shape[0]
    adj = np.zeros((k, k), complex)
    for i in range(k):
        for j in range(k):
            minor = np.delete(np.delete(Mx, i, 0), j, 1)
            c = exact_det(minor) if k > 1 else 1
            adj[j, i] = ((-1) ** (i + j)) * c
    return adj


def residual(S, B):
    """Canonical exact image of every row of S in Q(i)^N / rowspan(B) (zero row = in span)."""
    P, D, adj = pivots(B)
    coef = S[:, P] @ adj          # = D * (coordinates of projection)
    res = D * S - coef @ B
    return canon(res)


def hash_rows(W, seed=1):
    rng = np.random.default_rng(seed)
    r = rng.integers(1, 2 ** 62, size=W.shape[1], dtype=np.int64)
    with np.errstate(over='ignore'):
        return (W * r[None, :]).sum(axis=1)


def groups_of(K, min_size=2):
    """(groups, zero): groups = list of index lists of rays with equal nonzero canonical image
    and at least min_size members (exactly verified); zero = rays with image 0 (in the span).
    Vectorised: only multi-member hash classes are materialised."""
    nz = K.any(axis=1)
    zero = [int(i) for i in np.nonzero(~nz)[0]]
    idx = np.nonzero(nz)[0]
    h = hash_rows(K[idx])
    order = np.argsort(h, kind='stable')
    hs = h[order]
    brk = np.nonzero(np.diff(hs) != 0)[0] + 1
    starts = np.concatenate([[0], brk])
    ends = np.concatenate([brk, [len(hs)]])
    groups = []
    for g in np.nonzero(ends - starts >= min_size)[0]:
        mem = [int(idx[order[k]]) for k in range(starts[g], ends[g])]
        # exact verification (hash collisions split into exact sub-groups)
        while mem:
            base = K[mem[0]]
            same = [m for m in mem if (K[m] == base).all()]
            if len(same) >= min_size:
                groups.append(same)
            mem = [m for m in mem if m not in same]
    return groups, zero


def lattice_data(t, S, sigma):
    """(|Sigma|, a_max(V), e_min(V,t)) with exact Smith forms over R in point coordinates."""
    cols = [[gint(z) for z in S[i]] for i in sigma]
    ex = smith_exponents(cols)
    ext = smith_exponents(cols + [[gint(z) for z in t]])
    return len(sigma), max(ex), sum(ex) - sum(ext), ex


def spans(t, S, M, x0=None, s1_list=None, verbose=False):
    """All stabilizer-spanned V of dim M containing t (M <= 4), ASSUMING chi(t) = M (for M = 3, 4
    the search uses that span(t, s1) resp. span(t, s1, s2) contains no further ray).  Returns dict
    frozenset(Sigma indices) -> None.  s1 ranges over s1_list (default: rays covering x0)."""
    if x0 is None:
        x0 = int(np.nonzero(np.abs(t) > 0.5)[0][0])
    if s1_list is None:
        s1_list = [int(i) for i in np.nonzero(np.abs(S[:, x0]) > 0.5)[0]]
    found = {}
    rank_full = exact_rank  # alias

    def record(sig):
        sig = frozenset(sig)
        if sig in found:
            return
        if len(sig) < M:
            return
        rows = [S[i] for i in sorted(sig)]
        if rank_full(rows) == M and rank_full(rows + [t]) == M:
            found[sig] = None

    for cnt, i1 in enumerate(s1_list):
        s1 = S[i1]
        if exact_rank([t, s1]) < 2:
            continue
        K1 = residual(S, np.array([t, s1]))
        if M == 2:
            g1, z1 = groups_of(K1)
            record(z1)
            continue
        if M == 3:
            # chi(t) = 3 assumed: span(t, s1) contains no second ray, so V needs a group of >= 2
            g1, z1 = groups_of(K1)
            for mem in g1:
                record(z1 + mem)
            continue
        # M == 4, chi(t) = 4 assumed: span(t,s1,s2) contains no third ray, so V = span(t,s1,s2,s3)
        # needs >= 2 rays with equal nonzero image mod span(t,s1,s2); s2 over all rays not in span(t,s1)
        g1, z1 = groups_of(K1, min_size=1)
        for mem in g1:
            i2 = mem[0]
            B2 = np.array([t, s1, S[i2]])
            K2 = residual(S, B2)
            g2, z2 = groups_of(K2)
            for mem2 in g2:
                record(z2 + mem2)
        if verbose and cnt % 50 == 0:
            print("   s1", cnt, "/", len(s1_list), "spans so far", len(found), flush=True)
    return found


def chi_and_spans(t, S, maxM=4, verbose=False):
    """Returns (chi, spans dict) with chi the least M <= maxM admitting a span, or (None, {})."""
    if exact_rank([t]) == 0:
        return 0, {}
    for i in range(len(S)):
        if exact_rank([t, S[i]]) == 1:
            return 1, {frozenset([i]): None}
    for M in range(2, maxM + 1):
        sp = spans(t, S, M, verbose=verbose)
        if sp:
            return M, sp
    return None, {}


# ------------------------------------------------------------------ AGL orbits on subsets
def agl_generators(n):
    gens = []
    for j in range(n):           # translations
        gens.append([x ^ (1 << j) for x in range(2 ** n)])
    for a in range(n):           # transvections x_a += x_b
        for b in range(n):
            if a != b:
                gens.append([x ^ (((x >> b) & 1) << a) for x in range(2 ** n)])
    return gens


def subset_orbit_reps(n):
    N = 2 ** n
    gens = agl_generators(n)
    seen = np.zeros(2 ** N, bool)
    reps = []
    for S0 in range(2 ** N):
        if seen[S0]:
            continue
        reps.append(S0)
        stack = [S0]
        seen[S0] = True
        while stack:
            T = stack.pop()
            pts = [x for x in range(N) if (T >> x) & 1]
            for g in gens:
                U = 0
                for x in pts:
                    U |= 1 << g[x]
                if not seen[U]:
                    seen[U] = True
                    stack.append(U)
    return reps


def target_of(mask, n):
    t = np.zeros(2 ** n, complex)
    for x in range(2 ** n):
        if (mask >> x) & 1:
            t[x] = 1
    return t


if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'n3':
        n = 3
        S = enum_stab(3)
        print("rays:", len(S), flush=True)
        reps = subset_orbit_reps(3)
        print("AGL(3,2)-classes of subsets:", len(reps), flush=True)
        for mask in reps:
            t = target_of(mask, 3)
            pts = [x for x in range(8) if (mask >> x) & 1]
            if len(pts) == 0:
                continue
            chi, sp = chi_and_spans(t, S, maxM=4)
            if chi is None:
                print("S=%s |S|=%d chi>=5 (no span of dim<=4)" % (pts, len(pts)), flush=True)
                continue
            if chi <= 1:
                print("S=%s |S|=%d chi=%d (stabilizer state)" % (pts, len(pts), chi), flush=True)
                continue
            data = [lattice_data(t, S, sorted(sig)) for sig in sp]
            emins = [d[2] for d in data]
            amaxs = [d[1] for d in data]
            nsig = sorted(d[0] for d in data)
            print("S=%s |S|=%d chi=%d spans=%d e_min(t)=%d max_V e=%d a_max in %s |Sigma| in %s"
                  % (pts, len(pts), chi, len(sp), min(emins), max(emins),
                     sorted(set(amaxs)), sorted(set(nsig))), flush=True)
            # detail: distribution of (|Sigma|, a_max, e)
            from collections import Counter
            print("   (|Sigma|,a_max,e):", sorted(Counter((d[0], d[1], d[2]) for d in data).items()),
                  "time %.0fs" % (time.time() - t0), flush=True)
    print("done, time %.0fs" % (time.time() - t0))
