"""Explicit upper-bound witnesses for the nine- and ten-qubit Dicke states.

    d9_baselines.py build [--out DIR]      build, verify, and write the records
    d9_baselines.py verify FILE [FILE ..]  re-verify records (symbolic check)
    d9_baselines.py from-hit HIT.json [--out DIR] [--notes TEXT]
                                           turn a witness_search.py hit into a record

Constructions (all identities are for the unnormalized indicators; qubits are
numbered 1..n in the notes, the verifier's index order is qubit 1 most
significant):

  D(9,2)  nine 4-cycles partitioning the edges of K_9 (any 4-cycle is an
          affine plane of weight-two strings, so its indicator is a stabilizer
          state); 9 terms.
  D(9,3)  (u_{9,1} + i v_{9,1})/2 = delta_{9,3} + delta_{9,7}, and
          delta_{9,7} = X^{(x)9} delta_{9,2} is removed 4-cycle by 4-cycle;
          2 + 9 = 11 terms.
  D(9,4)  (u_{9,0} + v_{9,0})/2 = |0^9> + delta_{9,4} + delta_{9,8}, and
          |0^9> + delta_{9,8} has rank 4: it is the lift (slice lemma) of the
          four-line pairing of X^{(x)8} delta_{8,1} on the slice x_9 = 1 with
          Pauli-shifted lines on the slice x_9 = 0 summing to |0^8> + |1^8>;
          2 + 4 = 6 terms.
  D(10,2) K_10 = K_5 + K_5 + K_{5,5}: two copies of the two-term delta_{5,2}
          identity and the seven-term identity for W_5 (x) W_5 (Note 6b,
          Theorem 4); 2 + 2 + 7 = 11 terms.
  D(10,3) (u_{9,1} + i v_{9,1})/2 (x) |0> = (delta_{9,3} + delta_{9,7}) (x) |0>
          plus, for each 4-cycle C of K_9, the 3-flat term
          sum_{e in C} (|e>|1> - |1^9 + e>|0>); 2 + 9 = 11 terms.
  D(10,4) (u_{10,0} + v_{10,0})/2 = |0^10> + delta_{10,4} + delta_{10,8}, with
          delta_{10,8} = X^{(x)10} delta_{10,2} removed by the eleven terms of
          the D(10,2) identity and |0^10> by the image of its point term; 2 + 11 = 13 terms.
  D(10,5) (u_{10,1} - i v_{10,1})/2 = delta_{10,1} + delta_{10,5} +
          delta_{10,9}, and delta_{10,1} + delta_{10,9} = sum_j b^(j) (x) g_8
          (five product terms); 2 + 5 = 7 terms.

Every term is parametrized exactly by to_witness.term_from_vector (which
raises unless the vector is a stabilizer state in canonical form), and the
identity is checked in two independent exact ways (witness_search.verify_hit:
Fraction arithmetic over Q(i) on the integer term vectors, and a sympy solve
on the challenge verifier's stabilizer_vector). The records are written in the
public board's bounds JSON layout with "target"/"n"/"k" in place of
"orbit"/"m"; `verify` rebuilds the terms with stabilizer_vector and checks
the sum against the unit-norm Dicke indicator symbolically.
"""
from __future__ import annotations

import argparse
import datetime
import itertools
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for cand in (os.path.dirname(os.path.dirname(HERE)),
             "/Users/vincent.russo/Projects/genesis/stabrank"):
    if os.path.isdir(os.path.join(cand, "verify_challenge")):
        sys.path.insert(0, cand)
        sys.path.insert(0, os.path.join(cand, "verify_challenge"))
        break
sys.path.insert(0, HERE)

from witness_search import parse_target, verify_hit, term_int_vector  # noqa: E402

AUTHOR = "Vincent Russo"
DEFAULT_OUT = os.path.join(HERE, "results", "witnesses", "d9")


# ----------------------------------------------------------------- vectors --

def idx(n, bits):
    """Index of the basis string with ones at the 0-based qubit positions bits
    (qubit 0 most significant, as in the challenge verifier)."""
    return sum(1 << (n - 1 - b) for b in bits)


def point(n, bits, phase=1.0):
    v = np.zeros(1 << n, dtype=complex)
    v[idx(n, bits)] = phase
    return v


def points(n, items):
    """items: iterable of (bits, phase)."""
    v = np.zeros(1 << n, dtype=complex)
    for bits, ph in items:
        v[idx(n, bits)] += ph
    return v


def weight(x):
    return bin(x).count("1")


def u_par(n, eps):
    """Indicator of the n-bit strings of weight congruent to eps mod 2."""
    return np.array([1.0 if weight(x) % 2 == eps else 0.0 for x in range(1 << n)], dtype=complex)


def v_par(n, eps):
    """S^{(x) n} u_par: amplitude i^{|x|} on the strings of weight = eps mod 2."""
    return np.array([(1j ** weight(x)) if weight(x) % 2 == eps else 0.0 for x in range(1 << n)],
                    dtype=complex)


def comp(n, bits):
    """Complement of a set of qubit positions."""
    return tuple(sorted(set(range(n)) - set(bits)))


def tensor(a, b):
    return np.kron(a, b)


def x_all(v, n):
    """X^{(x) n} v: index x -> complement."""
    out = np.zeros_like(v)
    full = (1 << n) - 1
    for x in range(1 << n):
        out[full ^ x] = v[x]
    return out


# ------------------------------------------------------------- 4-cycles --

def c4_decomposition(n):
    """A partition of the edges of K_n into 4-cycles (exists iff n = 1 mod 8),
    by backtracking; each cycle is returned as its four edges."""
    edges = [frozenset(e) for e in itertools.combinations(range(n), 2)]
    uncovered = set(edges)
    cycles = []

    def rec():
        if not uncovered:
            return True
        e = min(uncovered, key=lambda s: tuple(sorted(s)))
        a, b = sorted(e)
        others = [v for v in range(n) if v not in e]
        for c, d in itertools.permutations(others, 2):
            # the cycle a-b-c-d-a through the edge ab: edges ab, bc, cd, da
            cyc = [frozenset((a, b)), frozenset((b, c)), frozenset((c, d)), frozenset((d, a))]
            if all(f in uncovered for f in cyc):
                for f in cyc:
                    uncovered.discard(f)
                cycles.append(cyc)
                if rec():
                    return True
                cycles.pop()
                for f in cyc:
                    uncovered.add(f)
        return False

    if not rec():
        raise RuntimeError(f"no 4-cycle decomposition found for K_{n}")
    return cycles


def cycle_str(cyc):
    return " ".join("".join(str(v + 1) for v in sorted(e)) for e in cyc)


# ---------------------------------------------------------- constructions --

def build_d92():
    n = 9
    cycles = c4_decomposition(n)
    assert len(cycles) == 9
    terms = [points(n, [(tuple(sorted(e)), 1.0) for e in cyc]) for cyc in cycles]
    notes = ("chi(D(9,2)) <= 9 by tiling the 36 edges of K_9 with nine 4-cycles "
             "(K_n has a 4-cycle decomposition iff n = 1 mod 8). The four edges of a "
             "4-cycle a-c-b-d are the strings e_a+e_c, e_c+e_b, e_b+e_d, e_d+e_a, whose "
             "sum is 0, so they form an affine plane and their indicator is a stabilizer "
             "state; every term has coefficient 1. Cycles (edges as vertex pairs): "
             + "; ".join(cycle_str(c) for c in cycles) + ". This is the tiling bound of "
             "the second-layer note (tiles of rank 1 only; the 16-edge K_6-plus-pendant "
             "tile of rank 3 cannot be completed to a cheaper partition of K_9, since the "
             "20 remaining edges have six odd-degree vertices and need at least six "
             "further terms).")
    return n, terms, notes, cycles


def build_d93(cycles):
    n = 9
    terms = [u_par(n, 1), v_par(n, 1)]
    for cyc in cycles:
        terms.append(points(n, [(comp(n, tuple(e)), -1.0) for e in cyc]))
    notes = ("chi(D(9,3)) <= 11: (u_{9,1} + i v_{9,1})/2 is the indicator of the "
             "weights congruent to 3 mod 4, that is delta_{9,3} + delta_{9,7}, and "
             "delta_{9,7} = X^{(x)9} delta_{9,2} is removed by the complements of the "
             "nine 4-cycles of the D(9,2) record (each a phased affine plane). "
             "u_{n,eps} is the indicator of the strings of weight = eps mod 2 and "
             "v_{n,eps} = S^{(x)n} u_{n,eps}.")
    return n, terms, notes


def build_d94():
    n = 9
    c = 8  # control qubit (0-based): the ninth qubit
    e = lambda *bs: tuple(sorted(bs))  # noqa: E731
    cb = lambda bs: tuple(sorted(set(range(8)) - set(bs)))  # complement within qubits 1..8  # noqa: E731
    with_c = lambda bs: tuple(sorted(set(bs) | {c}))  # noqa: E731
    s = [
        points(n, [(with_c(cb((0,))), 1), (with_c(cb((1,))), 1), ((), 1), (e(0, 1), 1)]),
        points(n, [(with_c(cb((2,))), 1), (with_c(cb((3,))), 1), (tuple(range(8)), 1),
                   (cb((2, 3)), 1)]),
        points(n, [(with_c(cb((4,))), 1), (with_c(cb((5,))), 1), (e(0, 1), -1),
                   (e(0, 1, 4, 5), -1)]),
        points(n, [(with_c(cb((6,))), 1), (with_c(cb((7,))), 1), (cb((2, 3)), -1),
                   (e(0, 1, 4, 5), 1)]),
    ]
    terms = [u_par(n, 0), v_par(n, 0)] + s
    notes = ("chi(D(9,4)) <= 6: (u_{9,0} + v_{9,0})/2 is the indicator of the weights "
             "congruent to 0 mod 4, that is |0^9> + delta_{9,4} + delta_{9,8}, and "
             "|0^9> + delta_{9,8} is a combination of four stabilizer states: on the "
             "slice x_9 = 1 it is X^{(x)8} delta_{8,1}, the sum of the four lines "
             "{c_1, c_2}, {c_3, c_4}, {c_5, c_6}, {c_7, c_8} (c_i the complement of e_i "
             "in eight bits), and on the slice x_9 = 0 it is |0^8> + |1^8>, which is the "
             "sum of the four Pauli images {0, e_1+e_2}, {1^8, 1^8+e_3+e_4}, "
             "-{e_1+e_2, e_1+e_2+e_5+e_6}, -{1^8+e_3+e_4} + {e_1+e_2+e_5+e_6} of those "
             "lines; by the slice lemma (Note 5, Lemma 4, item 3) each line together with "
             "its image is a stabilizer state on nine qubits. Equivalently, "
             "delta_{9,1} + |1^9> has rank 4 while chi(W_9) = 5.")
    return n, terms, notes


def w5w5_terms():
    """The seven terms of the identity gamma(5,5) <= 7 (Note 6b, Theorem 4):
    psi_{5,5} = (u_A (x) w_B + w_A (x) u_B)/2 + p_P (x) w_B + u_A (x) p_Q
                + (t_+ + t_-)/2 + |1^5> (x) |1^5>,
    A = {1,3,4}, P = {2,5}, B = {1,2,5}, Q = {3,4} (1-based positions in each
    five-qubit block). Returns (terms, coefficients as python complex)."""
    m = 5
    A, P, B, Q = (0, 2, 3), (1, 4), (0, 1, 4), (2, 3)

    def delta(S):
        return points(m, [((i,), 1) for i in S])

    def pt(S, ph=1):
        return point(m, tuple(S), ph)

    uA, wA = delta(A) + pt(A), delta(A) - pt(A)
    uB, wB = delta(B) + pt(B), delta(B) - pt(B)
    pP, pQ = delta(P), delta(Q)
    ones = tuple(range(m))
    # F = {e_2, e_5, e_A, 1^5} x {f_3, f_4, f_B, 1^5}, coordinates
    # alpha = [x in {e_A, 1^5}], beta = [x in {e_5, 1^5}],
    # gamma = [y in {f_B, 1^5}], delta = [y in {f_4, 1^5}]
    left = [((1,), 0, 0), ((4,), 0, 1), (A, 1, 0), (ones, 1, 1)]
    right = [((2,), 0, 0), ((3,), 0, 1), (B, 1, 0), (ones, 1, 1)]
    tp = np.zeros(1 << (2 * m), dtype=complex)
    tm = np.zeros(1 << (2 * m), dtype=complex)
    for (xb, al, be), (yb, ga, de) in itertools.product(left, right):
        bits = tuple(xb) + tuple(m + b for b in yb)
        tp[idx(2 * m, bits)] = (-1) ** (al + al * be + al * ga)
        tm[idx(2 * m, bits)] = (-1) ** (al + al * ga + ga * de)
    terms = [tensor(uA, wB), tensor(wA, uB), tensor(pP, wB), tensor(uA, pQ), tp, tm,
             tensor(pt(ones), pt(ones))]
    coeffs = [0.5, 0.5, 1, 1, 0.5, 0.5, 1]
    psi = tensor(delta(range(m)), delta(range(m)))
    assert np.allclose(sum(c * t for c, t in zip(coeffs, terms)), psi), "W5xW5 identity"
    return terms, coeffs


def build_d10_2():
    n = 10
    z5 = point(5, ())
    terms = [tensor(u_par(5, 0), z5), tensor(v_par(5, 0), z5),
             tensor(z5, u_par(5, 0)), tensor(z5, v_par(5, 0))]
    w, _ = w5w5_terms()
    terms += w
    notes = ("chi(D(10,2)) <= 11 = 2 chi(D(5,2)) + gamma(5,5): the edges of K_10 split "
             "across the cut {1..5}|{6..10} into K_5 + K_5 + K_{5,5}; each K_5 is "
             "delta_{5,2} (x) |0^5> = (u_{5,0} - v_{5,0})/2 (x) |0^5> (two terms) and "
             "K_{5,5} is W_5 (x) W_5, which has the seven-term identity of Note 6b "
             "(Theorem 4: (u_A (x) w_B + w_A (x) u_B)/2 + p_P (x) w_B + u_A (x) p_Q + "
             "(t_+ + t_-)/2 + |1^5>|1^5> with A = {1,3,4}, P = {2,5}, B = {1,2,5}, "
             "Q = {3,4}). This is the bound 5 <= chi(D(10,2)) <= 11 stated in Note 6h.")
    return n, terms, notes


def build_d10_3(cycles):
    n = 10
    zero, one = point(1, ()), point(1, (0,))
    terms = [tensor(u_par(9, 1), zero), tensor(v_par(9, 1), zero)]
    for cyc in cycles:
        items = []
        for e in cyc:
            items.append((tuple(sorted(e)) + (9,), 1.0))          # |e>|1>
            items.append((comp(9, tuple(e)), -1.0))               # -|1^9 + e>|0>
        terms.append(points(n, items))
    notes = ("chi(D(10,3)) <= 11: delta_{10,3} = delta_{9,3} (x) |0> + delta_{9,2} (x) |1>. "
             "The first two terms give (delta_{9,3} + delta_{9,7}) (x) |0>; for each "
             "4-cycle C of the K_9 partition of the D(9,2) record, the eight strings "
             "{(e,1) : e in C} together with {(1^9 + e, 0) : e in C} form an affine "
             "3-flat (the direction space is that of C extended by (1^9, 1)), and the "
             "phase +1 on x_10 = 1, -1 on x_10 = 0 is affine, so each is one stabilizer "
             "term; summed over the nine cycles they add delta_{9,2} (x) |1> and remove "
             "delta_{9,7} (x) |0>.")
    return n, terms, notes


def build_d10_4(d10_2_terms):
    n = 10
    terms = [u_par(n, 0), v_par(n, 0)]
    terms += [x_all(t, n) for t in d10_2_terms]
    notes = ("chi(D(10,4)) <= 13: (u_{10,0} + v_{10,0})/2 is the indicator of the weights "
             "congruent to 0 mod 4, that is |0^10> + delta_{10,4} + delta_{10,8}; "
             "delta_{10,8} = X^{(x)10} delta_{10,2} is removed by the X^{(x)10}-images of "
             "the eleven terms of the D(10,2) record, and the image of its point term "
             "|1^5>|1^5> is |0^10>, so that point is removed by the same term (coefficient "
             "-2). The product bound across the cut {1,2}|{3..10} gives 15.")
    return n, terms, notes


def build_d10_5():
    n = 10
    terms = [u_par(n, 1), v_par(n, 1)]
    for j in range(5):
        a, b = 2 * j, 2 * j + 1
        rest = tuple(q for q in range(n) if q not in (a, b))
        terms.append(points(n, [((a,), 1), ((b,), 1), ((a,) + rest, 1), ((b,) + rest, 1)]))
    notes = ("chi(D(10,5)) <= 7: (u_{10,1} - i v_{10,1})/2 is the indicator of the weights "
             "congruent to 1 mod 4, that is delta_{10,1} + delta_{10,5} + delta_{10,9}, and "
             "delta_{10,1} + delta_{10,9} = sum_{j=1}^{5} (|01> + |10>)_{2j-1,2j} (x) "
             "(|0^8> + |1^8>)_{rest}, five product stabilizer states.")
    return n, terms, notes


# ---------------------------------------------------------------- records --

def sp_is_zero(c):
    import sympy as sp
    return sp.simplify(sp.sympify(c)) == 0


def make_record(spec, terms, notes, method, extra=None):
    name, n, tvec, desc = parse_target(spec)
    k = int(spec.split(",")[1].rstrip(")"))
    hit = verify_hit(terms, n, tvec)  # raises unless every term is a stabilizer state
    #                                   and both exact fits succeed
    rec = {
        "schema_version": "0.1",
        "target": spec, "n": n, "k": k,
        "direction": "upper", "rank": len(terms),
        "provenance": {"author": AUTHOR, "method": method,
                       "date": datetime.date.today().isoformat(),
                       "reference": "stabrank-research, attacks/dicke-program/pipelines/"
                                    "results/witnesses/d9/",
                       "github": ["vprusso"]},
        "notes": notes,
        "witness": {"terms": hit["terms"], "coeffs": hit["coeffs_unit"]},
        "coeffs_convention": hit["coeffs_unit_convention"],
        "coeffs_int": hit["coeffs_int"],
        "coeffs_int_convention": hit["coeffs_int_convention"],
        "supports": [1 << t["k"] for t in hit["terms"]],
    }
    if extra:
        rec.update(extra)
    return rec


def write_record(rec, out, fname):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, fname)
    with open(path, "w") as f:
        json.dump(rec, f, indent=1)
    print(f"wrote {path}: {rec['target']} rank {rec['rank']} supports {rec['supports']}")
    return path


def verify_record(path):
    """Independent re-check: rebuild every term with the challenge verifier's
    stabilizer_vector (sympy), sum with the recorded coefficients, and compare
    with the unit-norm Dicke indicator symbolically."""
    import sympy as sp
    from stabrank_verify import stabilizer_vector
    rec = json.load(open(path))
    name, n, tvec, _ = parse_target(rec["target"])
    terms, coeffs = rec["witness"]["terms"], rec["witness"]["coeffs"]
    if len(terms) != rec["rank"] or len(coeffs) != rec["rank"]:
        return False, "rank does not match the number of terms"
    cols = [stabilizer_vector(t, 2, n) for t in terms]
    cs = [sp.sympify(c) for c in coeffs]
    if any(sp.simplify(c) == 0 for c in cs):
        return False, "zero coefficient"
    acc = sp.zeros(1 << n, 1)
    for c, col in zip(cs, cols):
        acc += c * col
    tgt = sp.Matrix([int(x) for x in tvec]) / sp.sqrt(int(tvec.sum()))
    diff = (acc - tgt).applyfunc(sp.simplify)
    if diff != sp.zeros(1 << n, 1):
        return False, "sum does not reproduce the target"
    # terms pairwise non-parallel (so the rank claim is not inflated by repeats)
    ints = [term_int_vector(t, n) for t in terms]
    for i in range(len(ints)):
        for j in range(i + 1, len(ints)):
            a = ints[i][0] + 1j * ints[i][1]
            b = ints[j][0] + 1j * ints[j][1]
            if np.linalg.matrix_rank(np.stack([a, b])) < 2:
                return False, f"terms {i} and {j} are parallel"
    return True, f"{rec['rank']} stabilizer terms reproduce {rec['target']} symbolically"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=["build", "verify", "from-hit", "d105-from-w1w9",
                                    "d104-from-d102"])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--notes", default="")
    ap.add_argument("--only", default="", help="semicolon-separated list of targets to build")
    a = ap.parse_args()

    if a.cmd == "verify":
        ok_all = True
        for f in a.files:
            ok, msg = verify_record(f)
            ok_all &= ok
            print(f"{'OK  ' if ok else 'FAIL'} {f}: {msg}")
        return 0 if ok_all else 1

    if a.cmd == "from-hit":
        for f in a.files:
            hit = json.load(open(f))
            spec = hit["target"]
            n = hit["n"]
            vecs = []
            for t in hit["terms"]:
                re, im = term_int_vector(t, n)
                vecs.append(re.astype(complex) + 1j * im.astype(complex))
            method = (f"search: witness_search.py strategy {hit['strategy']} seed {hit['seed']} "
                      f"settings {json.dumps(hit['settings'], sort_keys=True)}, residual "
                      f"{hit['residual']:.2e}, then exact certification")
            notes = a.notes or (f"Found by the annealing witness search on Perlmutter "
                                f"({hit.get('when', '')}); every term verified to be a "
                                f"stabilizer state and the identity verified exactly.")
            search = {"search": {k: hit[k] for k in ("strategy", "settings", "seed",
                                                      "residual", "when") if k in hit}}
            rec = make_record(spec, vecs, notes, method, search)
            # a zero coefficient means the target lies in the span of the other
            # terms: drop such terms and record the smaller decomposition
            while True:
                zero = [j for j, c in enumerate(rec["witness"]["coeffs"])
                        if sp_is_zero(c)]
                if not zero:
                    break
                vecs = [v for j, v in enumerate(vecs) if j not in zero]
                search["search"]["dropped_zero_coefficient_terms"] = len(zero)
                rec = make_record(spec, vecs, notes + (f" The search ran at rank {hit['rank']}; "
                                  f"{len(zero)} term(s) had coefficient 0 in the exact fit and "
                                  "were dropped."), method, search)
            name = spec.replace("(", "").replace(")", "").replace(",", "-")
            write_record(rec, a.out, f"{name}-upper-{rec['rank']}.json")
        return 0

    if a.cmd == "d104-from-d102":
        # D(10,4) = (u_{10,0} + v_{10,0})/2 - |0^10> - X^{(x)10} delta_{10,2}, with the
        # D(10,2) witness of a record; the point |0^10> is added only if it is not
        # already in the span of the images
        rec102 = json.load(open(a.files[0]))
        assert rec102["target"] == "D(10,2)"
        vecs = []
        for t in rec102["witness"]["terms"]:
            re, im = term_int_vector(t, 10)
            vecs.append(re.astype(complex) + 1j * im.astype(complex))
        base = [u_par(10, 0), v_par(10, 0)] + [x_all(v, 10) for v in vecs]
        r = rec102["rank"]
        for terms, how in ((base, "lies in the span of those images, so no separate point "
                                  "term is needed"),
                           (base + [point(10, ())], "is removed by one further point term")):
            try:
                notes = ("chi(D(10,4)) <= %d: (u_{10,0} + v_{10,0})/2 is the indicator of the "
                         "weights congruent to 0 mod 4, that is |0^10> + delta_{10,4} + "
                         "delta_{10,8}; delta_{10,8} = X^{(x)10} delta_{10,2} is removed by the "
                         "X^{(x)10}-images of the %d terms of the D(10,2) record %s, and the "
                         "point |0^10> %s." % (len(terms), r, os.path.basename(a.files[0]), how))
                rec = make_record("D(10,4)", terms, notes,
                                  "construction (parity terms) plus the X-images of the D(10,2) "
                                  "witness, verified exactly", {"from_record": os.path.basename(a.files[0])})
                write_record(rec, a.out, f"D10-4-upper-{rec['rank']}.json")
                return 0
            except ValueError as exc:
                print(f"{len(terms)} terms: {exc}")
        return 1

    if a.cmd == "d105-from-w1w9":
        # D(10,5) = (u_{10,1} - i v_{10,1})/2 - (delta_{10,1} + delta_{10,9}), with the
        # 20-point vector taken from a verified rank-4 search hit on the target
        # G(10:0,...,9,123456789,...,012345678)
        hit = json.load(open(a.files[0]))
        assert hit["n"] == 10 and hit["rank"] == 4
        vecs = []
        for t in hit["terms"]:
            re, im = term_int_vector(t, 10)
            vecs.append(re.astype(complex) + 1j * im.astype(complex))
        terms = [u_par(10, 1), v_par(10, 1)] + vecs
        notes = ("chi(D(10,5)) <= 6: (u_{10,1} - i v_{10,1})/2 is the indicator of the weights "
                 "congruent to 1 mod 4, that is delta_{10,1} + delta_{10,5} + delta_{10,9}, and "
                 "the 20-point vector delta_{10,1} + delta_{10,9} has stabilizer rank 4 "
                 "(chi(W_10) = 5): the four terms are a verified hit of the annealing search on "
                 f"that vector (seed {hit['seed']}, strategy {hit['strategy']}, settings "
                 f"{json.dumps(hit['settings'], sort_keys=True)}); every one of ten probe seeds "
                 "found such a decomposition. The product form sum_j b^(j) (x) g_8 has five terms.")
        rec = make_record("D(10,5)", terms, notes,
                          "construction (parity terms) plus search (witness_search.py) for the "
                          "20-point remainder, verified exactly",
                          {"search": {k: hit[k] for k in ("strategy", "settings", "seed",
                                                          "residual", "when") if k in hit}})
        write_record(rec, a.out, "D10-5-upper-6.json")
        return 0

    only = set(a.only.split(";")) if a.only else None
    want = lambda s: only is None or s in only  # noqa: E731
    method = "construction (explicit identity), verified exactly"

    n, t92, notes92, cycles = build_d92()
    if want("D(9,2)"):
        write_record(make_record("D(9,2)", t92, notes92, method), a.out, "D9-2-upper-9.json")
    if want("D(9,3)"):
        n, t, notes = build_d93(cycles)
        write_record(make_record("D(9,3)", t, notes, method), a.out, "D9-3-upper-11.json")
    if want("D(9,4)"):
        n, t, notes = build_d94()
        write_record(make_record("D(9,4)", t, notes, method), a.out, "D9-4-upper-6.json")
    n, t102, notes102 = build_d10_2()
    if want("D(10,2)"):
        write_record(make_record("D(10,2)", t102, notes102, method), a.out, "D10-2-upper-11.json")
    if want("D(10,3)"):
        n, t, notes = build_d10_3(cycles)
        write_record(make_record("D(10,3)", t, notes, method), a.out, "D10-3-upper-11.json")
    if want("D(10,4)"):
        n, t, notes = build_d10_4(t102)
        write_record(make_record("D(10,4)", t, notes, method), a.out, "D10-4-upper-13.json")
    if want("D(10,5)"):
        n, t, notes = build_d10_5()
        write_record(make_record("D(10,5)", t, notes, method), a.out, "D10-5-upper-7.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
