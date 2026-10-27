"""Controls for indecomp.py: dictionary counts, the Galois split, the change
of frame, letters_in (flats) against the dictionary, and the statistics on
the stored rank-4 decompositions of |H>^4.

Usage: test_tools.py
"""

from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indecomp as ic  # noqa: E402
from common import target as repo_target, term_vector  # noqa: E402


def from_repo_frame(v, m):
    C = np.linalg.inv(ic.repo_clifford())
    out = np.asarray(v, dtype=complex).reshape((2,) * m)
    for q in range(m):
        out = np.moveaxis(np.tensordot(C, out, axes=([1], [q])), 0, q)
    return out.reshape(-1)


def main():
    # dictionary counts
    for n in (1, 2, 3, 4):
        D = ic.stab_dictionary(n, verbose=True)
        idx = ic.dict_index(D)
        assert len(idx) == D.shape[0], "duplicate states up to phase"
    D4 = D
    # Galois split and frame
    for m in (1, 2, 3, 4, 5):
        E, O = ic.galois_plane(m)
        v = ic.target_T(m)
        assert np.linalg.norm(2 ** (m / 2) * v - (E + ic.W8 * O)) < 1e-12
        h = ic.to_repo_frame(v, m)
        t = repo_target("qubit_H", m)
        assert abs(abs(np.vdot(h, t)) - 1) < 1e-10, "frame mismatch"
    print("Galois split and frame: ok")
    # letters_in via flats vs dictionary, for the spans of stored decompositions
    with open(os.path.join(ic.ROOT, "research", "constructions", "data", "qubit_H_m4_rank4.json")) as f:
        rec = json.load(f)
    m = 4
    v = ic.target_T(m)
    nmatch = 0
    t0 = time.time()
    stats_rows = []
    for di, dec in enumerate(rec["decompositions"]):
        terms = [from_repo_frame(term_vector(t, 2, m), m) for t in dec]
        B = ic.orth_basis(terms)
        assert ic.in_span(v, B, 1e-7)
        E, O = ic.galois_plane(m)
        assert ic.in_span(E, B, 1e-7) and ic.in_span(O, B, 1e-7), "Galois plane not in span"
        hits = ic.letters_in_dict(B, D4)
        flats = ic.letters_in(B, m)
        keys_d = {ic.vec_key(x) for x in ic.decode(D4[hits])}
        keys_f = {ic.vec_key(x) for x in flats}
        assert keys_d == keys_f, (di, len(keys_d), len(keys_f))
        nmatch += 1
        L = ic.decode(D4[hits])
        st = ic.dictionary_stats(L, m, with_R2=(L.shape[0] <= 12), time_limit=60)
        stats_rows.append((di, st))
        print(f"dec {di}: rank {st['rank']} letters {st['nL']} s {st['s']} sizes {st['comp_sizes']} "
              f"t {st.get('t')} t_i {st.get('t_per_component')} R1 {st.get('R1')} R2 {st.get('R2')} "
              f"F1 {st.get('F1', 0):.4f} F12 {st.get('F12', 0):.4f} g2 {st.get('g2', float('nan')):.4f}",
              flush=True)
    print(f"letters_in agrees with the dictionary on {nmatch} spans ({time.time() - t0:.1f}s)")
    # the Galois plane itself and its letters at m = 1..5
    for mm in (1, 2, 3, 4, 5):
        E, O = ic.galois_plane(mm)
        B = ic.orth_basis([E, O])
        ls = ic.letters_in(B, mm)
        print(f"Pi_{mm}: {len(ls)} letters")
    # witness term round trip
    x = ic.decode(D4[hits[0]])
    term = ic.witness_term(x, m)
    back = term_vector(term, 2, m)
    assert abs(abs(np.vdot(back, ic.to_repo_frame(x, m))) - np.linalg.norm(x)) < 1e-9
    print("witness round trip: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
