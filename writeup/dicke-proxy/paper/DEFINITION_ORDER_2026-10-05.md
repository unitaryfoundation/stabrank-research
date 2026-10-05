# Definition-order pass, 2026-10-05

Rule applied: reading `main.tex` top to bottom, every symbol, macro,
notation, and named object must be defined at or before its first
occurrence, in every part of the paper. Globally understood and not
listed: standard sets, Hamming weight once introduced, O and Omega
notation, tensor powers, kets of basis states, floor, ceiling, binomial
coefficients, log_2, lim, inf, sup. A pointer to Appendix A at the first
use was accepted only for standard terms (stabilizer state, Clifford
unitary, Pauli operator, postselected map). No mathematical content,
hypothesis, constant, or label was changed; no result was reordered.
Line numbers refer to the file after the pass.

## Violations and fixes

### Abstract (1)

| line | symbol | fix |
| --- | --- | --- |
| 95 | magic state `T` named, not defined | wrote `T = |0> + e^{i pi/4} |1>` in the abstract |

### Introduction (9)

| line | symbol | fix |
| --- | --- | --- |
| 113 | Clifford unitary, Pauli operator (line 156), stabilizer state in the form used | pointer sentence to Appendix A at the first use of Clifford unitary |
| 121 | approximate rank | defined in a clause: the least rank of a vector within a fixed small distance |
| 157 | Theta(n) | not in the allowed notation; rewritten in prose (points proportional to n) |
| 171 | `a`, `q` in the display `S(5a + q) <= 3^a S(a + q)` never quantified | added "for all integers a, q >= 0 with a + q >= 1" |
| 184 | postselected preparation, postselected map (line 196) | defined in a clause with a pointer to Appendix A |
| 193 | CCZ state, used here and in Section 2.1 (item 2 of the lower-bound sketch) before its definition at the end of Section 2.1 | inline definition at the first use |
| 234 | the state `F` | defined as the face state with Bloch vector (1,1,1)/sqrt 3 |
| 260 | indicator of the edge set of a hypergraph | clause: one qubit per vertex, amplitude 1 at the characteristic string of each edge |
| 304 | `Sym_n` named only | "of permutation-invariant vectors" |

### Section 2.1 (7)

| line | symbol | fix |
| --- | --- | --- |
| 329 | `X` (Lemma 2.7), `Z` (proof of Theorem 2.9), `H` (proofs of Lemma 2.8 and Theorem 2.9), `CNOT`, `Toffoli` (Lemma 2.5), identity `1`, qubit-label subscripts: all used before Appendix A defines them | one Throughout sentence defining the Pauli matrices, the identity, H, the phase gate, CNOT(a, g) with its argument order, Toffoli, and the subscript convention |
| 334 | decomposition, optimal decomposition (used from Section 2.5 on, defined only in Appendix A) | defined in the same Throughout sentence |
| 346 | Fekete's lemma named without citation | added the citation at the first use |
| 453 | ring of Clifford+T amplitudes | identified as Z[1/sqrt 2, i] |
| 460 | generalized Dicke basis | defined in a clause with a pointer to Appendix B |
| 486 | the `H` state | written out as cos(pi/8)|0> + sin(pi/8)|1>, a Clifford image of T, with "the H state of those papers" |
| 604 | phase gate `S` collides with the spanning number `S(m)` defined in the introduction | gate renamed `\Ph = diag(1, i)` at all 21 occurrences (Sections 2.1, Appendices A, B, E, F, G) |

### Section 2.2 (1)

| line | symbol | fix |
| --- | --- | --- |
| 1021 | exponent `e` in `2^{e m}` collides with the unit strings `e_i` (and reads as Euler's number) | renamed `alpha` |

### Section 2.4 (5)

| line | symbol | fix |
| --- | --- | --- |
| 1166 | `X^a Z^b` with X-part and Z-part (proof of Lemma 2.19) | added to the subsection preamble |
| 1168 | inner product `<z, x>` over F_2 (proof of Lemma 2.22) | added to the preamble |
| 1169 | Lagrangian of a stabilizer state (proof of Lemma 2.19) | added to the preamble with its definition |
| 1172 | Iverson bracket (proof of Lemma 2.20) | added to the preamble |
| 1420 | set `S` in the proof of Corollary 2.24 while `S(m)` is live | renamed `B` |

### Section 2.5 (4)

| line | symbol | fix |
| --- | --- | --- |
| 1453 | `K_n`, `K_{a,b}` | named as the complete and complete bipartite graphs, with the sides of `K_{a,b}` |
| 1485 | set `S = {2, ..., 7}` in Theorem 2.26 and its proof in Appendix F | renamed `B` in both places |
| 1505 | `o(n^2)` | where-clause after the display |
| 1551 | `gamma(m, m) = Theta(m^2)` | `Omega(m^2)`, with the trivial bound `gamma(m, m) <= m^2` stated; equivalent |

### Section 2.6 (1)

| line | symbol | fix |
| --- | --- | --- |
| 1737 | canonical-form definition of a stabilizer state (table caption) | pointer to Appendix A |

### Section 3 (1)

| line | symbol | fix |
| --- | --- | --- |
| 1791, 1793, 1810 | `Theta(n^2)`, `Theta(m^2)` | `Omega` (the upper bounds are trivial), and the last occurrence rewritten as "quadratic in n" |

### Appendix B (3)

| line | symbol | fix |
| --- | --- | --- |
| 2300 | "has d = 3 in Equation (canonical)" while `d` is the number of qubits of the theorem being proved | "has dimension 3 in the canonical form" |
| 2379 | outcome shorthand `X^{x6} = Z^{x6} = -1`, `Z_1 = Z_2 = +1`, `X_3 = +1` | spelled out as eigenvalues |
| 2718 | `sigma in S_3` (symmetric group, reads as a spanning number) | prose: the six permutations of three elements, `W_sigma` named as the permuting unitary |

### Appendix D (1)

| line | symbol | fix |
| --- | --- | --- |
| 3172 | "admissible" hypergraph, never defined | spelled out: finite, k-uniform, at least one edge |

### Appendix E (1)

| line | symbol | fix |
| --- | --- | --- |
| 3554, 3561 | group elements `g in G_5`, `h in J_5` collide with `g_n` and `h(n)` | renamed `sigma` |

### Appendix F (7)

| line | symbol | fix |
| --- | --- | --- |
| 3736 | "admissible graph" | spelled out |
| 4030 | `h in L_w` collides with `h(n)` | renamed `P'` |
| 4096 | set `S`, `S_alpha` in Lemma F.6 | renamed `N`, `N_alpha` |
| 4263 | stabilizer ray | defined in parentheses at the first use |
| 4339 | Clifford unitary `V` collides with the isometry `V` of Section 2.2 | renamed `C_0` |
| 4340 | vectors `h_0, h_1, h_2` collide with `h(n)` | renamed `phi_0, phi_1, phi_2` |
| 4372 | "(the symmetric groups, not gates)" | now "the symmetric groups on three and four letters", since the gate is no longer `S` |

### Appendix G (2)

| line | symbol | fix |
| --- | --- | --- |
| 4494 | generator `g`, `D_g` collide with `g_n` | renamed `sigma`, `D_sigma` |
| 4545 | two-term cover `T` collides with the magic state | renamed `\mathcal{C}` |

Total: 43 violations fixed.

## Collisions

Renamed (later use renamed):

- `S`: phase gate versus spanning number `S(m)`; gate is now `\Ph`.
- Decision 2026-10-05: the phase gate keeps its letter `S` (`\Ph` expands
  to `S`), and the spanning number is the stabilizer rank extended to
  subspaces, `\chi(U)`, written `\chi(\Sym_m)` (macro `\spn{m}`).
- `Theta`: asymptotic notation (Sections 1, 2.5, 3) versus the
  postselected map `Theta` of Appendix B; the notation is gone.
- `V`: isometry of Section 2.2 versus a Clifford unitary in Appendix F;
  the latter is `C_0`.
- `h`: `h(n)` versus a group element (Appendix E), a Lagrangian element
  (Appendix F), and the vectors `h_0, h_1, h_2` (Appendix F).
- `g`: `g_n` versus group elements and a generator (Appendices E, G).
- `T`: magic state versus a two-term cover (Appendix G).
- `e`: unit strings `e_i` versus an exponent (Section 2.2).
- `S` as a set: Corollary 2.24 proof, Theorem 2.26, Lemma F.6.
- `S_3` symmetric group versus `S(3)` (Appendix B).

Noted, not renamed (introduced by an explicit "let" in a closed scope,
or distinguished by subscript or argument):

- `d`: number of qubits (Theorem 2.1 onward) versus the dimension of a
  stabilizer state in the canonical form of Appendix A.1; the one
  sentence where both readings were live (Appendix B) now says
  "dimension 3".
- `q`: the parameter of `S(5a + q)` versus `q = 2^d`; both are bound by
  "let" in their statements.
- `W`: canonical-form matrix (Appendix A) versus `W_sigma` (Appendix B).
- qubit label `g` (Lemmas 2.7, 2.8, B.3) versus `g_n`.
- `E(G)` edge set versus `E_{n, beta}` parity class.
- `S_3 x S_4` symmetric groups in Appendix F, now glossed in place.

## Checks

After every commit: `grep -i "undefined\|multiply defined" main.log`
empty, `grep -c Overfull main.log` = 0, 47 pages. The first 400 lines
were re-read at the end; no insertion uses a symbol before its
definition. Five lines longer than 80 columns (524, 1032, 1612, 1887,
and 4286) predate the pass and were not touched.

## Second pass (named-only objects)

Failure mode re-audited: naming an object counted as defining it. Scope:
abstract, introduction, Sections 2 through 8, and the captions, up to
`\appendix`. Each paper-specific object now has a formal definition (a
display or a defining sentence) at or before its first occurrence; where
Appendix A or B also defines it, the appendix sentence points back. Also
on the author's instruction, the introduction no longer carries pointer
parentheticals to Appendix A for standard objects. Line numbers refer to
the file after the pass.

| line | object | fix |
| --- | --- | --- |
| 117 | pointer "(Appendix A recalls the Pauli operators, ...)" in the introduction | removed; standard terms carry no pointer in the introduction |
| 157 | Pauli projection, named in the introduction | defined in a clause: a projector `(1 +- Q)/2` onto an eigenspace of a Hermitian Pauli operator `Q` |
| 178 | spanning number: the symbol was defined, the name attached only later | "The spanning number `chi(Sym_m)` of `Sym_m` is the least number of stabilizer states whose span contains `Sym_m`" |
| 199 | postselected map, coordinate restriction, exact postselected preparation: pointer to Appendix A only | one defining sentence replaces the pointer: composition of Clifford unitaries, stabilizer tensor factors, Pauli projectors, and coordinate restrictions (restriction defined), exact postselected preparation of `phi` from `|0^n>` and `t` magic states defined, monotonicity stated with its citation; Appendix A's sentence (line 2089) now points back |
| 328 | spanning number `chi(U)` of a subspace, named in the roadmap | defining clause added |
| 348 | uniqueness notion for decompositions ("exactly one optimal decomposition", "exactly two decompositions"), defined only in Appendix A | "two decompositions are the same when their terms agree as sets of vectors up to nonzero scalars" at the definition of decomposition; Appendix A (line 2019) points back |
| 405 | "letters" used before the alphabet was defined | rewritten as the occurrences of each element of `F_2^d` among the `m` tensor factors |
| 474 | generalized Dicke basis and letter counts, named with a prose gloss | letters, letter count `mu(x)`, and the generalized Dicke indicator `delta_mu` defined, with a display for `delta_mu`; Appendix B (line 2641) points back |
| 583 | Section 2.3 pointer for postselected maps | now points to the introduction's definition |
| 638 | injection identity and erasure identity, named after Lemma 2.9 | the injection identity stated in a clause, the four-`T` Toffoli gadget glossed, the erasure identity identified as the last clause of the lemma |
| 651 | resource wires | glossed: the wires of the copies of `T` that the map does not delete |
| 713, 819, 900 | five-block identity and lifting theorem, named in the Section 3 preamble | described in the preamble, the identity named at its display in Lemma 3.5, the theorem named in the sentence before it |
| 1044, 1091 | layer constant, named in the section title and Proposition 4.4 | name attached in the Section 4 preamble and at the definition in Theorem 4.3 |
| 1241 | odd-parity projection, used by name in Theorem 6.6 | name attached to `Pi^-_{Z^{(x)n}}` in the proof of Lemma 5.4 |
| 1420 | "exclusion computation", named in Section 5 before Section 7 | rewritten as the exhaustive computation of Section 7 that rules out a four-term decomposition of `D(7,2)` |
| 1427 | symmetry lemma, named only | its statement given in a clause with a pointer to Appendix F |
| 1508 | tile, named in the subsection title and after Theorem 6.1 | defined: a graph `G` entered into the infimum of Equation (tiling), giving `c* <= chi(G)/(2|E(G)|)`; the sixteen-edge tile identified |
| 1522 | product bound, named in Proposition 6.2 | identified as the upper bound `ceil(a/2) ceil(b/2)` |
| 1711 | exclusion computation behind Theorem 7.2 | defined in a clause |
| 1753 | "witness" in the caption of Table 2 | identified as the explicit identity listed in the column |

Total: 20 rows, 26 edits (including the three appendix back-pointers).
Page count after the pass: 48.
