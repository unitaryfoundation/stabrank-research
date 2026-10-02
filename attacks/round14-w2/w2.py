"""Round 14: the w = 2 fold.  A w=2 unit on m qubits is (<TT| (x) I) s for a stabilizer state s on m+2 qubits;
nu_2(psi) = least number of w=2 units whose span contains psi = min chi(B), (<TT| (x) I) B ~ psi, and
        chi(T^(n+m-2)) <= nu_2(T^m) chi(T^n),   alpha <= log2 nu_2(T^m) / (m-2).
T (x) (w=1 unit) is a w=2 unit, so nu_2(T^m) <= nu(T^(m-1)) = 1, 2, 2, 3, 3, [5,6] for m = 2..7: the fold buys something
only where this is strict.  Targets that beat log2(3)/4: nu_2(T^5) <= 2, nu_2(T^6) <= 2, nu_2(T^7) <= 3, nu_2(T^8) <= 5.

Facts used.
 (a) unit test: if u = <TT|s then G = {Q : I (x) Q in Stab(s)} has dim >= m-2 and fixes u.  So u = C(|0^j> (x) phi) with phi on
     <= 2 qubits, and u is a w=2 unit iff phi is one (contract the |0^j> qubits).  The w=2 units on j <= 2 qubits are tabulated
     by contracting all stabilizer states on j+2 qubits.  Exact up to the rounding of the ray keys (5 decimals).
 (b) unit projection: for (Q, sigma) in G, Pi_{-sigma Q} kills u and maps every other w=2 unit to a w=2 unit or 0 (I (x) Pi maps
     stabilizer states to stabilizer states or 0 and commutes with the contraction).  Hence
        nu_2(A) <= k   ==>   {(Q,sigma) : nu_2(Pi_{-sigma Q} A) <= k-1} contains a signed abelian subgroup of dim >= m-2.
     `nec(A, m, k)` is this necessary condition, applied recursively down to the exact unit test.

usage (from stabrank/):  RANK_DATA_DIR=~/.cache/analytic_rank/rankdata uv run python ../attacks/round14-w2/w2.py MODE
   MODE = controls | small | t5 | t6 | t7 | pos   (pos: the chain must accept the known nu_2(T^5) <= 3 and nu_2(T^6) <= 3)
"""
import os, sys, time, itertools
os.environ.setdefault('RANK_DATA_DIR', os.path.expanduser('~/.cache/analytic_rank/rankdata'))
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round13-pairs'))
import pairlib as P
SC = P.SC; w = P.w; t0 = time.time()
MODE = sys.argv[1] if len(sys.argv) > 1 else 'controls'
bra = np.array([1, np.conj(w)]) / np.sqrt(2)                      # <T|


def contract_TT(s, m):
    """(<TT| (x) I_m) s for s on m+2 qubits (the two contracted qubits are the first = highest bits)."""
    return np.einsum('a,b,abx->x', bra, bra, s.reshape(2, 2, 2 ** m))


# ---- tables of w=2 units on j = 1, 2 qubits (j = 0: every nonzero scalar)
UT = {}
for j in (1, 2):
    S = np.load(SC + f'stab{j + 2}.npy'); keys = set()
    for s in S:
        u = contract_TT(s, j)
        if np.linalg.norm(u) > 1e-9: keys.add(P.key(u))
    UT[j] = keys
print(f'w=2 unit rays: {len(UT[1])} on 1 qubit, {len(UT[2])} on 2 qubits  ({time.time()-t0:.0f}s)', flush=True)

_PT = {}; _CL = {}
def PT(n):
    if n not in _PT: _PT[n] = P.PauliTables(n)
    return _PT[n]
def cliff(n, x, z):
    k = (n, x, z)
    if k not in _CL:
        if len(_CL) > 3000: _CL.clear()                          # keep the cache small (each entry is a 2^n x 2^n matrix)
        _CL[k] = P.clifford_to_Zlast(P.pauli_name(x, z, n))
    return _CL[k]
def project(A, n, x, z, eps):
    """eps-slice of A w.r.t. the Hermitian Pauli (x,z): an (n-1)-qubit vector (U-picture)."""
    U, sigma = cliff(n, x, z); a, b, beta = P.slices(A, n, U, eps, sigma); return a


def pauli_stabiliser(A, n):
    """signed Paulis (x,z,s) != I with s P A = A."""
    allv = PT(n).apply_all(A); nr = np.linalg.norm(A)
    dp = np.linalg.norm(allv - A[None, :], axis=1) < 1e-8 * nr; dm = np.linalg.norm(allv + A[None, :], axis=1) < 1e-8 * nr
    out = [(int(PT(n).x[i]), int(PT(n).z[i]), 1) for i in np.flatnonzero(dp) if (PT(n).x[i], PT(n).z[i]) != (0, 0)]
    out += [(int(PT(n).x[i]), int(PT(n).z[i]), -1) for i in np.flatnonzero(dm)]
    return out


def is_unit2(A, n):
    """exact test: A is 0 or a w=2 unit on n qubits."""
    if np.linalg.norm(A) < 1e-10: return True
    while True:
        if n == 0: return True
        St = pauli_stabiliser(A, n); dim = int(round(np.log2(len(St) + 1)))
        if dim < n - 2: return False
        if dim == 0: break                                        # n <= 2 and no stabiliser left
        x, z, s = St[0]; A = project(A, n, x, z, s); n -= 1       # A lies in the s-eigenspace of (x,z): lossless
    return P.key(A) in UT[n]


def signed_paulis(n):
    return [(x, z, s) for x in range(2 ** n) for z in range(2 ** n) if (x, z) != (0, 0) for s in (1, -1)]


def has_subgroup(cheap, dim):
    """does the set of signed Paulis contain a signed abelian subgroup of dimension >= dim?"""
    if dim <= 0: return True
    if len(cheap) < 2 ** dim - 1: return False
    return len(P.isotropic_subgroups(set(cheap), [dim])) > 0


def cheap_set(A, n, k, reps=None):
    """{(Q,sigma): nec(Pi_{-sigma Q} A, n-1, k-1)}; with reps = list of orbits, one test per orbit."""
    out = []
    if reps is None: reps = [[q] for q in signed_paulis(n)]
    for orb in reps:
        x, z, s = orb[0]
        if nec(project(A, n, x, z, -s), n - 1, k - 1): out += list(orb)
    return out


def nec(A, n, k):
    """necessary condition for nu_2(A) <= k (exact for k <= 1)."""
    if np.linalg.norm(A) < 1e-10: return True
    if k == 0: return False
    if k == 1: return is_unit2(A, n)
    if is_unit2(A, n): return True
    if n - 2 <= 0: return True
    return has_subgroup(cheap_set(A, n, k), n - 2)


def rand_stab(n, rng, depth=None):
    """random stabilizer state: random H / S / CNOT circuit on |0^n>."""
    v = np.zeros(2 ** n, complex); v[0] = 1
    for _ in range(depth or 12 * n):
        g = rng.integers(3); i = int(rng.integers(n)); M = None
        if g == 0: M = P.local_mat(P.H, i, n)
        elif g == 1: M = P.local_mat(P.S, i, n)
        else:
            j = int(rng.integers(n))
            if j == i: continue
            y = np.arange(2 ** n); c = (y >> (n - 1 - i)) & 1; v = v[y ^ (c << (n - 1 - j))]; continue
        v = M @ v
    return v


if MODE == 'controls':
    rng = np.random.default_rng(0); ok = True
    for m in (3, 4, 5):
        acc = tot = 0
        while tot < 40:
            u = contract_TT(rand_stab(m + 2, rng), m)
            if np.linalg.norm(u) < 1e-9: continue
            tot += 1; acc += is_unit2(u, m)
        print(f'm={m}: random w=2 units accepted {acc}/{tot}', flush=True); ok &= acc == tot
        rej = sum(not is_unit2(rng.normal(size=2 ** m) + 1j * rng.normal(size=2 ** m), m) for _ in range(10))
        # sums of two independent random units are generically not units
        rej2 = 0
        for _ in range(20):
            a = contract_TT(rand_stab(m + 2, rng), m); b = contract_TT(rand_stab(m + 2, rng), m)
            if np.linalg.norm(a) < 1e-9 or np.linalg.norm(b) < 1e-9: rej2 += 1; continue
            rej2 += not is_unit2(a / np.linalg.norm(a) + 0.7 * b / np.linalg.norm(b), m)
        print(f'm={m}: random vectors rejected {rej}/10, generic 2-unit sums rejected {rej2}/20', flush=True)
    # lemma control: a planted 2-unit vector on 4 qubits must pass nec(., 4, 2), and T (x) pair decompositions too
    for _ in range(5):
        a = contract_TT(rand_stab(6, rng), 4); b = contract_TT(rand_stab(6, rng), 4)
        if np.linalg.norm(a) < 1e-9 or np.linalg.norm(b) < 1e-9: continue
        r = nec(a / np.linalg.norm(a) + (0.3 + 0.8j) * b / np.linalg.norm(b), 4, 2); print(f'planted 2-unit vector on 4 qubits passes nec(k=2): {r}', flush=True); ok &= r
    print('CONTROLS', 'OK' if ok else 'FAILED', f'({time.time()-t0:.0f}s)')

if MODE == 'small':
    for m in (2, 3, 4):
        T = P.Tn(m); res = {k: nec(T, m, k) for k in (1, 2)}
        print(f'T^{m}: is w=2 unit: {res[1]};  nec(nu_2 <= 2): {res[2]}   [nu(T^{m-1}) = {[0, 1, 2, 2, 3, 3][m - 1]}]  ({time.time()-t0:.0f}s)', flush=True)

if MODE in ('t5', 't6', 't7'):
    m = int(MODE[1]); k = {5: 2, 6: 2, 7: 3}[m]; T = P.Tn(m)
    sym = P.TSymmetry(m); orbits = sym.pauli_orbits()
    print(f'T^{m}: target nu_2 <= {k} (exponent {np.log2(k)/(m-2):.3f}); {len(orbits)} classes of signed Paulis; need a cheap subgroup of dim {m-2} ({2**(m-2)-1} elements)', flush=True)
    cheap = []
    for orb in orbits:
        x, z, s = orb[0]; A = project(T, m, x, z, -s); t1 = time.time()
        r = nec(A, m - 1, k - 1)
        print(f'  class {"+" if s > 0 else "-"}{P.pauli_name(x, z, m)} (orbit {len(orb)}): nec(nu_2(A_Q) <= {k-1}) = {r}   [{time.time()-t1:.0f}s]', flush=True)
        if r: cheap += orb
    print(f'cheap set: {len(cheap)} signed Paulis', flush=True)
    r = has_subgroup(cheap, m - 2)
    print(f'RESULT: nu_2(T^{m}) <= {k} is {"NOT EXCLUDED (necessary condition holds)" if r else "FALSE"}   [{time.time()-t0:.0f}s]')

if MODE == 'pos':
    for m in (5, 6):
        T = P.Tn(m); sym = P.TSymmetry(m); orbits = sym.pauli_orbits(); cheap = []; names = []
        for orb in orbits:
            x, z, s = orb[0]
            if nec(project(T, m, x, z, -s), m - 1, 2): cheap += orb; names.append(('+' if s > 0 else '-') + P.pauli_name(x, z, m))
        r = has_subgroup(cheap, m - 2)
        print(f'POSITIVE CONTROL T^{m}, k=3: cheap classes {names} ({len(cheap)} signed Paulis); subgroup of dim {m-2} exists: {r}   [{time.time()-t0:.0f}s]', flush=True)
