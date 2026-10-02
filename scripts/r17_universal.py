"""R17: the universal-phi theorem.  All checks are tiny (dim <= 16).

Part A  the residual case at k=2 (which (phi,P) resist the two-qubit device).
Part B  k=3 and k=4: symmetric-part obstruction, exact root sets.
Part C  the new Lagrangian L_GHZ and the full step, verified at n=4 and n=6.
"""
import itertools, numpy as np

np.set_printoptions(precision=4, suppress=True)
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.array([[1, 0], [0, 1j]], dtype=complex)
PAULI = {0: I2, 1: X, 2: Y, 3: Z}


def canon(v):
    """canonical representative of a ray (unit norm, first big entry real>0)"""
    v = np.asarray(v, dtype=complex)
    n = np.linalg.norm(v)
    if n < 1e-12:
        return None
    v = v / n
    k = int(np.argmax(np.abs(v) > 1e-9))
    v = v * np.exp(-1j * np.angle(v[k]))
    return np.round(v, 9) + 0.0


def key(v):
    return tuple(np.round(v, 6).astype(complex).tolist())


def cliffords1():
    """the 24 single-qubit Cliffords mod phase, as matrices"""
    seen, out = {}, []
    frontier = [np.eye(2, dtype=complex)]
    seen[key(canon(np.eye(2).ravel()))] = True
    out.append(np.eye(2, dtype=complex))
    while frontier:
        new = []
        for M in frontier:
            for g in (H, S):
                N = g @ M
                k = key(canon(N.ravel()))
                if k not in seen:
                    seen[k] = True
                    out.append(N)
                    new.append(N)
        frontier = new
    return out


def stab_states(k):
    """all k-qubit stabilizer states as canonical unit rays (BFS under H,S,CNOT)"""
    d = 2 ** k
    start = np.zeros(d, dtype=complex)
    start[0] = 1.0
    gates = []
    for q in range(k):
        for g in (H, S):
            M = np.array([[1.0 + 0j]])
            for r in range(k):
                M = np.kron(M, g if r == q else I2)
            gates.append(M)
    for a in range(k):
        for b in range(k):
            if a == b:
                continue
            M = np.zeros((d, d), dtype=complex)
            for x in range(d):
                xa = (x >> (k - 1 - a)) & 1
                y = x ^ (xa << (k - 1 - b))
                M[y, x] = 1
            gates.append(M)
    seen = {key(canon(start)): canon(start)}
    frontier = [canon(start)]
    while frontier:
        new = []
        for v in frontier:
            for g in gates:
                w = canon(g @ v)
                kk = key(w)
                if kk not in seen:
                    seen[kk] = w
                    new.append(w)
        frontier = new
    return list(seen.values())


def phi_of(c):
    v = np.array([1.0, c], dtype=complex)
    return v / np.linalg.norm(v)


def tensor(vs):
    out = np.array([1.0 + 0j])
    for v in vs:
        out = np.kron(out, v)
    return out


STAB1 = [np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex),
         np.array([1, 1], dtype=complex) / np.sqrt(2),
         np.array([1, -1], dtype=complex) / np.sqrt(2),
         np.array([1, 1j], dtype=complex) / np.sqrt(2),
         np.array([1, -1j], dtype=complex) / np.sqrt(2)]


def is_stab1(v):
    return any(abs(abs(np.vdot(s, v)) - 1) < 1e-9 for s in STAB1)


# ---------------------------------------------------------------- Part A
def partA(S2):
    print("=" * 70)
    print("PART A: the k=2 device on the uniform case, exhaustive over 60 states")
    G = cliffords1()
    cs = []
    rng = np.random.default_rng(0)
    # a fine grid on the Bloch sphere + random + the special states
    for th in np.linspace(0.05, np.pi - 0.05, 25):
        for ph in np.linspace(0, 2 * np.pi, 25, endpoint=False):
            cs.append(np.tan(th / 2) * np.exp(1j * ph))
    cs += [np.exp(1j * np.pi / 4), 1 / np.sqrt(2) * (1 + 1j) * 0 + (1 + 1j) / np.sqrt(2)]
    # T-type (vertex) state: +1 eigenvector of (X+Y+Z)/sqrt3
    w, V = np.linalg.eigh((X + Y + Z) / np.sqrt(3))
    vtop = V[:, np.argmax(w)]
    cs.append(vtop[1] / vtop[0])
    cs += list(rng.normal(size=20) + 1j * rng.normal(size=20))
    good_uniform, bad_uniform = [], []
    for c in cs:
        phi = phi_of(c)
        if is_stab1(phi):
            continue
        for P, nm in ((X, "X"), (Y, "Y")):
            psi = P @ phi
            ok = False
            for lam in S2:
                a = np.vdot(lam, tensor([phi, phi]))
                b = np.vdot(lam, tensor([psi, psi]))
                if abs(a) < 1e-9 and abs(b) > 1e-7:
                    ok = True
                    break
            (good_uniform if ok else bad_uniform).append((c, nm))
    print(f"  tested {len(cs)} values of c, uniform P in {{X,Y}}")
    print(f"  separable (device works): {len(good_uniform)}   not separable: {len(bad_uniform)}")
    if good_uniform:
        print("  the c for which it works:")
        for c, nm in good_uniform:
            phi = phi_of(c)
            bl = np.array([np.real(np.vdot(phi, M @ phi)) for M in (X, Y, Z)])
            print(f"    c={c:.5f} P={nm} Bloch={np.round(bl,4)} |H_phi|="
                  f"{sum(1 for g in G if abs(abs(np.vdot(g@phi,phi))-1)<1e-9)}")
    # and the non-uniform case: check Corollary 11.3(i) on random pairs P1 != P2
    bad = 0
    for c in cs[:80]:
        phi = phi_of(c)
        if is_stab1(phi):
            continue
        for i1, i2 in itertools.permutations(range(4), 2):
            P1, P2 = PAULI[i1], PAULI[i2]
            u, v = P1 @ phi, P2 @ phi
            ok = any(abs(np.vdot(l, tensor([phi, phi]))) < 1e-9 and
                     abs(np.vdot(l, tensor([u, v]))) > 1e-7 for l in S2)
            if not ok:
                bad += 1
    print(f"  non-uniform (P1 != P2) pairs with NO separating lambda: {bad} (expect 0)")


# ---------------------------------------------------------------- Part B
def partB(k, Sk):
    print("=" * 70)
    print(f"PART B: k={k}: symmetric part and the exact set of solvable c")
    d = 2 ** k
    wts = np.array([bin(x).count("1") for x in range(d)])
    polys = set()
    nzero = 0
    for lam in Sk:
        A = np.array([np.conj(lam)[wts == j].sum() for j in range(k + 1)])
        if np.max(np.abs(A)) < 1e-9:
            nzero += 1
            continue
        A = A / A[np.argmax(np.abs(A) > 1e-9)]
        polys.add(tuple(np.round(A, 6)))
    print(f"  {len(Sk)} stabilizer states; {nzero} have zero symmetric part "
          f"(=> annihilate every symmetric product state);")
    print(f"  {len(polys)} distinct normalised coefficient vectors (A_0..A_k).")
    roots = []
    for A in polys:
        A = np.array(A, dtype=complex)
        co = A[::-1]                     # numpy wants highest degree first
        co = np.trim_zeros(co, 'f')
        if len(co) < 2:
            continue
        for r in np.roots(co):
            roots.append(r)
    roots = [r for r in roots if abs(r) > 1e-9]
    uniq = []
    for r in roots:
        if not any(abs(r - s) < 1e-6 for s in uniq):
            uniq.append(r)
    print(f"  union of root sets: {len(uniq)} distinct nonzero c.")
    # of these, which really give a separating lambda (second term survives)?
    L = np.conj(np.array(Sk))                      # (N, 2^k)
    solvable = []
    for c in uniq:
        phi = phi_of(c)
        if is_stab1(phi):
            continue
        a = L @ tensor([phi] * k)
        for P, nm in ((X, "X"), (Y, "Y")):
            b = L @ tensor([P @ phi] * k)
            if np.any((np.abs(a) < 1e-9) & (np.abs(b) > 1e-7)):
                solvable.append((c, nm))
    print(f"  non-stabilizer c for which the k={k} device separates a uniform Q: "
          f"{len(solvable)} (out of {len(uniq)} candidate roots, both P)")
    mods = sorted(set(np.round(abs(c), 5) for c, nm in solvable))
    print(f"    |c| values that occur ({len(mods)}): {mods[:25]}")


# ---------------------------------------------------------------- Part C
def weyl(a, b, n):
    """W_(a,b) = i^{a.b} X^a Z^b as a 2^n x 2^n matrix"""
    M = np.array([[1.0 + 0j]])
    for p in range(n):
        Mp = np.linalg.matrix_power(X, a[p]) @ np.linalg.matrix_power(Z, b[p])
        M = np.kron(M, Mp)
    return (1j) ** (int(np.dot(a, b))) * M


def partC(n, S2, ctest):
    print("=" * 70)
    print(f"PART C: n={n}, c={ctest:.5f}: the Lagrangian L_GHZ and the full step")
    phi = phi_of(ctest)
    assert not is_stab1(phi)
    d = 2 ** n
    psi = tensor([phi] * n)
    # L_0 = {(a,b): a in {0,1^n}, |b| even}
    def inL0(a, b):
        return (np.all(a == 0) or np.all(a == 1)) and (int(b.sum()) % 2 == 0)
    # check it is a Lagrangian: 2^n elements, pairwise commuting
    elts = [(a, b) for a in (np.zeros(n, int), np.ones(n, int))
            for b in itertools.product([0, 1], repeat=n) if sum(b) % 2 == 0]
    elts = [(a, np.array(b)) for a, b in elts]
    print(f"  |L_0| = {len(elts)} (expect {d})")
    bad = 0
    for (a1, b1), (a2, b2) in itertools.combinations(elts, 2):
        if (int(np.dot(a1, b2)) + int(np.dot(a2, b1))) % 2:
            bad += 1
    print(f"  non-commuting pairs inside L_0: {bad} (expect 0)")
    # the GHZ eigenbasis and the support of phi^{otimes n}
    basis = []
    for x in range(2 ** (n - 1)):
        xb = x
        xbar = (2 ** n - 1) ^ xb
        for eps in (+1, -1):
            v = np.zeros(d, dtype=complex)
            v[xb] += 1
            v[xbar] += eps
            basis.append(v / np.linalg.norm(v))
    supp = sum(1 for v in basis if abs(np.vdot(v, psi)) > 1e-10)
    print(f"  |supp_{{L_0}} phi^{{otimes n}}| = {supp}  (bound 2^{{n-1}} = {2**(n-1)})")
    # every q outside L_0 : check the step
    fails = []
    checked = 0
    for a in itertools.product([0, 1], repeat=n):
        for b in itertools.product([0, 1], repeat=n):
            a, b = np.array(a), np.array(b)
            if inL0(a, b):
                continue
            Q = weyl(a, b, n)
            for eps in (+1, -1):
                checked += 1
                proj = 0.5 * (psi + eps * (Q @ psi))
                # normal form check (Lemma 11.2)
                mu = eps * (1j) ** int(np.dot(a, b))
                Pp = [np.linalg.matrix_power(X, a[p]) @ np.linalg.matrix_power(Z, b[p])
                      for p in range(n)]
                nf = 0.5 * (psi + mu * tensor([Pp[p] @ phi for p in range(n)]))
                assert np.max(np.abs(proj - nf)) < 1e-9, "normal form fails"
                # look for a cost-free 2-qubit contraction
                ok = False
                for (p, q) in itertools.combinations(range(n), 2):
                    for lam in S2:
                        c1 = np.vdot(lam, tensor([phi, phi]))
                        c2 = np.vdot(lam, tensor([Pp[p] @ phi, Pp[q] @ phi]))
                        if abs(c1) < 1e-9 and abs(c2) > 1e-7:
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    fails.append((tuple(a), tuple(b), eps))
    print(f"  checked {checked} (q,eps) with q outside L_0; failures: {len(fails)}")
    if fails:
        for f in fails[:10]:
            print("    FAIL", f)
    # explicit end-to-end check of the contracted state for one q
    a = np.array([1] + [0] * (n - 1))
    b = np.zeros(n, int)
    Q = weyl(a, b, n)
    proj = 0.5 * (psi + Q @ psi)
    Pp = [np.linalg.matrix_power(X, a[p]) @ np.linalg.matrix_power(Z, b[p]) for p in range(n)]
    for lam in S2:
        c1 = np.vdot(lam, tensor([phi, phi]))
        c2 = np.vdot(lam, tensor([Pp[0] @ phi, Pp[1] @ phi]))
        if abs(c1) < 1e-9 and abs(c2) > 1e-7:
            T = proj.reshape(4, -1)
            out = np.conj(lam) @ T
            target = tensor([Pp[r] @ phi for r in range(2, n)])
            rat = out / target
            assert np.max(np.abs(rat - rat[0])) < 1e-8, "not proportional"
            print(f"  end-to-end: Lambda_lambda Pi phi^n = ({rat[0]:.5f}) * "
                  f"(Clifford image of phi^{{n-2}}), nonzero: {abs(rat[0])>1e-9}")
            break


# ---------------------------------------------------------------- Part D
def partD(n, S2, ctest):
    """fully independent: real projector, real contraction, for EVERY q outside L_0"""
    print("=" * 70)
    print(f"PART D: n={n}, c={ctest:.5f}: end-to-end contraction for every q outside L_0")
    phi = phi_of(ctest)
    d = 2 ** n
    psi = tensor([phi] * n)
    # verify the GHZ basis really is a joint eigenbasis of L_0
    basis = []
    for x in range(2 ** (n - 1)):
        for eps in (+1, -1):
            v = np.zeros(d, dtype=complex)
            v[x] += 1
            v[(d - 1) ^ x] += eps
            basis.append(v / np.linalg.norm(v))
    worst = 0.0
    for a in (np.zeros(n, int), np.ones(n, int)):
        for b in itertools.product([0, 1], repeat=n):
            b = np.array(b)
            if b.sum() % 2:
                continue
            W = weyl(a, b, n)
            for v in basis:
                w = W @ v
                lam = np.vdot(v, w)
                worst = max(worst, np.max(np.abs(w - lam * v)))
    print(f"  GHZ basis is a joint eigenbasis of L_0: max residual {worst:.2e}")
    nfail, ndeg, worstprop = 0, 0, 0.0
    for a in itertools.product([0, 1], repeat=n):
        for b in itertools.product([0, 1], repeat=n):
            a, b = np.array(a), np.array(b)
            if (np.all(a == 0) or np.all(a == 1)) and b.sum() % 2 == 0:
                continue
            W = weyl(a, b, n)
            for eps in (+1, -1):
                proj = 0.5 * (psi + eps * (W @ psi))
                got = False
                for (p, q) in itertools.combinations(range(n), 2):
                    T = np.moveaxis(proj.reshape([2] * n), (p, q), (0, 1))
                    T = T.reshape(4, -1)
                    rest = [r for r in range(n) if r not in (p, q)]
                    for lam in S2:
                        out = np.conj(lam) @ T
                        if np.linalg.norm(out) < 1e-9:
                            continue
                        tgt = tensor([np.linalg.matrix_power(X, a[r]) @
                                      np.linalg.matrix_power(Z, b[r]) @ phi
                                      for r in rest])
                        rat = out / tgt
                        dev = np.max(np.abs(rat - rat[0]))
                        if dev < 1e-8 and abs(rat[0]) > 1e-8:
                            # is the phi^{otimes n} branch really killed?
                            if abs(np.vdot(lam, tensor([phi, phi]))) < 1e-9:  # first branch killed
                                got = True
                                worstprop = max(worstprop, dev)
                                break
                    if got:
                        break
                if not got:
                    nfail += 1
    print(f"  (q,eps) outside L_0 with no cost-free contraction on any pair "
          f"giving a nonzero Clifford image of phi^(n-2): {nfail} (expect 0)")
    print(f"  worst proportionality deviation: {worstprop:.2e}")



if __name__ == "__main__":
    S2 = stab_states(2)
    print(f"two-qubit stabilizer states: {len(S2)} (expect 60)")
    partA(S2)
    for n in (4, 6):
        partC(n, S2, np.exp(1j * 0.7) * 1.3)      # a generic (H_phi = 1) state
    partC(4, S2, np.exp(1j * np.pi / 4))          # the magic state
    partC(6, S2, 0.5 + 0.3j)                      # another generic state
    S3 = stab_states(3)
    print(f"three-qubit stabilizer states: {len(S3)} (expect 1080)")
    partB(3, S3)
    S4 = stab_states(4)
    print(f"four-qubit stabilizer states: {len(S4)} (expect 36720)")
    partB(4, S4)
    partD(4, S2, np.exp(1j * 0.7) * 1.3)
    partD(4, S2, 0.5 + 0.3j)
    print("done")
