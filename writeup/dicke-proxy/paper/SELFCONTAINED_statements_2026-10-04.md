# Self-contained statements in `main.tex`, 2026-10-04

Rule applied (author's, verbatim): "Theorem statements should define
the variables that they use." Model: `thm:universal` as of commit
6bb6e4c. Treated as globally understood and not re-introduced: chi,
tensor powers, kets, F_2^n, |x|, ceil and floor, binomials, O and
Omega, Stab_n, Sym_n, the identity, X, Y, Z, H, S. Terms defined in
Appendix A and used as words (stabilizer state, non-stabilizer state,
decomposition, optimal, postselected map, restriction, Clifford
unitary, Hermitian Pauli operator, Lagrangian) are not symbols and were
left as words.

Every theorem-like environment in the file was checked (59). The
following 54 were changed; the symbols listed are the ones now
introduced inside the statement. No mathematical content, hypothesis,
constant, or label changed. Where a symbol is introduced "by
Equation (N)", the statement names the display that defines it.

| label | kind | symbols introduced in the statement |
|---|---|---|
| thm:equivalence | theorem | T, d_{n,k}, S(m), c_psi, c_T, c_sym |
| cor:quadratic | corollary | T |
| prop:ccz | proposition | ccz, T, d_{n,k}, h(n), c_psi, c_T, c_ccz, c_sym (eq:csym) |
| thm:transfer | theorem | d_{n,k}, T, h(n) |
| cor:transfer | corollary | d_{n,k}, T |
| thm:spanning | theorem | S(U) |
| prop:submult | proposition | S(m) |
| cor:middle | corollary | d_{n,k}, S(m), T |
| lem:small | lemma | S(m) |
| lem:fiveblock | lemma | A_p (via y_{p,beta} of eq:slots), V, M_5, phi_z |
| thm:lift | theorem | A_p (eq:omegas), J_1, J_2, J_3, S(m) |
| cor:finite | corollary | S(n) |
| cor:csym | corollary | c_sym (eq:csym), c_T, T |
| cor:pascal | proposition | d_{n,k} |
| thm:layerconst | theorem | d_{n,k}, hypergraph H, E(H), chi(H), eff_k(H) (c*_k already defined in the statement) |
| prop:records | proposition | c*_k (eq:layerconst), K^{(3)}_7 |
| thm:W | theorem | w_n, c*_1 (eq:layerconst), e_i |
| thm:linear | corollary | d_{n,k} |
| thm:tile16 | theorem | E(G), chi(G), e_i, 1_A, c* (eq:tiling), d_{n,2} |
| prop:gamma-small | proposition | gamma(a,b) (eq:gamma), delta_{3,1} |
| prop:bipartite | proposition | d_{n,2}, gamma(a,b) (eq:gamma) |
| thm:sandwich | theorem | gamma(a,b), c** (eq:gamma), c* (eq:tiling) |
| thm:wproduct | theorem | w_n, gamma(a,b) (eq:gamma), e_i, f_j, psi_{a,b} (eq:target) |
| thm:table | theorem | d_{n,k} |
| thm:d72 | theorem | delta_{7,2}, d_{7,2} |
| cor:propagate | corollary | d_{n,k} |
| conj:quarter | conjecture | gamma(a,b), c** (eq:gamma) |
| lem:projections | lemma | Pi^epsilon_Q, epsilon in {+1,-1} |
| prop:sym | proposition | u_{n,k}, v_{n,k} (eq:uv), d_{n,m} (eq:dicke) |
| prop:cpsi | proposition | T |
| lem:inject | lemma | T, omega, T_a |
| lem:toffoli | lemma | T, ket + |
| lem:weight | lemma | h(n) |
| lem:sector | lemma | f(a,b) (eq:f), delta_{6,k} |
| lem:toccz | lemma | delta_{6,k}, ccz (eq:ccz) |
| lem:round | lemma | ccz (eq:ccz), T |
| thm:converse | theorem | T, ccz (eq:ccz), c_psi, c_T (eq:cpsi) |
| thm:upper-d | theorem | d, q, M_{m,d}, delta_mu, psi^mu, Sym_m(C^q), T, h(m), c_psi, c_T (eq:cpsi) |
| lem:parity | lemma | M_{m,d} (letter count), mu(x), L_mu |
| lem:paulitest | lemma | P_n |
| lem:transitive | lemma | P_n |
| lem:moments | lemma | D, N_n |
| lem:projsep | lemma | supp, Pi^epsilon_Q |
| lem:pairing | lemma | w_n, g_n |
| lem:oddhyper | lemma | delta_{n,1}, w_n, g_{n-1} |
| lem:xsparse | lemma | g_n, Pi^epsilon_Q |
| prop:exact | proposition | w_n, d_{n,k} (eq:dicke) in (b); M_5, CZ_{ij} in (c) |
| lem:block33 | lemma | L, R, r_A, w_A, delta_A, e_A, r_B, w_B, delta_B, f_B (new numbered display eq:blockvectors), gamma(3,6) |
| lem:symmetry | lemma | Pi^epsilon_Q |
| lem:fiber | lemma | Q, epsilon, w, Fib(w,Q,epsilon) (eq:fiber) |
| lem:two | lemma | G_v (as Q'v != +-v), Pi^{epsilon'}_{Q'}, Fib (eq:fiber) |
| lem:param | lemma | S (union of supports) |
| prop:search | proposition | supp, Fib (eq:fiber), Two (the procedure in the preceding paragraph), Pi^epsilon_Q |
| thm:rank4 | theorem | delta_{7,2}, d_{7,2} |

Unchanged, already self-contained: thm:universal, lem:erase,
lem:reduction, lem:slice, lem:quotient.

Structural change made for the rule: the four block vectors of
Appendix F, previously defined in prose, now sit in the numbered
display `eq:blockvectors` so that `lem:block33` can point to one
display instead of restating eight definitions.

One symbol could not be introduced by a display: the procedure `Two`
of Appendix F.4 is defined in a prose paragraph (no display), so
`prop:search` describes it in a clause ("the procedure defined above,
which returns the two-term decompositions of its argument into
independent stabilizer states").
