"""Orbit counts of the structured dictionary D(a,b) under S_a x S_b, by Burnside's lemma,
and the brute-force count of D(a,b) at (3,3) on six qubits.

D(a,b) is in bijection with the (a+b-2)-qubit dictionary (sr.py); a qubit permutation
pi in S_a x S_b maps (odd, odd) strings to (odd, odd) strings and acts on vectors by
permuting entries, so in the compressed picture it acts by the induced index
permutation sigma_pi on [0, 2^{a+b-2}), without phases. A state is fixed by pi when the
permuted vector is a scalar multiple of the original, which for code rows normalized by
their first nonzero entry (phase 0 there) is exact equality after renormalization. The
Pauli symmetries Z_L, Z_R act trivially on D(a,b), so the orbits under
S_a x S_b x {I, Z_L, Z_R, Z_L Z_R} are the S_a x S_b orbits.

The generator streams all n-qubit stabilizer states (n <= 6) as int8 code rows (0 for a
zero entry, 1 + phase exponent otherwise), in the canonical form of stabdict.py, and the
total is checked against N_n. Writes results/orbits_{a}_{b}.json.
"""
import sys, os, json, time, itertools, math
import numpy as np
import sr
from stabdict import bits, linear_subspaces, span_points


def stab_codes(n, chunk_rows=1 << 20):
    """Yields int8 arrays (K, 2^n) of normalized stabilizer code rows; every state once."""
    N = 1 << n
    for d in range(n + 1):
        Y = bits(d)
        pairs = list(itertools.combinations(range(d), 2))
        P = np.array([[Y[y, j] * Y[y, k] for (j, k) in pairs] for y in range(1 << d)],
                     dtype=np.int64).reshape(1 << d, len(pairs))
        Lall = np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64).reshape(4 ** d, d)
        Qall = bits(len(pairs)) if pairs else np.zeros((1, 0), dtype=np.int64)
        lin = (Lall @ Y.T) % 4                       # (4^d, 2^d)
        quad = (2 * (Qall @ P.T)) % 4                # (2^dd, 2^d)
        qstep = max(1, chunk_rows // max(1, lin.shape[0]))
        for basis in linear_subspaces(n, d):
            pts = span_points(basis)
            seen = np.zeros(N, dtype=bool)
            for x0 in range(N):
                if seen[x0]:
                    continue
                coset = pts ^ x0
                seen[coset] = True
                for q0 in range(0, quad.shape[0], qstep):
                    qq = quad[q0:q0 + qstep]
                    f = ((lin[:, None, :] + qq[None, :, :]) % 4).astype(np.int8).reshape(-1, 1 << d)
                    codes = np.zeros((f.shape[0], N), dtype=np.int8)
                    codes[:, coset] = 1 + f
                    yield codes


def renormalize(codes):
    """Divide each row by its first nonzero entry (phase subtraction mod 4)."""
    nz = codes > 0
    first = np.argmax(nz, axis=1)
    ph = codes[np.arange(len(codes)), first] - 1
    out = np.where(nz, ((codes - 1 - ph[:, None]) % 4) + 1, 0).astype(np.int8)
    return out


def induced_index_perm(pi_L, pi_R, a, b):
    """sigma on compressed indices: y -> compressed(P_pi(uncompressed(y)))."""
    m = a + b - 2
    idx = sr.block_permutation_index(pi_L, pi_R, a, b)
    sig = np.zeros(1 << m, dtype=np.int64)
    for y in range(1 << m):
        x = sr.uncompressed_index(y, a, b)
        sig[y] = sr.compressed_index(int(idx[x]), a)
    assert len(set(sig.tolist())) == 1 << m
    return sig


def partitions(m):
    if m == 0:
        yield []
        return
    def rec(rem, maxpart):
        if rem == 0:
            yield []
            return
        for p in range(min(rem, maxpart), 0, -1):
            for rest in rec(rem - p, p):
                yield [p] + rest
    yield from rec(m, m)


def perm_of_cycle_type(parts):
    """A permutation (as a list) with the given cycle type."""
    pi = []
    start = 0
    for p in parts:
        for i in range(p):
            pi.append(start + (i + 1) % p)
        start += p
    return pi


def class_size(parts, m):
    cnt = {}
    for p in parts:
        cnt[p] = cnt.get(p, 0) + 1
    den = 1
    for p, c in cnt.items():
        den *= (p ** c) * math.factorial(c)
    return math.factorial(m) // den


def burnside(a, b, verbose=True, check_oddodd_33=False):
    n = a + b
    m = n - 2
    classes = []
    for pa in partitions(a):
        for pb in partitions(b):
            pi_L = perm_of_cycle_type(pa)
            pi_R = perm_of_cycle_type(pb)
            sig = induced_index_perm(pi_L, pi_R, a, b)
            classes.append((pa, pb, class_size(pa, a) * class_size(pb, b), sig))
    fixed = [0] * len(classes)
    total = 0
    oddodd33 = 0
    t0 = time.time()
    # for the (3,3) brute-force count we need six-qubit rows; the dictionary for m = 6 is
    # the one streamed for (4,4) and (3,5), and (odd, odd) on 6 qubits with a = 3 means
    # the uncompressed cell (3,3)
    if check_oddodd_33:
        assert m == 6
        idx33 = sr.odd_odd_indices(3, 3)
        mask33 = np.ones(1 << 6, dtype=bool)
        mask33[idx33] = False
    for codes in stab_codes(m):
        total += len(codes)
        if check_oddodd_33:
            oddodd33 += int((~(codes[:, mask33] > 0).any(axis=1)).sum())
        for ci, (pa, pb, size, sig) in enumerate(classes):
            if all(p == 1 for p in pa) and all(p == 1 for p in pb):
                fixed[ci] += len(codes)
                continue
            permuted = np.empty_like(codes)
            permuted[:, sig] = codes
            permuted = renormalize(permuted)
            fixed[ci] += int((permuted == codes).all(axis=1).sum())
        if verbose and total % (1 << 24) < len(codes):
            print(f"  ({a},{b}): {total:,} states streamed, {time.time() - t0:.0f}s", flush=True)
    assert total == sr.N_stab(m), (total, sr.N_stab(m))
    G = math.factorial(a) * math.factorial(b)
    s = sum(size * f for (_, _, size, _), f in zip(classes, fixed))
    assert s % G == 0
    orbits = s // G
    rec = {"cell": [a, b], "D_size": total, "group_order": G, "orbits": orbits,
           "classes": [{"cycle_type_L": pa, "cycle_type_R": pb, "class_size": size, "fixed": f}
                       for (pa, pb, size, _), f in zip(classes, fixed)],
           "seconds": round(time.time() - t0, 1)}
    if check_oddodd_33:
        rec["six_qubit_states_supported_on_odd_odd_for_(3,3)"] = oddodd33
    rec["sha256"] = sr.sha(rec)
    os.makedirs(sr.RESULTS, exist_ok=True)
    with open(os.path.join(sr.RESULTS, f"orbits_{a}_{b}.json"), "w") as fh:
        json.dump(rec, fh, indent=1)
    print(f"({a},{b}): |D| = {total:,}, |S_a x S_b| = {G}, orbits = {orbits:,} "
          f"(|D|/|G| = {total / G:,.1f}), {time.time() - t0:.0f}s, sha256 {rec['sha256'][:16]}"
          + (f", six-qubit states on (odd,odd) for (3,3): {oddodd33}" if check_oddodd_33 else ""))
    return rec


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    burnside(a, b, check_oddodd_33="--check33" in sys.argv)
