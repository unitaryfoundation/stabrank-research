"""Private independent certificate reconstruction and adversarial verifier checks.

Uses the pre-existing challenge verifier to expand affine/quadratic forms,
then verifies all spanning identities by SymPy matrix multiplication.
The optional --large exercise checks the generic vector-list interface on
a 14-qubit tensor construction; it is a capacity test, not a claimed record.
"""
import argparse
import copy
import json
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from verify import check_stabilizer, expand_block, verify, decode_rational, encode_rational

ROOT = Path(__file__).resolve().parent


def independent_check(obj):
    path = ROOT.parents[2] / 'stabrank' / 'verify_challenge'
    sys.path.insert(0, str(path))
    from stabrank_verify import stabilizer_vector
    n = obj['n']
    cols = []
    for form in obj['canonical_stabilizers']:
        basis = form['basis']
        d = len(basis)
        bits = lambda x: [(x >> (n-1-j)) & 1 for j in range(n)]
        Q = [[0] * d for _ in range(d)]
        for j, k in form['quadratic_pairs']:
            Q[j][k] = 1
        term = dict(k=d, x0=bits(form['offset']), W=[bits(b) for b in basis],
                    Q=Q, l=form['linear'])
        col = stabilizer_vector(term, 2, n) * sp.sqrt(2**d) * sp.I**form['global_phase']
        cols.append(col)
    A = sp.Matrix.hstack(*cols)
    C = sp.Matrix([[decode_rational(z) for z in row] for row in obj['coefficients']])
    if n > 10:
        # Check every physical row, grouping exactly identical rows only.
        # This avoids repeated symbolic work on a block-invariant certificate.
        unique = {}
        selected = []
        for x in range(1 << n):
            key = tuple(A[x,j] for j in range(A.cols))
            if key in unique:
                assert unique[key] == x.bit_count()
            else:
                unique[key] = x.bit_count()
                selected.append(x)
        B = A[selected,:]
    else:
        selected = list(range(1 << n))
        B = A
    D = sp.Matrix([[int(x.bit_count() == k) for k in range(n+1)] for x in selected])
    assert (B*C-D).applyfunc(sp.expand) == sp.zeros(len(selected), n+1)
    assert B.rank() == len(cols)
    return dict(n=n, vectors=len(cols), independent_exact_reconstruction=True,
                full_sympy_identity=True, exact_column_independence=True,
                physical_coordinates_checked=1 << n,
                symbolic_row_representatives=len(selected))


def rejects(fn):
    try:
        fn()
    except (ValueError, AssertionError):
        return
    raise AssertionError('invalid input was accepted')


def adversarial_checks(obj):
    # Full support with a cubic sign, and with an odd quadratic cross phase.
    rejects(lambda: check_stabilizer(np.array([2*int(x == 7) for x in range(8)], dtype=np.int8)))
    rejects(lambda: check_stabilizer(np.array([0, 0, 0, 1], dtype=np.int8)))
    # Four points which do not form an affine plane.
    codes = np.full(8, -1, dtype=np.int8)
    codes[[0, 1, 2, 4]] = 0
    rejects(lambda: check_stabilizer(codes))
    bad = copy.deepcopy(obj)
    bad['coefficients'][0][0] = ['3', '0']
    rejects(lambda: verify(bad))
    missing = copy.deepcopy(obj)
    missing['terms'].pop()
    missing.pop('coefficients')
    rejects(lambda: verify(missing))
    # Generic code interface must certify the same span without block metadata.
    vectors = [{'codes': expand_block(obj['n'], obj['profile'], t).tolist()} for t in obj['terms']]
    generic = dict(n=obj['n'], vectors=vectors, coefficients=obj['coefficients'])
    assert verify(generic)['verification']['all_dicke_layers_spanned']
    # Gaussian rational scaling is accepted and removed exactly.
    dense = []
    root = [(1,0),(0,1),(-1,0),(0,-1)]
    for vector in vectors:
        column = []
        for c in vector['codes']:
            a, b = (0, 0) if c < 0 else root[c]
            column.append([str(sp.Rational(2*a-3*b, 7)), str(sp.Rational(3*a+2*b, 7))])
        dense.append(dict(dense=column))
    assert verify(dict(n=obj['n'], vectors=dense))['verification']['all_dicke_layers_spanned']
    assert verify(dict(n=1, vectors=[dict(codes=[0,1]), dict(codes=[0,3])]))['verification']['all_dicke_layers_spanned']
    rejects(lambda: verify(dict(n=1, vectors=[dict(dense=[[1.0,0],[1,0]])])))
    rejects(lambda: verify(dict(n=1, vectors=[dict(dense=[[1,0],[2,0]])])))
    return dict(adversarial_rejections=7, generic_codes=True, gaussian_rational_dense=True,
                genuinely_complex_basis=True)


def large_check(obj):
    n = obj['n']
    codes = [expand_block(n, obj['profile'], t) for t in obj['terms']]
    C = [[decode_rational(z) for z in row] for row in obj['coefficients']]
    vectors, coeff = [], []
    for i, a in enumerate(codes):
        for j, b in enumerate(codes):
            phase = (b[:,None] + a[None,:]) % 4
            phase[(b[:,None] < 0) | (a[None,:] < 0)] = -1
            vectors.append(dict(codes=phase.ravel().tolist()))
            coeff.append([encode_rational(sum(C[i][u]*C[j][k-u]
                           for u in range(max(0,k-n), min(n,k)+1)))
                          for k in range(2*n+1)])
    out = verify(dict(n=2*n, vectors=vectors, coefficients=coeff))
    return out['verification']


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--large', action='store_true')
    args = p.parse_args()
    results = []
    for n, r in [(7,12), (8,15)]:
        obj = json.loads((ROOT / f'certificate_m{n}_r{r}_real.json').read_text())
        results.append(independent_check(obj))
        results.append(adversarial_checks(obj))
        print(json.dumps(results[-2:]), flush=True)
    if args.large:
        obj = json.loads((ROOT / 'certificate_m7_r12_real.json').read_text())
        results.append(dict(capacity_test_m14=large_check(obj)))
        print(json.dumps(results[-1]), flush=True)
    (ROOT / 'audit_results.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
