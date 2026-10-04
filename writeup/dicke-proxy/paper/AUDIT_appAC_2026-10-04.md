# Audit of Appendices A, B, C and the Section 2 statements they prove

File: `main.tex` (4326 lines), 2026-10-04. Read-only audit; nothing edited.
Line numbers refer to `main.tex` at the time of the audit.

Method. Every statement was compared between Section 2 (lines 281-624) and
its appendix proof; every proof was read line by line. Every identity that
can be computed was recomputed independently, in exact arithmetic (sympy
over Q(omega) or Q[x]) or by exhaustive enumeration, by two scripts in the
session scratchpad (`audit1.py`, `audit2.py`):

- lem:toffoli exponent identity on all 8 bit triples, and the full
  postselected circuit (7 wires, symbolic three-qubit input, three
  injections, H, S, CNOT, X-projector): output is exactly
  (1/sqrt 2)(Toffoli psi) tensor |+>.
- lem:weight carry-save circuit as a reversible classical circuit on every
  input for n = 1..14: digits correct, Toffoli count n - h(n), half adders
  exactly at the zero bits of n; full-adder truth table.
- lem:sector symbolically in a, b; lem:toccz, lem:and, lem:round exactly
  over Q(omega) (lem:round with no scalar, as claimed).
- lem:fiveblock: rank of the six slot vectors, the three identities
  eq:omegas with normalized H, and eq:fiveblock on all 32 amplitudes over
  Q[x]; thm:lift eq:expanded at (a, q) = (1, 1) and (2, 0) over Q[x].
- lem:parity injectivity and the count binom(m+q-1, q-1) for d <= 3,
  m <= 4.
- eq:design and eq:moments at n = 1, 2 by enumerating the 6 and 60
  stabilizer states from the canonical form eq:canonical (counts match
  eq:count); kappa_1 = 1/2, kappa_2 = 1, kappa_3 = 3.
- Numerical constants of cor:finite and cor:csym; N_4, N_5.

All computations agree with the paper. No ERROR and no substantive GAP was
found. The findings below are reference mismatches and readability points.

## Appendix A (Conventions), lines 1125-1559

| Statement | Lines | Verdict |
|---|---|---|
| Machine-checked list, item 3 | 1149-1156 | MISMATCH (minor). The inequality chi(T^(2k+1)) <= 2 chi(psi^(6k)) is attributed to "Theorem thm:equivalence"; it is Theorem thm:converse (line 1965) and the single-qubit lower bound of Theorem thm:universal. Also `f(a, b)` is used here (line 1153) before its definition at eq:f (line 1757); say "with f as in Equation eq:f". |
| Canonical form eq:canonical, phase eq:phase | 1190-1217 | VERIFIED (standard; consistent with each other: diagonal terms of q absorbed into l mod 4). |
| Count eq:count, values at n = 4, 5 | 1218-1224 | VERIFIED (36720, 2423520 recomputed). |
| Hadamard gate H | 1239 | UNCLEAR. H is introduced without saying it is normalized; the normalization is announced only at line 1777 ("in the rest of this appendix"), yet lem:toffoli (line 1653, "H maps to sqrt 2 |ab>") and eq:omegas (A_1 = 4 H^(x5) V H, verified only with normalized H) already need it. State once here that H = (X+Z)/sqrt 2. |
| Subadditivity eq:subadd, Clifford invariance | 1288-1297 | VERIFIED. |
| lem:projections | 1310-1359 | VERIFIED. Item 1: the index-2 subgroup plus epsilon Q generates 2^n operators fixing Pi s (Q Pi^eps_Q = eps Pi^eps_Q). Item 2: the kernel of the p-th-component map has 2^(n-1) elements since +-Z_p is in the group. Item 3 immediate. |
| Postselected maps; tensoring with a stabilizer state preserves chi | 1361-1372 | VERIFIED. |
| Dicke notation, slices, parity vectors u, v | 1374-1443 | VERIFIED. |
| prop:sym | 1445-1494 | VERIFIED (t_{n,k} coefficient (1+(-1)^j)/2; the small-case consequences for (4,2), (5,2), (6,3), (6,2), (7,3), (8,4), (8,3) follow, the last using chi(w_8) = 4 from Section 4). |
| Spanning number definition | 1496-1505 | VERIFIED. |
| prop:cpsi | 1507-1553 | VERIFIED, with one UNCLEAR: the statement lists only c_{Pi psi} <= c_psi, but the proof of Theorem thm:universal (line 2387-2388) cites this proposition for the per-m inequality chi(psi^(m)) >= chi((Pi psi)^(m)), which is proved in the body (line 1545-1551) and not stated. Add it to the statement. |

## Appendix B (transfer and equivalence), lines 1561-2488

| Statement | Section 2 lines | Appendix lines | Verdict |
|---|---|---|---|
| lem:inject | - | 1568-1586 | VERIFIED (no scalar; S^dag T gives T^dag). |
| lem:erase | - | 1588-1607 | VERIFIED. |
| lem:toffoli | - | 1609-1661 | VERIFIED by exact simulation (scalar 1/sqrt 2). UNCLEAR: the statement promises the output "tensor |000>" on the three injection ancillas, but the proof removes them with the <0| of lem:inject, so the output register has four qubits, not seven. Either say the ancillas are deleted or realize the injection with a Z-projector. Also uses normalized H before line 1777 (see Appendix A). |
| lem:weight | - | 1663-1710 | VERIFIED by exhaustive simulation n <= 14 (n - h(n) Toffolis; m_j = floor(n/2^j); a half adder at level j < ell exactly when bit j of n is 0; fresh wires n + (n - h(n)) = O(n)). |
| thm:transfer | 434-442 | 1712-1744 | VERIFIED. Statement identical. n = 1 gives chi(D_{1,k}) <= chi(T^(0)) = 1, consistent with the n = 0 convention. |
| cor:transfer | 444-450 | 1746-1750 | VERIFIED (n = floor(m/4) >= m/4 - 1). |
| f(a,b), single-qubit stabilizer states, chi(ccz) = chi(T) = 2 | - | 1754-1775 | VERIFIED. UNCLEAR (line 1770-1774): eq:phase is written in the affine coordinates y, while the argument reads r as a function of x; add that for full support x = x_0 + W y is an affine bijection of F_2^3, which preserves the degree bound. |
| lem:sector | - | 1780-1812 | VERIFIED symbolically. |
| lem:toccz | - | 1814-1854 | VERIFIED exactly. UNCLEAR: "drops the fixed factor" is not one of the four generators of a postselected map (line 1361); say it is the restriction of that wire to 0 (scalar 1/2). The relabeling of qubits 4,5,6 as 1,2,3 for H_1 CNOT(1,3) CNOT(1,2) is implicit. |
| eq:Xipsi | - | 1856-1868 | VERIFIED (f/(2 sqrt 2)). |
| lem:and | - | 1870-1921 | VERIFIED exactly, both equalities. UNCLEAR: V here collides with the isometry V of lem:fiveblock (Section 2 line 522, Appendix C); rename one. |
| lem:round | - | 1932-1963 | VERIFIED exactly, no scalar. The gate list is the inverse of the last six gates of V, then T_g^dag by injection, then the inverses of the first two, as stated. |
| thm:converse | 322-324 (single-qubit case of thm:universal) | 1965-2024 | VERIFIED. k = ceil((m-1)/2) gives 2k+1 >= m and 6k <= 3m; k = 0 is the trivial case chi(T) = 2 <= 2. |
| thm:upper-d item 1 | 383-386 | 2087-2128 | VERIFIED (partition, transitivity of block permutations, binom(m+q-1,q-1) <= (m+1)^(q-1), psi^(m) = sum psi^mu delta_mu). |
| lem:parity | - | 2135-2168 | VERIFIED; injectivity recomputed for d <= 3, m <= 4. UNCLEAR: "the space of rational functions on F_2^d" (line 2159) means Q-valued functions on F_2^d; "rational functions" reads as a field of fractions. |
| thm:upper-d items 2, 3 | 306-317 (eq:upper-d) | 2170-2223 | VERIFIED. Statement eq:upper-d matches item 3 exactly (binomial, exponent 4(q-1)(m-h(m))). The d = 1 finite form (m+1) chi(T^(4m)) matches. |
| Pauli strings, lem:paulitest | - | 2225-2265 | VERIFIED (g^2 = I forces g = +-P; tr rho^2 = 1 forces exactly 2^n strings with expectation +-1; Cauchy-Schwarz; closure of G). |
| lem:transitive | - | 2267-2282 | VERIFIED (H S^dag conjugates Y to Z; CNOT(i -> i_0) conjugates Z_i Z_{i_0} to Z_{i_0}; no signs). |
| eq:design (3-design, external) | 393-397 | 2284-2298 | VERIFIED in the form used, including the normalization N_n/D_3 (traces), and checked numerically at n = 1, 2. |
| lem:moments | - | 2300-2330 | VERIFIED; the six permutation contributions and 6 D_3 = D(D+1)(D+2) recomputed; kappa_1, kappa_2, kappa_3 correct; identity checked numerically at n = 1, 2 on random a, b. |
| lem:reduction | 391-397 | 2332-2370 | VERIFIED. p_a - p_b = <psi|P psi> in (0,1) in modulus, so p_a p_b > 0 and the right side of eq:moments is nonzero; f(v_0,v_1) = 0 forces the summand to vanish. d = 1 uses the 0-qubit convention. |
| thm:universal | 306-325 | 2372-2398 | VERIFIED. All three displays and the d = 1 constants match. UNCLEAR: for m = 1, 2 the proof applies Theorem thm:converse with n = floor(m/3) = 0, outside its stated range m >= 1; the claim chi(psi^(m)) >= 1/2 is then trivial, say so. See also the prop:cpsi note above. |
| thm:equivalence | 336-356 | 2421-2481 | VERIFIED: (a) <=> (c), (a) <=> (b) (m = floor((t+4)/8) gives 8m-4 <= t and m >= (t-4)/8), (a) => (e) => (d) => (a), and the quantitative chain c_T/3 <= c_psi <= c_sym <= 4 c_T, including psi proportional to |1>. |
| cor:quadratic | 358-367 | 2483-2487 | VERIFIED given the cited bound chi(T^(n)) = Omega(n^2/log^2 n) of mehraban2024quadratic and gosset2026state, which was not checked here; confirm the power of the logarithm against the sources before submission. |

## Appendix C (spanning number), lines 2489-2711

| Statement | Section 2 lines | Appendix lines | Verdict |
|---|---|---|---|
| thm:spanning | 473-482 | 2492-2513 | VERIFIED. The r-element padding is available since r < S(U) <= 2^m <= |Stab_m|; U = {0} is trivially consistent. |
| prop:submult | 484-489 | 2515-2529 | VERIFIED. |
| cor:middle | 491-498 | 2531-2548 | VERIFIED (restriction of delta_{2m,m} to m-k ones and k zeros leaves delta_{m,k}). |
| lem:small | 500-503 | 2550-2560 | VERIFIED (Vandermonde on z in {0,1,i,-1,-i}; dimension lower bound). |
| Slot vectors, A_p, L_p, V, K_5, Clifford isometry | 505-532 | - | VERIFIED. UNCLEAR: e_1, e_2, e_3 of eq:slots collide with the unit strings e_j of Appendix A (line 1172), which lem:toccz uses as e_3, ..., e_6 (line 1825); rename the slot vectors. |
| lem:fiveblock | 534-553 | 2562-2631 | VERIFIED exactly: basis (rank 6), eq:omegas with normalized H, K_5 parities (0,0,1,1,0,0), eq:fiveblock on all 32 amplitudes, and the stabilizer-preservation paragraph. |
| thm:lift | 555-576 | 2633-2678 | VERIFIED; eq:expanded checked over Q[x] at (a,q) = (1,1), (2,0); coefficient comparison and the count 3^a r are correct; a = 0 and q = 0 are covered. |
| cor:finite | 578-581 | 2680-2687 | VERIFIED (2 <= 2.309, 3 <= 3.039, 4 <= 4, 5 <= 5.264; S(n+4) <= 3 S(n)). |
| cor:csym | 583-592 | 2689-2704 | VERIFIED (log2(3)/4 = 0.39624; 4 x 3^(-3/4) = 1.7548 < 1.755; middle-layer and c_T <= c_sym forms). |

## Summary

| Verdict | Count |
|---|---|
| VERIFIED | 43 (8 of them carry an UNCLEAR note) |
| ERROR | 0 |
| GAP | 0 |
| MISMATCH | 1 (App A machine-checked item 3 points to thm:equivalence instead of thm:converse / thm:universal) |
| UNCLEAR | 10 findings (H normalization placement; lem:toffoli ancilla wording; chi(ccz) coordinates; lem:toccz "drops the factor"; V name collision; e_j name collision; "rational functions"; prop:cpsi per-m inequality not in statement; thm:converse applied at n = 0; f(a,b) used before definition) |

Rows audited: 11 in Appendix A (including the machine-checked list, the H
convention, and the convention paragraphs), 24 in Appendix B, 10 in
Appendix C, 45 in all, with each Section 2 statement folded into its
appendix row.
