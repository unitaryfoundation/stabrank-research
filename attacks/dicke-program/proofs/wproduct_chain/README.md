# Slice-and-lift chain certificates for the W-product lists

Date: 2026-10-04. Companion to the paper's Appendix F (proof of the
W-product theorem, item 4) and to `../structured_rank/`.

Two exact enumerations, both complete by Lemma lem:slice (item 4) and
the quotient lemma lem:quotient of the paper, with no step whose
completeness is unproved. Every decision is an integer equality or an
exact solve over Q(i); modular arithmetic (p = 10^9 + 9, i mapped to a
square root of -1) only generates candidates, and every candidate is
confirmed exactly. Interpreter: `uv run --with numpy python`, laptop at
nice 19 with two threads.

## Files

- `stabchain.py`: dictionaries S_n by the canonical form (counts checked
  against N_n), exact Q(i) solves, the quotient enumeration of optimal
  decompositions (`enumerate_decs`, any rank; `enumerate_decs4_fast`,
  rank 4, batched over the second subset element), slices, Clifford
  rotations, Pauli lift options.
- `chain23.py`: the complete list of four-term decompositions of
  g_2 (x) g_3 (qubits 1,2 = g_2, qubits 3,4,5 = g_3, qubit 1 least
  significant). Rotation H S^dagger on qubit 5 and H on qubit 2; the
  slice of the slice (qubit 5 at 0, then qubit 2 at 0) is
  phi_2 = (2|0> + |1>) (x) ((1-i)|00> + |01> + |10>), of rank 4
  (ranks 1, 2, 3 excluded exhaustively), so every four-term
  decomposition is an all-visible lift of an all-visible lift of an
  optimal decomposition of phi_2.
- `verify22.py`: independent enumeration of the minimal four-term
  decompositions of g_2 (x) g_2 (excess one). Rotation H S^dagger on
  qubit 4; the slice a = g_2 (x) ((1-i)|0> + |1>) has rank 3 with
  exactly 2 optimal decompositions. Cases: (A) three visible terms plus
  one invisible term, (B) four visible independent terms (all
  independent four-term decompositions of a by the quotient method),
  (C) four visible terms spanning three dimensions (an optimal triple
  plus a fourth state in its span, including repeats; the free
  coefficient is pinned because independence of the lifted terms forces
  the kernel combination of the lifts to be nonzero).
- `scan23.py`: the scan of single-qubit stabilizer contractions of
  g_2 (x) g_3 that found the rank-4 three-qubit slice.
- `test_fast.py`: agreement of the batched and the plain quotient
  enumerators on the first three first-states of both bases (623 and
  6,068 decompositions, identical sets).

## Results

| record | content | sha256 of the file |
|--------|---------|--------------------|
| `results/chain23_record.json` | 41,349 optimal decompositions of phi_2; 11,520 of phi_1 (33^4 lifts each); 11,208 four-term decompositions of g_2 (x) g_3 (65^4 lifts each), identical as a set of term sets to `../structured_rank/results/oneup_gg_2_3.json`; every decomposition re-verified by an exact solve; 381 s | 4931962e713c510dd1452712e6fcd856b0341391537ddc7064f5a717b2f6f437 |
| `results/verify22_record.json` | 16,080 minimal four-term decompositions of g_2 (x) g_2 (case A 192, case C 36, case B 15,852 from 42,600 bases), identical as a set to `../structured_rank/results/alldec4_gg_2_2.json`; 345 s | 30ea1d0e7bf86e3b20c64109e9d66ab762f37ac742bdcc5b172f481ed3ba2a3b |

Each record also carries an internal `sha256` of its own content
(chain23: ac993d91271aa1ca..., verify22: 4574f1c02140331c...). Logs:
`results/chain23.log`, `results/verify22.log`, `results/scan23.log`.

Consequence: the completeness of the (3,4) list, and hence of the (4,4)
list and the bounds gamma(3,5) >= 5, gamma(3,6) >= 5, gamma(4,5) >= 5,
no longer rests on the rank-4 projection search or on AllDec(g_2 (x)
g_2, 4); those two earlier enumerations are confirmations.
