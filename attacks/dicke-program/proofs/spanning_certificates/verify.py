"""Exact private stabilizer-span verifier (no numerical acceptance tests).

Input JSON contains n and either block terms with a profile, or vectors.
Each generic vector is either {'codes': [...]} with -1 for zero and 0..3
for 1,i,-1,-i, {'support': [...], 'phases': [...]}, or {'dense': [...]}.
Dense entries are pairs [real,imag] of rational strings/integers. Arbitrary
nonzero Gaussian-rational global factors are removed exactly on input.

Output includes affine/quadratic normal forms, exact coefficients for all
unnormalized Dicke layers, and an integer-arithmetic full-coordinate check.
The structural checker does not rely on the block dictionary or the search.

Usage: python verify.py candidate.json --output certificate.json
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import math
import numpy as np
import sympy as sp


ROOTS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def expand_block(n, profile, term):
    if any(type(b) is not int or b <= 0 for b in profile) or sum(profile) != n:
        raise ValueError('invalid block profile')
    t = len(profile)
    modes = term.get('modes', ['free'] * t)
    freeze = term.get('freeze', [-1] * t)
    linear, quad = term['linear'], term['quadratic']
    if not all(len(a) == t for a in (modes, freeze, linear, quad)):
        raise ValueError('block parameter length mismatch')
    if any(type(a) is not int or a not in range(4) for a in linear) or any(type(a) is not int or a not in (0, 1) for a in quad):
        raise ValueError('invalid phase parameters')
    if any(m not in ('free', 'tied') for m in modes) or any(type(f) is not int or f not in (-1, 0, 1) for f in freeze):
        raise ValueError('invalid support mode')
    equations, cross = term.get('parity_equations', []), term.get('cross', [])
    if any(type(mask) is not int or type(rhs) is not int or not 0 < mask < (1 << t) or rhs not in (0, 1) for mask, rhs in equations):
        raise ValueError('invalid parity equation')
    if any(any(type(a) is not int for a in (j,k,e)) or not 0 <= j < k < t or e not in (0, 1) for j, k, e in cross):
        raise ValueError('invalid cross phase')
    codes = np.full(1 << n, -1, dtype=np.int8)
    for x in range(1 << n):
        w, shift = [], 0
        for b in profile:
            w.append(((x >> shift) & ((1 << b)-1)).bit_count())
            shift += b
        if any(f != -1 and w[j] != f * profile[j] for j, f in enumerate(freeze)):
            continue
        if any(m == 'tied' and w[j] not in (0, profile[j]) for j, m in enumerate(modes)):
            continue
        z = [w[j] if m == 'free' else w[j] // profile[j] for j, m in enumerate(modes)]
        if any(sum(z[j] for j in range(t) if mask >> j & 1) % 2 != rhs for mask, rhs in equations):
            continue
        e = sum(linear[j] * z[j] + 2 * quad[j] * (z[j] * (z[j]-1)//2) for j in range(t))
        e += sum(2 * bit * z[j] * z[k] for j, k, bit in cross)
        codes[x] = e % 4
    return codes


def exact_fraction(x):
    if isinstance(x, float):
        raise ValueError('floating-point amplitudes are not exact input')
    return Fraction(x)


def expand_vector(n, v):
    N = 1 << n
    if 'codes' in v:
        raw = v['codes']
        if len(raw) != N or any(type(c) is not int or c not in range(-1, 4) for c in raw):
            raise ValueError('invalid exact phase codes')
        return np.array(raw, dtype=np.int8)
    if 'support' in v:
        supp, phases = v['support'], v['phases']
        if len(supp) != len(phases) or len(set(supp)) != len(supp):
            raise ValueError('support/phase mismatch or repeated support index')
        if any(type(x) is not int or not 0 <= x < N for x in supp):
            raise ValueError('invalid support index')
        if any(type(c) is not int or c not in range(4) for c in phases):
            raise ValueError('invalid support phase')
        codes = np.full(N, -1, dtype=np.int8)
        codes[supp] = phases
        return codes
    dense = [(exact_fraction(a), exact_fraction(b)) for a, b in v['dense']]
    if len(dense) != N:
        raise ValueError('wrong dense vector length')
    origin = next(((a, b) for a, b in dense if a or b), None)
    if origin is None:
        raise ValueError('zero vector is not a stabilizer ray')
    c, d = origin
    norm = c*c+d*d
    out = []
    for a, b in dense:
        if not a and not b:
            out.append(-1)
        else:
            z = ((a*c+b*d)/norm, (b*c-a*d)/norm)
            if z not in ROOTS:
                raise ValueError('nonzero amplitude ratios are not fourth roots of unity')
            out.append(ROOTS.index(z))
    return np.array(out, dtype=np.int8)


def check_stabilizer(codes):
    """Reconstruct and verify an affine-support Z4 quadratic normal form."""
    support = set(map(int, np.flatnonzero(codes >= 0)))
    if not support or len(support) & (len(support)-1):
        raise ValueError('support size is not a nonzero power of two')
    offset = min(support)
    span, basis = {0}, []
    for x in sorted(support):
        v = x ^ offset
        if v not in span:
            basis.append(v)
            span |= {y ^ v for y in list(span)}
    if {offset ^ x for x in span} != support:
        raise ValueError('support is not affine')
    phase0 = int(codes[offset])
    linear = [(int(codes[offset ^ b])-phase0) % 4 for b in basis]
    cross = []
    for j in range(len(basis)):
        for k in range(j+1, len(basis)):
            q = (int(codes[offset ^ basis[j] ^ basis[k]]) - phase0 - linear[j] - linear[k]) % 4
            if q not in (0, 2):
                raise ValueError('odd mixed Z4 phase coefficient')
            if q:
                cross.append([j, k])
    u = np.arange(1 << len(basis), dtype=np.int64)
    points = np.full(len(u), offset, dtype=np.int64)
    phase = np.full(len(u), phase0, dtype=np.int64)
    bits = [(u >> j) & 1 for j in range(len(basis))]
    for j, b in enumerate(basis):
        points ^= bits[j] * b
        phase += linear[j] * bits[j]
    for j, k in cross:
        phase += 2 * bits[j] * bits[k]
    if not np.array_equal(codes[points], phase % 4):
        raise ValueError('phase is not a stabilizer quadratic form')
    return dict(offset=offset, basis=basis, global_phase=phase0,
                linear=linear, quadratic_pairs=cross)


def encode_rational(z):
    a, b = sp.expand(z).as_real_imag()
    if not a.is_Rational or not b.is_Rational:
        raise ValueError('coefficient is not Gaussian rational')
    return [str(a), str(b)]


def decode_rational(pair):
    a, b = pair
    return sp.Rational(a) + sp.I * sp.Rational(b)


def verify(obj, use_supplied_coefficients=True):
    n = obj['n']
    if type(n) is not int or not 1 <= n <= 20:
        raise ValueError('n must be an integer from 1 through 20')
    if 'terms' in obj:
        codes = [expand_block(n, obj['profile'], term) for term in obj['terms']]
    else:
        codes = [expand_vector(n, v) for v in obj['vectors']]
    if not codes:
        raise ValueError('empty vector list')
    forms = [check_stabilizer(c) for c in codes]
    phases = np.array(codes, dtype=np.int8).T
    real = np.array([1, 0, -1, 0, 0], dtype=np.int64)[np.where(phases < 0, 4, phases)]
    imag = np.array([0, 1, 0, -1, 0], dtype=np.int64)[np.where(phases < 0, 4, phases)]
    weights = np.array([x.bit_count() for x in range(1 << n)], dtype=np.int64)
    # Identical rows of the candidate matrix must have identical target rows.
    row_map = {}
    for x, row in enumerate(phases):
        key = bytes(row)
        if key in row_map:
            if weights[row_map[key]] != weights[x]:
                raise ValueError('equal candidate rows occur at different Dicke layers')
        else:
            row_map[key] = x
    selected_rows = list(row_map.values())
    B = sp.Matrix([[int(real[x,j]) + sp.I * int(imag[x,j]) for j in range(len(codes))]
                   for x in selected_rows])
    D = sp.Matrix([[int(weights[x] == k) for k in range(n+1)] for x in selected_rows])
    if use_supplied_coefficients and 'coefficients' in obj:
        coeff = sp.Matrix([[decode_rational(z) for z in row] for row in obj['coefficients']])
        if coeff.shape != (len(codes), n+1):
            raise ValueError('coefficient matrix has wrong shape')
    else:
        coeff, params = B.gauss_jordan_solve(D)
        coeff = coeff.subs({p: 0 for p in params})
    # Verification is performed on ALL 2^n coordinates, with exact integer
    # arithmetic after clearing denominators independently for every layer.
    # int64 is used only after a proven absolute bound on every partial sum.
    serialized = [[encode_rational(coeff[j,k]) for k in range(n+1)] for j in range(len(codes))]
    for k in range(n+1):
        entries = [(Fraction(serialized[j][k][0]), Fraction(serialized[j][k][1])) for j in range(len(codes))]
        den = math.lcm(*(v.denominator for pair in entries for v in pair))
        cr = [int(a * den) for a, b in entries]
        ci = [int(b * den) for a, b in entries]
        bound = sum(abs(a)+abs(b) for a, b in zip(cr, ci)) + den
        dtype = np.int64 if bound < (1 << 62) else object
        ar, ai = real.astype(dtype), imag.astype(dtype)
        cr, ci = np.array(cr, dtype=dtype), np.array(ci, dtype=dtype)
        rr, ii = ar @ cr - ai @ ci, ar @ ci + ai @ cr
        if not np.array_equal(rr, (weights == k).astype(dtype) * den) or np.any(ii != 0):
            raise ValueError(f'full-coordinate identity fails at layer {k}')
    rank = B.rank()
    out = dict(obj)
    out['coefficients'] = serialized
    out['canonical_stabilizers'] = forms
    out['verification'] = dict(exact=True, field='Q(i)', vector_count=len(codes),
                               column_rank=rank, all_vectors_stabilizer=True,
                               all_dicke_layers_spanned=True, coordinates_checked=1 << n,
                               distinct_amplitude_rows=len(selected_rows),
                               coefficient_convention='rows are input vectors; columns are unnormalized layers k=0,...,n')
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('input', type=Path)
    p.add_argument('--output', type=Path)
    p.add_argument('--recompute', action='store_true', help='ignore supplied coefficients and solve again exactly')
    args = p.parse_args()
    out = verify(json.loads(args.input.read_text()), not args.recompute)
    if args.output:
        args.output.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out['verification']), flush=True)


if __name__ == '__main__':
    main()
