# Adversarial review of the ported proof of `thm:W` (2026-10-04)

Object: the proof of Theorem `thm:W` (chi(W_n) = ceil(n/2), with the
weighted form (eq:W-weighted)) in `paper/main.tex` at commit 5bca290
(4756 lines), as ported from F. Labib, "The stabilizer rank of the W
state" (manuscript of 2026-09-21, 13 pages; `dicke-archive/references/
labib_w_state_paper.pdf`). Read line by line: the statement (lines
749-760), the subsection "The W theorem" (3054-3214: `lem:pairing`,
`lem:oddhyper`, `lem:xsparse`, the proof of `thm:W`, the proof of
Corollary `thm:linear`), the subsection "Projection separation"
(3216-3277: `lem:projsep`, `lem:overlap`), and the facts of Appendix A
they invoke (`lem:projections`, the Lagrangian, (eq:pauli),
(eq:canonical)). The second proof of the W rank through `lem:symmetry`
(Appendix E, `thm:wproduct` item 1 at k = 1) was used only to cross-check
the statement, not to patch the ported proof. Line numbers refer to
`paper/main.tex` at 5bca290; `main.tex` is untouched by this review. While
it was being written the working tree carried uncommitted edits to
`main.tex` from another session (hunks at lines 197-450, 688, 1524, and
4117 of the committed file); none of them touches the passages reviewed
here, and in that tree every line number below is shifted by +24.

Verdict: the ported proof stands on its own. Every step of the chain
`lem:projsep` -> `lem:xsparse` -> (`lem:oddhyper`, `lem:projections`) ->
recursion -> `lem:pairing` is correct, every inequality points the right
way, the one "without loss of generality" (a_n = 1 by a coordinate
permutation) is justified, and the weighted form is proved for every
m >= 1 and every zeta. The port preserves every hypothesis and every case
of Labib's Theorem 1.1, Lemma 3.4, Lemma 3.5 (specialized to L_0 = L_Z),
Lemma 3.6, and Proposition 4.1. It does not need Labib's check to be
accepted as a proof. The one false statement found is the last sentence of
`lem:overlap` and the sentence that draws on it, both about the second
layer and neither used by `thm:W` or anywhere else.

Counts: 1 ERROR (in `lem:overlap`, outside the dependency chain of
`thm:W`), 1 GAP (a one-line convention), 7 MINOR.

## Step table

| # | Lines | Claim | Verified | How |
|---|-------|-------|----------|-----|
| 1 | 3060-3065 | g_n = delta_{n,0} + delta_{n,1}; chi(g_0) = 1 on the empty register | yes, see GAP 1 | definition; the convention is consistent but outside Appendix A's scope |
| 2 | 3067-3082 | `lem:pairing`: chi(W_n) <= ceil(n/2), chi(g_n) <= floor(n/2) + 1 | yes | two points form an affine line (constant phase); ceil((n+1)/2) = floor(n/2) + 1 for both parities; pairings checked exactly for n = 1..6 (Section "Numerical checks", item 8) |
| 3 | 3084-3105 | `lem:oddhyper`: restriction to the odd hyperplane is Pi^-_{Z^n}; U maps H onto {x_n = 1} and Lambda_{n,1} onto (Lambda_{n-1,1} x {1}) u {(0,1)}; U Pi^- (delta_{n,1} + zeta|0^n>) = g_{n-1} (x) |1> | yes | Z^n|x> = (-1)^{|x|}|x>; (Ux)_n = sum_i x_i = 1 on H; e_i -> (e_i, 1), e_n -> (0, 1); |0^n> has even weight; identity checked exactly for n = 4, 5, 6 and zeta in {0, 1, 1+i, 2-i}; U is an involution so U^{-1}(g_{n-1} (x) |1>) = delta_{n,1} gives equality at zeta = 0 |
| 4 | 3085-3088 | chi(delta_{n,1} + zeta|0^n>) >= chi(g_{n-1}) for every zeta, equality at zeta = 0 | yes | `lem:projections` item 3 plus invariance of chi under a stabilizer tensor factor (Appendix A, lines 1452-1457) |
| 5 | 3129-3132 | WLOG a_n = 1 | yes | P_pi is Clifford, P_pi g_n = g_n, P_pi Q P_pi^{-1} has permuted X-part, and chi(Pi^eps_{P Q P^{-1}} g_n) = chi(P Pi^eps_Q g_n) = chi(Pi^eps_Q g_n) |
| 6 | 3132-3135 | (Q g_n)(x) = theta(x) g_n(x + a), theta(x) a fourth root of unity varying through a character | yes, see MINOR 3 | Q = lambda X^a Z^b, (X^a Z^b psi)(x) = (-1)^{<b, x+a>} psi(x + a) from (eq:pauli) |
| 7 | 3135-3141 | the only point of supp g_n with x_n = 1 is e_n, so (Q g_n)(y, 0) = theta [y = abar]; (eq:xsparse) | yes | direct; checked exactly for all (Q, eps) with a != 0 at n = 4, 5, 6 (480, 1984, 8064 pairs), theta takes all four values |
| 8 | 3141-3144 | branch abar = 0: the vector is (1/2)((1 + eps theta)|0^{n-1}> + delta_{n-1,1}); `lem:oddhyper` with zeta = 1 + eps theta gives chi >= chi(g_{n-2}) | yes | needs n - 1 >= 1; the coefficient can vanish (eps theta = -1), which is why zeta is free in `lem:oddhyper`; checked exactly (odd restriction then U lands on (1/2) g_{n-2} (x) |1>) |
| 9 | 3144-3146 | branch abar = e_k: restricting x_k = 0 removes e_k whatever its coefficient and leaves (1/2) g_{n-2} | yes | e_k is the only support point with x_k = 1; checked exactly |
| 10 | 3146-3148 | branch |abar| >= 2: restricting x_p = 0 for abar_p = 1 removes e_p and abar and leaves (1/2) g_{n-2} | yes | both have x_p = 1, no other support point does; checked exactly |
| 11 | 3148 | none of the steps increases chi | yes | `lem:projections` item 3 (restriction, Clifford, stabilizer factor) |
| 12 | 3113-3116 | `lem:xsparse` conclusion chi(Pi^eps_Q g_n) >= chi(g_{n-2}) for every Hermitian Q with a != 0 and every eps | yes | 5-11; the bound is uniform in Q, which is what the application needs (the decomposition, hence Q, is not ours to choose); at n = 4 the exact rank of Pi^eps_Q g_4 is 2 for 160 pairs and >= 3 for 320, all >= chi(g_2) = 2 |
| 13 | 3221-3237 | `lem:projsep`, first branch: all terms basis vectors => r >= |supp psi| | yes | supp psi is inside the union of r single points |
| 14 | 3231-3236 | second branch: a non-basis term has Lagrangian != {(0, z)}, so by dimension it contains (a, b) with a != 0; the Hermitian multiple Q of X^a Z^b has Q s_j = +-s_j; a sign eps kills s_j | yes | Appendix A: Lagrangian = {(0, z)} iff basis vector, both n-dimensional; Q Hermitian with Q^2 = 1 has eigenvalues +-1; `lem:projections` item 3; mechanism checked exactly on all 15 optimal decompositions of g_3 and all 15 of W_4 (every Lagrangian element with a != 0 kills its term, maps the other term to a stabilizer state or 0, leaves a nonzero target of rank exactly 1) |
| 15 | 3152-3157 | support count n + 1; chi(g_n) >= min(n + 1, chi(g_{n-2}) + 1) for n >= 2 | yes | 12-14 |
| 16 | 3160-3162 | induction from chi(g_0) = chi(g_1) = 1 gives chi(g_n) >= floor(n/2) + 1 | yes | min(n + 1, floor((n-2)/2) + 2) = floor(n/2) + 1 since floor(n/2) + 1 <= n + 1; bases: g_0 is a nonzero scalar, g_1 = |+> |
| 17 | 3162-3164 | chi(W_n) = chi(g_{n-1}) = floor((n-1)/2) + 1 = ceil(n/2) | yes | both parities checked |
| 18 | 3164-3167 | c*_1 = 1/2, infimum attained at every even s | yes, see MINOR 1 | ceil(s/2)/s = 1/2 at even s and > 1/2 at odd s; `thm:layerconst` says c*_1 = lim chi(d_{n,1})/n = inf_s |
| 19 | 3169-3174 | weighted form: class F_m, mu(m), upper bound W_m in F_m | yes | |
| 20 | 3174-3182 | restriction of Pi^eps_Q psi to x_m = 0 is (1/2)(psi_{m-1} + eps theta alpha_m |abar>) | yes | same computation as 7 with the coefficient alpha_m of e_m |
| 21 | 3182-3187 | branches: abar = 0 lands in F_{m-1} (new zeta), abar = e_k and |abar| >= 2 land in F_{m-2}; F_{m-1} restricts to F_{m-2} under x_{m-1} = 0 | yes | the alpha_i with i not in {k, m} (or {p, m}) are untouched and nonzero; the abar = 0 branch does not even need `lem:oddhyper`; needs m - 2 >= 1, i.e. m >= 3, which is where it is applied |
| 22 | 3187-3191 | |supp psi| >= m; mu(m) >= min(m, mu(m-2) + 1) for m >= 3; mu(1) = mu(2) = 1; mu(m) >= ceil(m/2) | yes | min(m, ceil((m-2)/2) + 1) = ceil(m/2) for m >= 3; 77 random weighted targets with Gaussian-integer weights and zeta in seven values, m = 3, 4, 5, all of rank >= ceil(m/2) (rank 2 excluded exhaustively at m = 5) |
| 23 | 3200-3208 | Corollary `thm:linear`: fixing x_p = 1 on a (k-1)-set leaves W_{n-k+1}, weighted in the weighted case | yes | the survivors of weight k are S u {p}, p not in S |
| 24 | 3249-3268 | `lem:overlap`, counts for k = 1 and k = 2 | yes | |a| = 2|a \ x| is forced, x holds half of supp a; checked exactly for all a != 0 at n = 4, 5, 6; also max_a |(supp g_n + a) cap supp g_n| = 2, the fact `lem:xsparse` rests on |
| 25 | 3253-3256, 3269-3272 | `lem:overlap`, last claim: Pi^-_{X_i X_j} delta_{n,2} vanishes at every weight-2 string meeting {i, j} | NO | fails at e_i + e_j; see ERROR 1 |

## ERROR

1. **`lem:overlap`, last sentence (lines 3253-3256), its proof (3269-3272),
   and the consequence drawn at lines 3274-3277.** The claim is that for
   a = e_i + e_j and Q = X_i X_j the vector Pi^-_Q delta_{n,2} vanishes at
   every string of weight 2 that meets {i, j}. It vanishes at the 2(n-2)
   strings e_i + e_l, e_j + e_l with l not in {i, j}, which is what the
   proof shows, but not at e_i + e_j: (Q delta_{n,2})(e_i + e_j) =
   delta_{n,2}(0) = 0, so (Pi^-_Q delta_{n,2})(e_i + e_j) = 1/2. The
   proof's own count "the 2(n-2) strings of weight two meeting {i, j}" is
   off by one; there are 2n - 3 such strings. Consequently the sentence at
   3274-3275, "A single projection can therefore erase all 2n - 3 edges at
   two vertices from the target", is false: it erases 2n - 4 of them and
   the edge {i, j} survives with amplitude 1/2. Checked exactly at
   n = 4, 5, 6 (killed 4, 6, 8; surviving string e_1 + e_2 in each case).
   Not used by `thm:W`; `lem:overlap` is never `\ref`'d anywhere in the
   file (its only mentions are its own label and these two passages), so
   nothing else depends on it. Fix: in the statement write "at every
   string of weight 2 that meets {i, j} in exactly one point", in the
   proof keep "the 2(n-2) strings" with that qualifier, and at 3274
   write "erase the 2n - 4 edges at two vertices other than the edge
   joining them" (or "all but one of the 2n - 3 edges").

## GAP

1. **chi(g_0) = 1 "for the empty register" (line 3061) and the base case
   of the induction (3160).** The recursion at n = 2 passes through
   `lem:xsparse` at n = 2, whose branch abar = e_1 restricts a 1-qubit
   vector to a 0-qubit one, and through `lem:oddhyper` at n = 1 (g_0).
   Appendix A opens with "Let n be a positive integer" (line 1284), so
   0-qubit vectors, 0-qubit stabilizer states, and the restriction from
   one qubit to none are outside its definitions, and `lem:projections`
   item 2 is being applied one step outside its stated range. The
   convention is consistent (the 0-qubit space is C, its stabilizer
   states are the nonzero scalars, chi of a nonzero scalar is 1), and
   the recursion is sound under it, but it is nowhere stated beyond the
   half-sentence at 3061. Two fixes, either sufficient: (a) one sentence
   in Appendix A, after (eq:chi), allowing n = 0 with C^{F_2^0} = C and
   chi(c) = 1 for c != 0, and noting that restriction and `lem:projections`
   hold verbatim; or (b) run the recursion for n >= 3 only, with bases
   chi(g_1) = 1 and chi(g_2) = 2 (the support of g_2 has three points and
   an affine flat has 2^d, so g_2 is not a stabilizer state, and the
   pairing gives 2), state `lem:xsparse` for n >= 3 and `lem:oddhyper`
   for n >= 2, and dispose of chi(W_1) = 1 directly. Option (b) also
   removes g_0 from the statement at 3061.

## MINOR

1. **Statement, line 751: "equivalently c*_1 = 1/2".** The proof shows
   only the forward direction. The converse does hold, through
   (eq:layer-twosided): c*_1 n <= chi(W_n) gives chi(W_n) >= n/2, hence
   >= ceil(n/2) by integrality, and `lem:pairing` closes it. Either
   write "hence c*_1 = 1/2" or add that one clause. Also "the infimum in
   (eq:layerconst)" names a display with three infima; say "the infimum
   over s in (eq:layerconst)".

2. **Lines 3218-3219 and 3239-3246: "rests on two lemmas ... The second
   lemma is specific to the W state", followed by `lem:overlap`.** The
   proof of `thm:W` invokes `lem:projsep` and `lem:xsparse`; it never
   invokes `lem:overlap`, and the paragraph at 3239-3246 describes
   `lem:xsparse`, not the lemma that follows it. Fix: "The second,
   Lemma `lem:xsparse`, is specific to the W state ... The counting fact
   behind it, and the reason it has no counterpart at the second layer,
   is the following." Same paragraph, "after the restriction of at most
   two coordinates": in the branch abar = 0 the second step is the
   odd-weight (affine) restriction followed by a CNOT circuit, not a
   coordinate restriction; write "after one coordinate restriction and
   one further restriction".

3. **Lines 3132-3135, "By the Pauli action (eq:pauli), (Q g_n)(x) =
   theta(x) g_n(x + a)".** (eq:pauli) gives the ket action X^a Z^z |x> =
   (-1)^{<z, x>} |x + a>; the function form (X^a Z^b psi)(x) =
   (-1)^{<b, x + a>} psi(x + a), and the Hermitian scalar lambda in
   {+-1, +-i} with Q = lambda X^a Z^b, are a one-line derivation that is
   omitted. Supply it, or state the function form once in Appendix A next
   to (eq:pauli); line 4271 uses the same step and would benefit too.

4. **"Hermitian Pauli operator" is used from line 1396 (Appendix A) and
   throughout Appendix D but defined only in the header of Appendix E
   (lines 3288-3290: theta X^u Z^v with theta chosen so that the square
   is the identity).** Move that definition to Appendix A, where
   "Pauli operators ... up to phase" is introduced (line 1296).

5. **Line 3155, "so Lemma `lem:xsparse` gives chi(g_n) >= 1 +
   chi(g_{n-2})".** Correct, but a referee will want the one sentence
   Labib has after his Lemma 3.5: the term removed, and hence Q, is
   determined by the decomposition and is not ours to choose, which is
   why `lem:xsparse` must hold uniformly over every Q with nonzero
   X-part and both signs. Add it at 3155 or after `lem:projsep`.

6. **Lines 3195-3198, "the remaining floor(n/2) terms still represent a
   copy of g_{n-2}".** Loose: the remaining terms represent
   Pi^eps_Q g_n, and it is their images under the projection and the two
   restrictions that sum to (1/2) g_{n-2}. Write "the images of the
   remaining floor(n/2) terms under the projection and two restrictions
   still sum to half a copy of g_{n-2}".

7. **`lem:xsparse` statement, lines 3123-3126, "up to a Clifford unitary
   and a stabilizer tensor factor".** Only the branch abar = 0 needs
   either; the other two branches land on (1/2) g_{n-2} exactly. Say so
   ("in the branch abar = 0, up to the CNOT circuit of Lemma
   `lem:oddhyper` and a factor |1>"), as Labib does.

## Comparison with Labib's manuscript

Preserved verbatim up to notation: Lemma 3.1 (= `lem:pairing`, including
the recursive remark's content being dropped), Lemma 3.4 (= `lem:oddhyper`,
same U, same H, same gamma/zeta parameter and the same explanation of why
it is there), Lemma 3.6 (= `lem:xsparse`, same three branches, same
WLOG, same theta), the proof of Theorem 1.1 (= proof of `thm:W`, same
recursion and bases), Proposition 4.1 (= the weighted form, same class
F_m, same mu(m), same three branches, same recursion for m >= 3), and
Remark 3.7's first sentence (= lines 3195-3198).

Differences, all justified or harmless:

- `lem:projsep` is Labib's Lemma 3.5 specialized to L_0 = L_Z. Labib
  states it for an arbitrary Lagrangian L_0 with supp_{L_0} psi (the
  support in the orthonormal basis attached to L_0) and the minimum over
  q not in L_0. The port keeps exactly the case used. The sentence
  "target-independent" (3219) is right for both forms. Nothing lost for
  the paper.
- Labib's theta is written out, i^{a.b} (-1)^{b.(y + abar, 1)}, which
  evaluates to i^{a.b} (-1)^{b_n}; the port says "a fourth root of
  unity depending on x only through a character" and then fixes it at
  (abar, 0). Equivalent; the port is slightly less explicit (MINOR 3).
- Labib's Theorem 1.2 (the Clifford-invariant class (gamma + sum alpha_i
  P_i)|s> for commuting Paulis independent modulo the Lagrangian of s),
  its Lemma 4.2 (Witt extension to a Clifford with C X_i C^dagger = +-P_i),
  Remark 3.2 (recursive upper bound), Example 3.3 (an optimal
  decomposition of W_4 by two quadratic-phase terms on the odd 3-flat),
  Proposition 3.8 (dual certificates), Section 5 ("linearity is
  necessary": 1_{E_n} is a pointwise function of 2 ceil(log_2 n)
  stabilizer states, so restriction-type methods cannot pass O(log n)
  on W_n), Proposition 1.5 (F_2 depth-three analogue), and Proposition
  1.6 (approximate rank) are not ported. The paper claims none of them,
  and `thm:W` does not depend on them. Whether to carry Theorem 1.2 (the
  class is the Clifford orbit of the weighted W vectors, so it adds
  nothing to the rank statement but states the invariance) is a merge
  decision for the TODO at 781 and 3057, not a correctness issue.
- Labib's (P2) notes that an affine-hyperplane restriction is a Pauli
  projector followed by an affine Clifford; the port proves the one
  instance it needs inside `lem:oddhyper`. Fine.
- Labib's Figure 1 (the two coordinate-restriction cases at n = 3) is
  not ported; the prose carries the same content.
- The port adds the k = 2 overlap counts and the X_i X_j claim to
  `lem:overlap` as motivation for the second layer. These are not in
  Labib's W paper (his Section 8 only says the translate overlaps in
  Theta(n) points); the added last claim is the one false statement
  (ERROR 1).

No step of the port is weaker than Labib's at the point where it is
used, and none is stronger.

## Numerical checks

Exact arithmetic throughout (Gaussian integers in integer arrays, no
floating point; candidate pairs re-verified by Gaussian elimination over
Q(i)). Script kept in the session scratchpad, 100 s on a laptop.

1. Dictionaries. Every stabilizer state on n <= 5 qubits was built once
   from the canonical form (eq:canonical) (echelon basis, reduced x_0,
   l in Z_4^d, cross terms q_{ij}): 6, 60, 1080, 36720, 2423520 states,
   matching (eq:count), all distinct up to phase.
2. Ranks. A rank-2 search by quotienting out the target (two states span
   psi iff their images in C^N / span(psi) are parallel; exact canonical
   form by conjugate of first entry and gcd):
   chi(W_1) = chi(W_2) = 1, chi(W_3) = chi(W_4) = 2 (6 and 15 optimal
   decompositions, matching the counts at line 4332), chi(W_5) >= 3
   (rank 2 excluded against the full dictionary), chi(g_1) = 1,
   chi(g_2) = chi(g_3) = 2 (6 and 15 decompositions), chi(g_4) >= 3,
   chi(g_5) >= 3. With `lem:pairing`: chi(W_5) = chi(g_4) = chi(g_5) = 3,
   as claimed. For n = 6: the restriction x_6 = 0 maps W_6 to W_5, so
   chi(W_6) >= 3, and the pairing gives chi(W_6) = 3; a full rank-2
   search on six qubits (3.15 x 10^8 states) was not run.
3. Weighted form. 77 targets zeta|0^m> + sum alpha_i |e_i> with random
   nonzero weights in Z[i] (moduli up to 3) and zeta in {0, 1, 2, 1+i,
   1-i, i, 3+2i}, m = 3, 4, 5: every rank >= ceil(m/2); at m = 5 rank 2
   is excluded exhaustively for all 21. The four vectors the abar = 0
   branch produces at m = 4, (1 + eps theta)|0^4> + delta_{4,1} with
   1 + eps theta in {0, 2, 1+i, 1-i}, have ranks 2, >= 3, >= 3, >= 3.
4. `lem:oddhyper`. U Pi^-_{Z^n}(delta_{n,1} + zeta|0^n>) = g_{n-1} (x)
   |1> for n = 4, 5, 6 and zeta in {0, 1, 1+i, 2-i}; U^{-1}(g_{n-1} (x)
   |1>) = delta_{n,1}.
5. `lem:xsparse`. For every (a, b) with a != 0 and both signs at
   n = 4, 5, 6 (480, 1984, 8064 pairs): Pi^eps_Q g_n != 0; after moving
   a nonzero coordinate of a to position n, the restriction to x_n = 0
   equals (1/2)(g_{n-1} + eps theta |abar>) with theta a fourth root of
   unity (all four occur); the branch abar = 0 (128, 320, 768 cases)
   lands on (1/2) g_{n-2} (x) |1> after the odd restriction and U, the
   branches abar = e_k (192, 640, 1920) and |abar| >= 2 (160, 1024,
   5376) land on (1/2) g_{n-2} after one coordinate restriction. At
   n = 4 the exact rank of Pi^eps_Q g_4 is 2 in 160 cases and >= 3 in
   320, never below chi(g_2) = 2.
6. `lem:projsep`. On all 15 optimal decompositions of g_3 and all 15 of
   W_4: none consists of basis vectors only; the chosen non-basis term
   has a Lagrangian of 2^n points, of which 72 (g_3, total over the 15)
   and 144 (W_4) have nonzero X-part; every such Q, with the sign that
   kills the term, maps the other term to a stabilizer state or zero and
   leaves a nonzero projected target of rank exactly 1 = chi(g_1).
7. `lem:overlap`. The k = 1 and k = 2 counts hold for all a != 0 at
   n = 4, 5, 6, and max_a |(supp g_n + a) cap supp g_n| = 2. The last
   claim fails at e_i + e_j (ERROR 1): killed 2n - 4, surviving 1.
8. `lem:pairing`. The pairing identities for delta_{n,1} (ceil(n/2)
   terms) and g_n (floor(n/2) + 1 terms) hold for n = 1..6, each term a
   dictionary state for n <= 5.

The symmetry-lemma proof (Appendix E, `thm:wproduct` item 1 at k = 1)
gives the same bound ceil(m/2) for the same class F_m, consistent with
the statement; it was not used above.
