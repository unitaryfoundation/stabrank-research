"""The full symmetry group S_a x S_b of psi_{a,b} acting on the compressed picture.

A qubit permutation (pi_L, pi_R) of the uncompressed qubits fixes psi_{a,b} and maps
D(a,b) to itself; conjugated by the parity compression Gamma it acts on the compressed
m = a + b - 2 qubits by a Clifford circuit (CNOTs when a permutation moves a parity
qubit). Here the action on a compressed vector c is computed directly as
Gamma(P (Gamma^{-1} c)): decompress to the (odd, odd) strings, permute the bits, compress.
This maps the compressed target gg_{a-1}_{b-1} to itself and stabilizer states to
stabilizer states, so it permutes the decompositions of gg_{a-1}_{b-1} and the items of
the item method (an item (Q, eps) is identified by its projection Pi^eps_Q phi, which the
group maps to the projection of the image item).

Functions: `group(a, b)` (all (pi_L, pi_R) as index maps on the uncompressed strings),
`act(c, idx, a, b)` (image of a compressed vector), `item_orbits(name)` (orbits of
g3b.items(m) under the group, by matching projections), `orbit_image(decs, a, b)`.
"""
import itertools
import numpy as np
import sr
import g3b


def group(a, b):
    """Index maps idx with (P v)[idx[x]] = v[x] for every (pi_L, pi_R) in S_a x S_b."""
    out = []
    for pL in itertools.permutations(range(a)):
        for pR in itertools.permutations(range(b)):
            out.append(sr.block_permutation_index(pL, pR, a, b))
    return out


def act(c, idx, a, b):
    """Image of a compressed vector c under the permutation with index map idx."""
    v = sr.decompress(np.asarray(c, dtype=complex), a, b)
    w = np.zeros_like(v)
    w[idx] = v
    return sr.compress(w, a, b)


def act_terms(T, idx, a, b):
    return [act(t, idx, a, b) for t in T]


_PERM = {}


def act_perm(idx, a, b):
    """The action of the permutation on compressed vectors is a permutation of the compressed
    basis (decompress, permute bits, compress: no phases); returns `perm` with
    act(c)[y] = c[perm[y]]."""
    key = (idx.tobytes(), a, b)
    if key not in _PERM:
        m = a + b - 2
        M = 1 << m
        perm = np.zeros(M, dtype=np.int64)
        for x in range(M):
            e = np.zeros(M, dtype=complex); e[x] = 1
            img = act(e, idx, a, b)
            y = int(np.flatnonzero(np.abs(img) > 0.5)[0])
            assert abs(img[y] - 1) < 1e-9 and np.count_nonzero(np.abs(img) > 0.5) == 1
            perm[y] = x
        _PERM[key] = perm
    return _PERM[key]


def act_fast(c, idx, a, b):
    return np.asarray(c)[act_perm(idx, a, b)]


def item_orbits(name):
    """Orbits of the items of the compressed target under S_a x S_b: {representative k:
    [(member k', index map idx with Pi_{k'} phi = act(Pi_k phi, idx))]}. The representative
    is the smallest member; idx maps decompositions found at k to decompositions at k'."""
    _, A, B = name.split("_")
    a, b = int(A) + 1, int(B) + 1
    phi, m = g3b.target(name)
    R = g3b.Rank3(m, g3b.get_dict(m))
    its = g3b.items(m)
    proj = {}
    keys = []
    for k, (qa, qb, eps) in enumerate(its):
        w = R.P.proj(qa, qb, eps, phi)
        key = np.round(w * 2, 6).tobytes()
        keys.append(key)
        proj.setdefault(key, []).append(k)
    G = group(a, b)
    for idx in G:
        assert np.max(np.abs(act(phi, idx, a, b) - phi)) < 1e-9
    seen = set()
    orbits = {}
    for k in range(len(its)):
        if k in seen:
            continue
        w = R.P.proj(*its[k][:2], its[k][2], phi)
        members = {}
        for idx in G:
            key = np.round(act(w, idx, a, b) * 2, 6).tobytes()
            for k2 in proj[key]:
                members.setdefault(k2, idx)
        for k2 in members:
            seen.add(k2)
        orbits[k] = sorted(members.items())
    return orbits


if __name__ == "__main__":
    import sys
    name = sys.argv[1]
    orb = item_orbits(name)
    print(f"{name}: {sum(len(v) for v in orb.values())} items in {len(orb)} orbits under the full group; "
          f"orbit sizes {sorted(len(v) for v in orb.values())[:10]} ...")
