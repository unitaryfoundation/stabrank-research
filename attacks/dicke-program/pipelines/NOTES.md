# Stabilizer rank of Dicke states

Private working notes for a possible collaboration paper. Not for the
board, the site, or `bounds/`. Everything below was computed on 2026-09-23
on a laptop within about 55 CPU-minutes; scripts and data are in this
directory (section 4).

Notation. For an n-bit string x, |x| is its Hamming weight. The Dicke state
D(n, k) is the normalised indicator of the strings of weight k, and
W_n = D(n, 1). The stabilizer rank chi(psi) is the least number of n-qubit
stabilizer states whose span contains psi. The stabilizer extent xi(psi) is
the least value of (sum_j |c_j|)^2 over decompositions psi = sum_j c_j s_j
into stabilizer states. X^n, Z^n, S^n denote the n-fold tensor powers of the
single-qubit gates, K_n = prod_{i<j} CZ_{ij} is the product of all CZ gates,
and C(n, k) is the binomial coefficient.

## 1. Literature

Public sources only: arXiv abstracts and full texts (read by PDF or HTML
extraction), journal pages, and web search. Semantic Scholar returned HTTP
429 on every query, so coverage there is unverified. "Full text" means the
relevant theorem was read in the paper; "abstract" means only the abstract
was checked.

| Paper | arXiv | Venue, year | What it says about W or Dicke states | Checked |
|---|---|---|---|---|
| Labib, Stabilizer rank and higher-order Fourier analysis | 2107.10551 | Quantum 6, 645 (2022) | Nothing specific. No occurrence of Dicke, W state, symmetric, permutation, Hamming, or GHZ. Main result: chi of n-fold qudit magic states is Omega(n) in every prime dimension. | full text |
| Peleg, Shpilka, Volk, Lower bounds on stabilizer rank | 2106.03214 | Quantum 6, 652 (2022); ITCS 2022 | Nothing on W or Dicke. Its Lemma 3.1 says a function F on F_2^n of stabilizer rank at most n/100 takes equal values at two strings of different Hamming weight; Theorem 3.2 gets chi(H^n), chi(R^n) >= n/100 because those amplitudes separate weight layers. The lemma gives nothing for W_n, whose amplitude function is already equal (zero) on all layers but one. Theorem 1.2: approximate rank Omega(sqrt(n)/log n) near H^n. | full text |
| Lovitz, Steffan, New techniques for bounding stabilizer rank | 2110.07781 | Quantum 6, 692 (2022) | No W, Dicke, or GHZ mention. Symmetric-subspace results: a single set of chi_n stabilizer states spans Sym^n(C^2) (chi_n the generic rank of n-fold single-qubit states), hence chi_n >= n + 1 (Prop. 5.3); chi_n = O(2^{n/2}) (Prop. 5.2); chi_n <= chi_n^R <= 2 chi_n (Prop. 5.4), whose proof uses the Dicke vectors as a basis of Sym^n. Unstated consequence: chi(D(n, k)) <= chi_n = O(2^{n/2}), non-constructively. | full text |
| Heimendahl, Montealegre-Mora, Vallentin, Gross, Stabilizer extent is not multiplicative | 2007.04363 | Quantum 5, 400 (2021) | Nothing specific. The counterexample is a counting argument over generic states. | full text |
| de Silva, Yin, Strelchuk, Bases for optimising stabiliser decompositions of quantum states | 2311.17384 (v2) | Quantum Sci. Technol. 9, 045019 (2024) | Table 1: exact stabilizer extent of every 6-qubit Dicke state, xi(D(6,1)) = xi(D(6,5)) = 8/3, xi(D(6,2)) = xi(D(6,4)) = 12/5, xi(D(6,3)) = 8/5 (and xi(C^5 Z) = 25/16), by a reformulation xi = min ||c + Bx||_1^2 over a sparse basis of linear dependencies, about 1000 s on 32 CPUs per state. No rank values, no other n, no growth statement. | full text |
| Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Simulation of quantum circuits by low-rank stabilizer decompositions | 1808.00128 | Quantum 3, 181 (2019) | No W or Dicke statement. Lemma 5 and Theorem 2: for t <= 5 the symmetric subspace Sym_{n,t} of t copies of n qubits is spanned by stabilizer states, chi(Sym_{n,t}) = dim Sym_{n,t}; the argument fails at t = 6. Unstated consequence: every symmetric t-qubit state, so every D(t, k), has chi <= t + 1 for t <= 5. | full text |
| Bravyi, Smith, Smolin, Trading classical and quantum computational resources | 1506.01396 | PRX 6, 021043 (2016) | No W or Dicke. Remark 2: H^6 does not lie in the span of the permutation-symmetric 6-qubit stabilizer states, so any decomposition of H^6 uses at least two non-symmetric states; H^n lies in the symmetric-stabilizer span for n <= 5. Appendix B is the random-walk search later reused for Dicke states. | full text |
| Kocia, Improved strong simulation of universal quantum circuits | 2012.11739 (v4) | arXiv 2022 | Nothing on symmetric, Dicke, or W states; chi(T^12) reduction giving 2^{0.463 t}. Kocia's arXiv listing (21 papers) has no symmetric-state or Dicke paper; the "Kocia 2022 on symmetric states" pointer in the brief appears to be a misattribution. | abstract, listing |
| Vinkhuijzen, Coopmans, Elkouss, Dunjko, Laarman, LIMDD | 2108.00931 (v1 Sec. 6; v5 App. G) | Quantum 7, 1108 (2023) | The only published table of chi for Dicke states, all heuristic upper bounds from the BSS random walk (code: github.com/timcp/StabRankSearcher). Rows n, entries for k = 0, 1, 2, 3, 4: n = 3: 1, 2; n = 4: 1, 2, 2; n = 5: 1, 3, 2; n = 6: 1, 3, 4, 2; n = 7: 1, 4, 7, 4; n = 8: 1, 4, 8, "<= 11" (nothing found up to 11 for D(8,3)), 5; n = 9: D(9,4) "> 10?". Uses chi(D(n,k)) = chi(D(n,n-k)). States that W_n has linear stabilizer rank "since it is a superposition of only n computational basis states", i.e. the trivial chi(W_n) <= n. Explicitly "we cannot guarantee any statement on the scaling". | full text, v1 and v5 |
| Keeler, Munizzi, Pollack, Bounding entanglement entropy with Clifford double cosets | 2310.19874 | arXiv (rev. 2025) | Sec. IV.4: D(n,1) is not a stabilizer state for n >= 3; gives the 4-element two-qubit Clifford stabilizer subgroup of W_n. No rank or extent. | HTML |
| Munizzi, Schnitzer, Entropy cones and entanglement evolution for Dicke states | 2306.13146 | arXiv 2023 | Sec. 4.1: D(N,k) is not a stabilizer state for N >= 3 unless k = 0, N; all two-qubit Dicke states are stabilizer states. No rank or extent. | HTML |
| Cenci, Lyons, Snyder, Walck, Symmetric states: local unitary equivalence via stabilizers | 1007.3920 | QIC 10, 1029 (2010) | Theorem 1: a symmetric n-qubit state with infinite LU stabilizer is LU-equivalent to a product state, a generalized GHZ a|0..0> + b|1..1>, the two-qubit singlet, or a single Dicke state D(n,k), 0 < k < n. Notes that D(n, n/2) has the extra symmetries X^n, Y^n, and (-1)^{n/2} Z^n, other Dicke states only Z-type. No classification of which symmetric states are stabilizer states, no mod-4 statement. | full text |
| Lyons, Gibbons, Peters, Upchurch, Walck, Wertz, Local Pauli stabilizers of symmetric hypergraph states | 1609.01306 | J. Phys. A 50, 245303 (2017) | A symmetric hypergraph state with a nontrivial local Pauli stabilizer has it equal to X^n, -X^n, or Y^n, characterised by palindrome conditions on the weight sign vector via Pascal's triangle mod 2. Not about the support of stabilizer states. | full text |
| Hao, Investigations on automorphism groups of quantum stabilizer codes | 2109.12735 | arXiv 2021 | Theorem 3.1: a stabilizer code whose automorphism group is S_n or A_n has distance at most 2; Kubischta and Teixeira (2310.17652) paraphrase it as "the only permutation-invariant stabilizer codes are the [[k+2, k, 2]] codes with generators X^{k+2}, Z^{k+2}". Not a Hamming-weight statement. | full text |
| Englbrecht, Kraus 2001.07106; Hayashi et al. 0710.1056; Shi 1806.01991 | | PRA 101, 062302; PRA 77, 012104; Chin. Phys. B 27, 100311 | Local symmetries of stabilizer states, entanglement measures on stabilizer and symmetric basis states, LU stabilizers of symmetric states. None classifies symmetric Pauli-stabilizer states. | abstracts |
| Stabilizer Renyi entropy for translation-invariant MPS | 2508.03534 | arXiv 2025 | Closed forms M_2(W_n) = 3 log n - log(7n - 6), M_2(D(n,2)) and M_2(D(n,3)) as explicit rational functions of n. Stabilizer Renyi entropy, not rank or extent. | HTML |
| Liu, Xu, Quantifying nonstabilizerness of quantum codes by removing the inert background | 2609.06177 | arXiv 2026 | Eq. (19): closed form for M_2(D(n,k)) as a double binomial sum; M_2(D(100,10)) = 44.53, M_2(D(200,20)) = 85.73. Not rank or extent. | HTML |
| Catalano et al., Magic phase transition in generalized W state | 2406.19457 | SciPost Phys. Core 8, 078 (2025) | Stabilizer Renyi entropy of generalized W states. No rank or extent. | abstract |
| Hamaguchi, Hamada, Yoshioka, Faster computation of nonstabilizerness | 2406.16673 | PR Applied 23, 014069 (2025) | Mentions W as a real-amplitude example, computes extent only for random states (n <= 9, 10). Their RoM handbook 2311.01362 (Quantum 8, 1461) has no W or Dicke content. | HTML |
| Cao, Sudden death of entanglement, rebirth of magic | 2605.22603 | arXiv 2026 | Defines Dicke states, notes k = 0, n are stabilizer, D(3,2) the smallest non-stabilizer anti-W state; a pure stabilizer state is a "magic insulator" iff all support strings have identical Hamming weight. No rank or extent. | HTML |
| Passarelli, Fazio, Lucignano 2402.08551; Mehraban, Tahmasbi 2305.10277; Kalra, Sinha 2503.04101; Labib, Russo 2605.28586; Arunachalam, Dutt 2510.05890; Bu 2403.13632; Cudby, Strelchuk 2307.12654 | | | Nothing specific on W or Dicke rank or extent. | abstract or skim |

Strongest published statements.

- Lower bound on chi(W_n): none beyond chi >= 2 for n >= 3 (W_n is not a
  stabilizer state). No linear or other growing lower bound in print; the
  Peleg, Shpilka, and Volk lemma does not transfer.
- Upper bound on chi(W_n): the trivial chi <= n (LIMDD text). Heuristic
  values 2, 2, 3, 3, 4, 4 for n = 3, ..., 8 (LIMDD table). Provable but
  weaker: chi <= n + 1 for n <= 5 (BBCCGH symmetric subspace), chi <= chi_n
  = O(2^{n/2}) for all n (Lovitz and Steffan). The bound ceil(n/2) appears
  nowhere in print, although it is one line (section 2.3).
- Exact values: none proved for any n >= 3, for W or for any Dicke state.
- k >= 2: only the LIMDD heuristic table. Nothing proved.
- Extent: exact xi for all 6-qubit Dicke states (de Silva, Yin, and
  Strelchuk). Nothing for other n and no growth statement for xi(W_n).
- Structure of symmetric stabilizer states: BSS Remark 2 (H^6 outside the
  symmetric-stabilizer span), Cenci et al. Theorem 1 (LU classification of
  symmetric states with infinite stabilizer), the spanning results of
  Lovitz and Steffan and of BBCCGH.

The Hamming-weight-mod-4 property. Not found in print. Searched: web (six
phrasings combining "symmetric stabilizer states" with "mod 4", "modulo 4",
"even weight", "Hamming weight"), arXiv API abstract queries for "symmetric
stabilizer states", "permutation-invariant stabilizer", "permutationally
invariant stabilizer" (zero results), and the full texts of Cenci et al.,
Lyons et al., BSS, BBCCGH, LIMDD, and Hao. The closest items are the
standard amplitude form i^{l(x)} (-1)^{q(x)} on an affine support (Peleg et
al. Sec. 1, BBCCGH), Cao's "magic insulator iff fixed Hamming weight", and
the Pascal-mod-2 palindrome conditions of Lyons et al. for symmetric
hypergraph states. None states that a permutation-symmetric stabilizer
state has amplitudes depending on |x| mod 4, or support on weights in a
residue class mod 4 or a coset of one. A proof of that statement is in
section 3.2.

Not in the literature: exact chi(D(n,k)) for any k >= 2 and n >= 4; any
asymptotics in k; any lower bound for W or Dicke rank beyond "not a
stabilizer state"; any statement chi(W_n) <= ceil(n/2); any statement that
xi(W_n) grows linearly; any xi value for W_n other than n = 6. Empty
searches: arXiv abs:"stabilizer rank" AND (Dicke OR "W state"), 0 results;
abs:"stabilizer extent" AND (Dicke OR "W state" OR symmetric), 0 results.

## 2. Exact values

### 2.1 Tools

Everything is the repository's exact machinery applied to a non-product
target.

- Dictionary: `verify_challenge/rank_exclusion.dictionary(2, n)`, the
  complete list of n-qubit stabilizer states up to phase (36720 at n = 4,
  2423520 at n = 5, checked against 2^n prod (2^j + 1)).
- Rank 2: `rank_exclusion.rank2_search`, which lists every pair spanning
  the target (complete, no symmetry needed).
- Rank 3: `slice_lift.decompositions_with_pivot(psi, D, i, 3)` for one
  pivot i per orbit of the dictionary under a symmetry group of the target
  (as `slice_lift.all_decompositions` does for |M>^m). Symmetry generators
  for D(n, k), each checked at runtime to fix the target up to phase and to
  permute the dictionary: qubit permutations, S^n = diag(i^{|x|}),
  K_n = diag((-1)^{C(|x|, 2)}), complex conjugation, and for k = 1 every
  single CZ_{ij} (no weight-one string has two ones). For W_5 this group
  splits the 2423520 states into 366 orbits.
- Lifts: a version of the qubit slice-and-lift lemma for a target that is
  not a tensor power (lemma below), implemented in `dicke_lib.lifts_to`
  on top of `slice_lift.pauli_images_qubit` and `_match_sums`.
- Exact verification: every listed decomposition is converted term by term
  with `to_witness.term_from_vector` into the verifier's (k, x0, W, Q, l)
  parametrisation, rebuilt with `stabrank_verify.stabilizer_vector` in
  exact arithmetic, and the coefficients are solved exactly in sympy
  (`dicke_lib.exact_verify`). Exact coefficients are in
  `data/constructions.json` and printed in the run logs.
- Upper-bound search: the repository annealer
  (`stabrank.stabrank_core.run_sa_pauli_expansion`, the same call as
  `autoresearch/run.py`) on the target D(7, 2), with hits refit exactly.

Lemma (slice-and-lift, non-product target). Write an n-qubit target as
T = |0> a + |1> b with (n-1)-qubit vectors a and b, and suppose chi(a) = r.
Let T = sum_i c_i s_i be a decomposition into r stabilizer states and write
s_i = |0> u_i + |1> v_i. Then (a) every u_i is nonzero and (u_i) is a
minimal decomposition of a, since a = sum_i c_i u_i and chi(a) = r; and
(b) for every i, either v_i = 0 or v_i = mu_i Q_i u_i for a Pauli Q_i and a
fourth root of unity mu_i. Proof of (b): the support of s_i is an affine
flat F over F_2 with amplitudes i^{l(y)} (-1)^{q(y)} in affine coordinates.
The two sub-flats F_0 = F cap {x_1 = 0} and F_1 = F cap {x_1 = 1} are
parallel (F_1 = F_0 + t for any t in F_1 - F_0) when both are nonempty, and
the ratio of amplitudes s_i(y + t) / s_i(y) for y in F_0 is a fourth root
times (-1)^{linear(y)} because q(y + t) - q(y) is affine over F_2 and l is
linear; that is mu X^t Z^c. Conversely |0> u + |1> mu Q u and |0> u are
stabilizer states. So chi(T) = r if and only if some minimal rank-r
decomposition (c_i, u_i) of a admits mu_i in {0, 1, i, -1, -i} and Pauli
classes Q_i mod Stab(u_i) with sum_i c_i mu_i Q_i u_i = b, a finite
matching over (1 + 4 2^{n-1})^r assignments, done by meet in the middle.
The roles of a and b may be swapped, and the lemma also gives the
Pascal-triangle monotonicity chi(D(n, k)) >= max(chi(D(n-1, k)),
chi(D(n-1, k-1))) without any search.

Symmetry in the lift. Testing one base decomposition per orbit of a group
G is sound when every g in G is a Clifford fixing a up to phase for which
some Pauli P makes P g fix b up to phase: then |0><0| (x) g + phi |1><1| (x)
P g is a Clifford symmetry of T that preserves slices and carries lifts to
lifts, and the condition is closed under products. This matters: for
W_6 = |0> W_5 + |1> |0^5> every symmetry of W_5 used above (including the
single CZ_{ij}) also fixes |0^5>, so the 102 representatives of W_5
decompositions can be lifted directly. For D(6, 2) = |0> D(5, 2) + |1> W_5
a single CZ_{ij} fixes W_5 but not D(5, 2), and no Pauli repairs that, so
the base group must shrink to G' = <S_5, S^5, K_5, conj>. Since the group
C = <CZ_{ij}> is normal in the larger group and the two generate it, the
set {c . dec : c in C} for the 1024 sign vectors c meets every G'-orbit
inside each larger orbit, and the lifts of c . dec are (I (x) c) applied to
the solutions of the twisted equation sum_i c_i mu_i Q_i u_i = c D(5, 2),
so one option table per representative serves all twists
(`step_h_dchain.py`). The induced 6-qubit symmetries A (x) g' fix D(6, 2),
and Z^s (x) I times each of them fixes W_6, D(6, 3), and D(7, 3)'s slices as
needed, so the later lifts in the chain are complete as well. The first
version of the D chain (`step_c_lifts.py`, since removed) used the larger
group and happened to give the same lists; the twisted rerun is the one
that counts.

Controls run on the lift code: the complete rank-2 lists of D(4, 2) lift
to D(5, 2) (they must, chi(D(5, 2)) = 2) and reproduce its unique pair; the
complete rank-2 list of W_4 does not lift to W_5 (it must not, since rank 2
is excluded there exhaustively). The rank-3 decompositions of W_5 lift to
W_6 (272 representatives found; chi(W_6) = 3), and the annealer finds the
known rank 6 for D(7, 2) in 11 s from a random start.

### 2.2 Results

Times are single-process wall clock (nice 19, one BLAS thread; the
annealer ran 4 chains as threads inside its one process). "exhaustive"
means over the complete dictionary of that size.

| n | k | lower | upper | chi | lower-bound method | upper-bound method | time |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 1 | 1 | 1 | W_2 is the Bell state | | 0 s |
| 3 | 1 | 2 | 2 | 2 | not a stabilizer state (support 3) | Bell pair plus |001> | 2 s; complete rank-2 list: 6 pairs |
| 4 | 1 | 2 | 2 | 2 | not a stabilizer state (support not a flat) | Sym_1(4) (two terms) | 0 s; 15 pairs |
| 4 | 2 | 2 | 2 | 2 | not a stabilizer state (support 6) | E_4 - GHZ_4 | 0 s; 6 pairs |
| 5 | 1 | 3 | 3 | 3 | exhaustive rank-2 exclusion, 2423520 states | Bell pairs, or Sym_1(5) - |11111> | 3 s |
| 5 | 2 | 2 | 2 | 2 | not a stabilizer state (support 10) | Sym_2(5) | 2 s; exactly 1 pair |
| 6 | 1 | 3 | 3 | 3 | slice: chi(W_6) >= chi(W_5) | Bell pairs | lifts 3 s |
| 6 | 2 | 3 | 3 | 3 | slice: the |1>-slice is W_5 | Sym_2(6) - |1^6> | twisted lifts 266 s |
| 6 | 3 | 2 | 2 | 2 | not a stabilizer state (support 20) | Sym_3(6) | 0 s |
| 7 | 1 | 4 | 4 | 4 | no rank-3 lift of any of the 272 W_6 decompositions | Bell pairs | 63 s |
| 7 | 2 | 4 | 6 | open | no rank-3 lift of the unique D(6,2) decomposition | |0> D(6,2) + |1> W_6; annealer rank 6 in 11 s | 0.2 s |
| 7 | 3 | 3 | 3 | 3 | slice: the |1>-slice is D(6,2) | Sym_3(7) - |1^7> | 0.2 s |

Beyond the requested range, at no extra search cost:

| n | k | lower | upper | chi | method |
|---|---|---|---|---|---|
| 8 | 1 | 4 | 4 | 4 | slice from W_7; Bell pairs |
| 8 | 2 | 4 | 7 | open | slice from D(7,2); |00> D(6,2) + W_2 W_6 + |11> |0^6> |
| 8 | 3 | 4 | 6 | open | slice from D(7,2) (also no rank-3 lift of D(7,3)); Sym_3(8) - X^8 W_8 |
| 8 | 4 | 3 | 3 | 3 | slice from D(7,3); Sym_0(8) - GHZ_8, found as the unique lift of D(7,3) |
| 9 | 4 | 4 | | open | slice from D(8,3) |

The W column matches ceil(n/2) for every n <= 8: 1, 2, 2, 3, 3, 4, 4.

Where the sequence of exact values came from, in order: the dictionary at
n = 5 took 343 s to build (cached as int8 in `data/dict_qubit_5.npz`, not
committed); the 366-pivot rank-3 enumeration for W_5 took 1020 s and
returned 102 representatives (2.5 s per pivot, so the enumeration scales
as orbits times dictionary size); the lift chain W_5 -> W_6 -> W_7 took
66 s; the twisted chain W_5 -> D(6,2) -> {D(7,2), D(7,3)} -> {D(8,3),
D(8,4)} took 270 s. The annealer on D(7, 2) at rank 5 did not find a
decomposition in 11 seeds (about 18 CPU-minutes; best residual 0.156 with
short settings, 0.1828 in every long run at chains 4, 6000 iterations per
temperature, cooling 0.995, real moves); at rank 4 three seeds all stopped
at residual 1/sqrt(10) = 0.3162 to ten digits, an algebraic plateau of the
kind the board notes describe. These are heuristics, not bounds.

### 2.3 Constructions

Let A_k = sum_{|x| = k mod 2} |x> and B_k = sum_{|x| = k mod 2} i^{|x|} |x>.
Both are stabilizer states (A_k is |+>^n + (-1)^k |->^n up to scale and
B_k = S^n A_k), and on the parity class of k the phase i^{|x|} equals
i^k (-1)^{(|x| - k)/2}, so Sym_k = (A_k + (-i)^k B_k) / 2 is the indicator
of the weights congruent to k mod 4. Hence, with the sum over the other
weights m in [0, n] with m = k mod 4,

    chi(D(n, k)) <= 2 + sum_{m != k} chi(D(n, m)),

and when both 0 and n occur in the class their two terms merge into the
single stabilizer state |0^n> + |1^n>. This gives every upper bound in the
tables except the W column, all verified exactly (`step_e_constructions.py`,
coefficients in `data/constructions.json`):

- D(4,1), D(4,2), D(5,2), D(6,3): two terms (k is alone in its class).
- W_5, D(6,2), D(7,3): three terms (the class also contains n).
- D(8,4): three terms, Sym_0(8) minus |0^8> + |1^8>.
- D(8,3) = Sym_3(8) - D(8,7): 2 + chi(W_8) = 6 terms.

For W_n the pairing W_n = sum_j |0..0> W_2 |0..0> (Bell pair on qubits
2j, 2j+1) plus a singleton for odd n gives chi(W_n) <= ceil(n/2); the
Sym route gives the same 3 at n = 5 but is useless at n = 6, 7 because
weight 5 shares the class of weight 1 and is not an endpoint.

Block identity. D(a+b, k) = sum_j sqrt(C(a,j) C(b,k-j) / C(a+b,k))
D(a,j) (x) D(b,k-j) holds numerically for every a + b <= 8 (largest
residual 3.6e-16), so chi(D(a+b,k)) <= sum_j chi(D(a,j)) chi(D(b,k-j)).
With the exact values above, the best split gives 3 for D(4,2) (exact 2),
4 for D(5,2) (2), 5 for D(6,2) (3), 4 for D(6,3) (2), 5 for D(7,3) (3),
6 for D(7,2) (open, 4 to 6), and it is tight only for the W column (3 for
W_6, 4 for W_7). The block bound is the source of the ceil(n/2) bound and
of nothing else here.

### 2.4 Open cells and what would settle them

- D(7, 2), chi in {4, 5, 6}. A rank-4 exclusion by lifting needs every
  4-term spanning set of D(6, 2) or of W_6 over the 6-qubit dictionary,
  including non-minimal ones (a term may vanish on a slice since both slice
  states have chi = 3 < 4), so the lemma's "one term per orbit" reduction
  weakens to a 4-subset search at 6 qubits (315057600 states). That is the
  same scale as the chi(H^6) >= 6 job (about 70 CPU-hours on the pod at
  rank 5); with the D(6, 2) symmetry group (720 permutations, S^6, K_6,
  conjugation) the pivot count is larger than for H^6, so budget 100 to 200
  CPU-hours for rank 4, and rank 5 would be out of reach by this route. A
  rank-5 upper bound is the cheaper target: a structured search over
  ansatzes with two symmetric terms plus non-symmetric ones (every
  decomposition found so far at rank <= 3 is of that form or Bell-pair
  form), or many more annealing seeds (each 11 s at the short settings).
- D(8, 2), chi in [4, 7]; D(8, 3), chi in [4, 6]; D(9, 4), chi >= 4. Lower
  bounds all inherited from D(7, 2) by slicing; the same rank-4 job would
  raise them.
- W_9, chi in {4, 5}. Needs every rank-4 decomposition of W_8. Those are
  lifts of the rank-4 decompositions of W_7 (minimal, since chi(W_7) = 4),
  which in turn restrict on slice 0 to 4-term spanning sets of W_6 that
  need not be minimal (chi(W_6) = 3, so one term may be |1> (x) v with v
  arbitrary, or the four base terms may be dependent). So the 6-qubit
  dictionary is needed once, for all 4-subsets spanning W_6 plus the
  "three terms plus a free term" case, with the W_6 group including all
  15 CZ gates to cut pivots; a guess is 20 to 50 CPU-hours on the pod,
  then two cheap lifts. This is the natural next data point for the
  ceil(n/2) formula.
- Exact xi for W_n and D(n, k) at n = 7, 8 by the de Silva et al. method
  (they report about 1000 s on 32 CPUs per 6-qubit state; n = 7 needs the
  315 million states in the basis dependencies, not attempted).

## 3. Structural observations

### 3.1 The decompositions found

Complete lists (one representative per symmetry orbit, all terms exactly
verified):

| target | rank | representatives | all terms real | whole orbit real | all terms CSS | every term symmetric | term set permutation-invariant | support patterns |
|---|---|---|---|---|---|---|---|---|
| W_3 | 2 | 6 (all pairs) | 6 | | 4 | 3 | 3 | (1,2) x3, (1,4) x2, (4,4) |
| W_4 | 2 | 15 (all pairs) | 15 | | 7 | 1 | 1 | (2,2) x3, (2,4) x8, (8,8) x4 |
| D(4,2) | 2 | 6 (all pairs) | 6 | | 4 | 3 | 3 | (2,4) x3, (2,8) x2, (8,8) |
| D(5,2) | 2 | 1 (all pairs) | 1 | | 0 | 1 | 1 | (16,16) |
| W_5 | 3 | 102 | 102 | 102 | 24 | 1 | 1 | (1,4,4) x40, (1,16,16) x32, (1,2,4) x15, (1,2,2) x6, (1,8,8) x5, (2,4,4) x2, (4,4,4) x2 |
| W_6 | 3 | 272 | 272 | 272 | 56 | 0 | 0 | (2,4,4) x118, (2,16,16) x72, (2,2,4) x39, (4,8,8) x24, (2,8,8) x13, (2,2,2) x6 |
| D(6,2) | 3 | 1 | 1 | 1 | 0 | 1 | 1 | (1,32,32) |
| D(7,3) | 3 | 1 | 1 | 1 | 0 | 1 | 1 | (1,64,64) |
| D(8,4) | 3 | 1 | 1 | 1 | 0 | 1 | 1 | (2,128,128) |

"Real" means every term has real amplitudes up to a global phase (l even
in the verifier's parametrisation); "whole orbit real" checks in addition
that the S^n image of the representative is real, which is the only
generator that can break reality, so every minimal decomposition of these
targets is real. "CSS" means real with no quadratic phase (Q = 0), which
fails for every Sym-type term (B_k carries (-1)^{C(|x|,2)}-type phases).
"Every term symmetric" means each term is permutation-invariant up to
phase; "term set permutation-invariant" means the set of terms is.

Observations, each verified on the lists above and not beyond:

1. Every minimal decomposition of every target with n <= 8 in the table is
   real. Nothing with a Y eigenstate or an i^{|x|}-type phase that cannot
   be removed by a global phase per term appears at minimal rank.
2. Uniqueness. D(5,2) has exactly one rank-2 decomposition (not up to
   symmetry: one pair among 2423520 choose 2). D(6,2), D(7,3), and D(8,4)
   have exactly one rank-3 decomposition up to symmetry, the Sym one. W
   states are the opposite: 102 orbits at W_5, 272 at W_6, none symmetric
   at W_6 (consistent with 3.2: W_6 is outside the symmetric-stabilizer
   span, so its rank-3 decompositions must use non-symmetric terms, and the
   Bell-pair ones do).
3. Whenever D(n,k) lies in the span of the symmetric stabilizer states
   (criterion in 3.2), its stabilizer rank equals the number of symmetric
   terms the Sym construction uses (2 or 3), for every such case with
   n <= 8: D(4,1), D(4,2), D(5,2), D(6,3) at 2; W_5, D(6,2), D(7,3),
   D(8,4) at 3. No non-symmetric decomposition beats the symmetric one in
   any of these cases, and for k >= 2 the symmetric one is the only one.
4. The rank-2 decomposition of D(6,3), with coefficients +-sqrt(10)/5, has
   (sum |c_j|)^2 = 8/5, which is the exact extent xi(D(6,3)) reported by de
   Silva, Yin, and Strelchuk. So the extent-optimal decomposition of D(6,3)
   is also rank-optimal. The other two 6-qubit values are not attained by
   the minimal-rank decompositions here: the Sym decomposition of D(6,2)
   gives (4 sqrt(30) + sqrt(15))^2 / 225 = 2.95 against xi = 12/5, and the
   Bell pairing of W_6 gives 3 against xi = 8/3.
5. LIMDD's heuristic table is beaten at five of its cells by closed-form
   symmetric decompositions: D(6,2) 4 -> 3, D(7,2) 7 -> 6, D(7,3) 4 -> 3,
   D(8,4) 5 -> 3, D(8,3) "<= 11" -> 6. Their random walk never proposes
   the two Sym terms, presumably because the basin is narrow: the two terms
   have full-parity-class support (2^{n-1} strings each) and cancel on all
   but one or two weights.
6. Pascal monotonicity chi(D(n,k)) >= max(chi(D(n-1,k)), chi(D(n-1,k-1)))
   holds with equality at every known cell except four, where the rank
   rises by one: W_5 over W_4, D(6,2) over D(5,2), W_7 over W_6, and
   D(7,2) over D(6,2). Along the middle of the triangle it is flat:
   chi(D(6,3)) = chi(D(5,2)) = 2 and chi(D(8,4)) = chi(D(7,3)) = 3.

### 3.2 Permutation-symmetric stabilizer states

Claim. Let s be an n-qubit stabilizer state, n >= 3, that is invariant up
to phase under every qubit permutation. Then either its support is
{0^n, 1^n} or a single string, or its support is a parity class (all even
or all odd weights) or all of F_2^n, and in every case its amplitude at x
is a function of |x| mod 4: it equals i^{c|x|} (-1)^{a C(|x|,2)} on the
support for some c in Z_4 and a in {0, 1}. Conversely each of these is a
stabilizer state. The list, up to global phase: the six product states
|phi>^n, the eight full-support states K_n^a (S^n)^c |+>^n (which include
the four product states with full support), their restrictions to a parity
class (which are stabilizer states, being
(|+>^n +- |->^n) up to a symmetric diagonal Clifford), the four GHZ-type
states |0^n> + i^c |1^n>, and |0^n>, |1^n>.

Proof sketch. The support F of s is an affine flat invariant under S_n.
Its direction space V = F - F is an S_n-invariant linear subspace of F_2^n,
and for n >= 3 those are {0}, <1^n>, the even-weight code E, and F_2^n
(the standard classification of S_n-submodules of the permutation module
over F_2). An S_n-invariant coset of V is V itself, 1^n + V, or e_1 + E
(odd weights); a coset of <1^n> invariant under S_n is {0^n, 1^n}. That
gives the six supports. On F the amplitude is i^{l(x)} (-1)^{q(x)} with l
linear and q quadratic over F_2 in affine coordinates. Invariance under
S_n up to a phase means f(sigma x) = lambda_sigma f(x) with lambda a
character of S_n; the sign character is excluded because for n >= 3 every
string is fixed by a transposition of two equal bits, so lambda is trivial
and f is constant on each weight class. A quadratic form in the x_j that is
S_n-invariant on F is l = c sum_j x_j and q = a sum_{i<j} x_i x_j plus a
linear term absorbed into l (restricted to F). Since sum_{i<j}
x_i x_j = C(|x|, 2) and C(m, 2) mod 2 depends on m mod 4, the amplitude is a
function of |x| mod 4. The converse is the observation that
K_n^a S^{nc} |+>^n is a Clifford image of |+>^n and the parity restrictions
are (|+>^n +- |->^n)/sqrt 2 transformed by the same diagonal Clifford.

Consequence for Dicke states. As functions of m = |x| on {0, ..., n}, the
symmetric stabilizer states span span{i^{cm} (-1)^{a C(m,2)}} + span{delta_0,
delta_n} = (functions of m mod 4) + span{delta_0, delta_n}, of dimension at
most 6. So D(n, k) lies in the symmetric-stabilizer span if and only if
every m in [0, n] with m = k mod 4 and m != k is 0 or n, and then chi(D(n,k))
<= 2 (class {k}) or 3 (class {k} plus one or both endpoints, the two
endpoints merging into |0^n> + |1^n>). For W_n this holds exactly for
n <= 5, matching BSS's Remark 2 for H^n and explaining why the W_6 and W_7
minimal decompositions are all non-symmetric. In the other direction, any
lower bound that beats 3 for a Dicke state must argue about non-symmetric
terms, which is what the lift enumerations do.

### 3.3 Things checked and not found

- No minimal decomposition with a non-real term (see 3.1).
- No rank-3 decomposition of W_7, D(7,2), or D(8,3) (complete lift
  enumerations; the rejected assignments all miss the slice equation by at
  least 1e-4 in the entrywise norm, the certified gap of `_match_sums`).
- No rank-2 decomposition of W_5 (exhaustive).
- No rank-5 decomposition of D(7,2) from the annealer, 11 seeds. Not a
  bound.

## 4. Reproduction

All runs from the repository root with
`uv run --extra challenge --extra test python research/private_dicke/runcap.py CAP script args`,
where `runcap.py` starts the child in its own session under nice 19 with
single-threaded BLAS and kills the process group after CAP seconds.

| script | what | wall |
|---|---|---|
| `step_a_small.py` | n <= 4: complete pair lists, structure, exact checks | 7 s |
| `step_b1_build5.py` | build and cache the 5-qubit dictionary | 343 s |
| `step_b2_rank2_5.py` | rank-2 exclusion for W_5, unique pair for D(5,2), 366 W_5 pivot orbits | 30 s |
| `step_b3_rank3_W5.py a b` | rank-3 pivot search, pivots a..b-1 (2.5 s each), appends to `data/decs_W5_rank3_idx.txt` | 1020 s total |
| `step_c_lifts.py` | W_5 -> W_6 -> W_7 lifts, structure, exact check | 70 s |
| `step_d_anneal.py n k rank ...` | annealer with exact refit, logs to `data/anneal_log.jsonl` | 11 s to 110 s per seed |
| `step_e_constructions.py` | Sym and Bell constructions verified exactly, block identity, block bounds | 1 s |
| `step_f_controls_d84.py` | lift controls, reality-of-orbit check | 4 s |
| `step_g_d84_print.py` | prints the D(8,4) decomposition, D(8,3) and D(9,4) non-lifts | 25 s |
| `step_h_dchain.py` | the D chain with the correct group and 1024 twists | 271 s |

`dicke_lib.py` holds the shared code (targets, symmetry generators, orbit
representatives, lifts, structure descriptors, exact verification). Data
files under `data/` are the decomposition lists as term-vector matrices
(`decs_*.npz`), the exact constructions (`constructions.json`), the D(8,4)
witness (`D8_4_rank3.json`), and the annealing log. The 26 MB dictionary
cache and the orbit representatives are gitignored and rebuild in six
minutes.

Compute used: about 55 CPU-minutes in total, the largest items being the
W_5 rank-3 enumeration (17 min), the annealing on D(7,2) (20 min), and the
dictionary build (6 min).

## 5. Rank-4 exclusions for D(7,2) and W_9: design, costs, prototype (2026-09-23)

Goal. Exclude rank 4 for D(7,2) (giving chi(D(7,2)) >= 5, and with a
rank-5 witness an exact value) and for W_9 (giving chi(W_9) = 5 with the
Bell-pair upper bound). Everything below was computed on the laptop in
about 80 CPU-minutes with the scripts of section 5.9; nothing was launched
on the pod. Notation as in section 2; a "term" is one stabilizer state of a
decomposition, its "flat along S" is the set of x in F_2^{|S|} at which the
term is nonzero after slicing the qubits S (an affine flat), and a term is
"visible" at a base point x_0 when x_0 lies in its flat, "hidden" otherwise.
A coordinate q is "fixed to b" for a term when every string of its support
has x_q = b, i.e. e_q lies in the dual of its direction space.

### 5.1 Why neither ready-made route works

Option (a), project-and-lift along one qubit as in section 2.4, needs every
full 4-cover of D(6,2) (or of W_6) over the six-qubit dictionary. A rank-4
pair kernel runs one O(N) pass per (pivot, partner) pair, and the number of
such pairs is about N^2 / (2 |G|) with N = 315,057,600 and |G(D(6,2))| =
11,520, about 4e12 passes over 3e8 states. That is not 100 to 200
CPU-hours, as section 2.4 guessed, but out of reach by many orders of
magnitude, on the pod or anywhere.

Option (b), the H^6 argument of `docs/notes/h6_rank5_exclusion.md`
verbatim, needs its all-visible slice lemma, which rests on property P
(the dual of every term's direction space has minimum distance 3). Dicke
decompositions violate that freely: the unique rank-3 decomposition of
D(6,2) contains the point term |1^6>, W decompositions contain Bell pairs
and basis states, and GHZ-type terms are line terms along every triple.
The data confirm it. Of 203 sampled rank-4 decompositions of W_7 (section
5.4), 171 have no triple at which all four terms are visible at 000, and
along three qubits the rank-6 D(7,2) witness has eight all-visible bases,
none of them with a point coefficient family. So a base point at which
every term is visible cannot be assumed; the design below allows hidden
terms and picks the base point 000 (the maximal-weight slice target) on
every triple, which after a cheap first stage is always sound.

### 5.2 The argument

Fix a target T = D(7, k) with k = 2 (D(7,2)) or k = 1 (W_7), and a rank-4
decomposition T = sum_i c_i s_i with all c_i nonzero.

Lemma 5.1 (one sliced qubit). Slice along a qubit q. With A, B, C the sets
of terms visible only on x_q = 0, on both sides, only on x_q = 1, the
slice x_q = 0 sees |A| + |B| terms and equals a D(6, k) of rank 3, the
slice x_q = 1 sees |B| + |C| terms and equals D(6, k - 1) (W_6 of rank 3
for k = 2, |0^6> of rank 1 for k = 1). Hence |A| + |B| >= 3, and a term
with coordinate q fixed to 1 belongs to C, so the slice x_q = 0 then sees
exactly three terms, which form a minimal decomposition of its target
(unique up to symmetry for D(6,2), 272 orbits for W_6). The fourth term
lives on x_q = 1 alone and equals, by the slice-and-lift lemma of section
2.1 applied to the three visible terms,
    residual = D(6, k - 1) - sum_i d_i mu_i Q_i u_i,  mu_i in {0, 1, i, -1, -i},
which must itself be a stabilizer state. Every mu_i = 0 is allowed (the
term is then a member of A), so the types (0, 3, 1), (1, 2, 1), (2, 1, 1),
(3, 0, 1) are all covered by the one search. This is stage 0.

Lemma 5.2 (symmetry with a Clifford correction). Let g be a unitary on the
n2 remaining qubits mapping every nonzero slice target T_x to lambda_x T_x
with lambda_x a fourth root of unity, and suppose lambda_x = gamma i^{l.x}
(-1)^{q(x)} on the nonzero slices for some l in Z_4^{n1} and a quadratic
form q without diagonal (a diagonal Clifford on the sliced qubits up to a
global phase). Then C_S (x) g with C_S = diag(lambda_x)^{-1} is a Clifford
symmetry of T that preserves every slice, carries stabilizer terms to
stabilizer terms and base covers to base covers, so one base cover per
orbit of the group of such g suffices. Complex conjugation is admissible
for every Dicke target. `dicke_cover.admissible` checks the two conditions
at runtime by brute force over (l, q, gamma). Groups found: for D(7,2)
along three qubits at 000 (targets D(4,2), W_4, |0^4>, 0 at weights 0, 1,
2, 3) the qubit permutations, S^{(x)4} (correction l = (3,3,3)), K_4
(correction l = (2,2,2), q = (1,1,1)) and conjugation, order 384, 355
pivot orbits on the 36,720 states; CZ_{01} is rejected (it does not fix
D(4,2)). For W_7 along three qubits (targets W_4, |0^4>, 0) the same plus
CZ_{01}, order 12,288, 124 pivot orbits. For the one-qubit slices of stage
0 the full groups of section 2.1 are admissible (D(6,2): permutations,
S^6, K_6, conjugation; W_6: those and CZ_{ij}), so the one D(6,2)
representative and the 272 W_6 representatives are the right lists.

Lemma 5.3 (hidden terms after stage 0). After stage 0 every term has all
its fixed coordinates equal to 0. Then along any triple S a term hidden at
000 is first visible at a point of weight 1. Proof: a flat of F_2^3 that
misses every point of weight <= 1 lies in {011, 101, 110, 111}; the flats
inside that set are its four points and the six lines {011,101}, {011,110},
{101,110}, {011,111}, {101,111}, {110,111} (the set itself is not a flat,
since 011 + 101 + 110 = 000 is not in it), and each of these has a
coordinate of S equal to 1 on all its points, i.e. a coordinate fixed to 1,
which stage 0 excluded. So at 000 the visible terms form a full v-cover of
the 000-slice target, v in {2, 3, 4} (v >= 2 since chi(D(4,2)) = chi(W_4)
= 2), the hidden 4 - v terms each appear first at a weight-1 point, and the
slice equation there has the visible terms as Pauli translates (or zero)
and the hidden ones as unknown stabilizer states.

Lemma 5.4 (rank-4 decompositions of W_9). W_9 = |0> W_8 + |1> |0^8> with
chi(W_8) = 4, so every rank-4 decomposition of W_9 restricts on x_1 = 0 to
a minimal decomposition of W_8 with all four terms visible, and likewise
W_8 to W_7. Hence chi(W_9) >= 5 follows from the complete list of rank-4
decompositions of W_7 up to G(W_7) (which fixes |0^7> and |0^8>, so the
lifts are complete) and two lift steps with `dicke_lib.lifts_to`. The
rank-4 decompositions of W_7 are exactly what stage 0 and the deep stage
enumerate for k = 1; for k = 2 the same enumeration must come back empty.

Design, both targets. Stage 0 (one sliced qubit, one hidden term) over the
listed minimal decompositions of the slice-0 target. Deep stage (three
sliced qubits, base 000): for v = 4 the full 4-covers of D(4,2) or W_4
over the four-qubit dictionary, matched by the H^6 matcher with the
per-slice rhs table (`DickeSliceMatcher`); for v = 3 the full 3-covers with
one hidden term; for v = 2 the full 2-covers (6 pairs for D(4,2), 15 for
W_4, complete lists) with two hidden terms. Dependent and repeated bases as
in the H^6 stages B and C (section 5.5 lists what is missing there). The
matcher never assumes property P; the only inputs from outside the
enumeration are Lemmas 5.1 to 5.4.

Fields. The slice targets are 0/1 vectors and the dictionary entries are
0, +-1, +-i, so a prime needs only a square root of -1, p = 1 mod 4, not
merely odd (the request said "odd", which would lose i). The two primes of
`slice_cover`, 65521 and 2013265921, are 1 mod 16 and are kept unchanged
so that `Field` and the exact re-checks are reused; every modular
candidate is re-decided mod the second prime and in floating point as in
H^6.

### 5.3 What was run (laptop, one process, nice 19)

Stage 0, D(7,2) (`step_i_stage0.py D72`): the unique rank-3 decomposition
of D(6,2), 257 options per term on six qubits (4 2^6 Pauli translates times
phases plus zero), 257^3 = 16,974,593 residuals, 27,502 passed the cheap
prefilter (support a power of two, equal moduli, fourth-root phases), none
is a stabilizer state, no zero residual; 171 s. Consequence: no rank-4
decomposition of D(7,2) has a term with a coordinate fixed to 1.

Stage 0, W_7 (`step_i_stage0.py W7 --max-present 2`): the 272 W_6
representatives, presence patterns of size <= 2 (1 + 3 x 256 + 3 x 256^2
residuals per base), 53,686,544 residuals, 667,718 past the prefilter,
1,622 distinct rank-4 decompositions of W_7 (272 with all three base terms
absent on slice 1, the Bell-type |0> W_6 + |1> |0^6>; 598 with one present;
752 with two), all real, support patterns (1,2,2,2) x6, (1,2,2,4) x75,
(1,2,4,4) x418, (1,4,4,4) x548, (1,2,8,8) x13, (1,4,8,8) x50, (1,2,16,16)
x176, (1,4,16,16) x336, one checked exactly (coefficients sqrt(14)/7 x3,
sqrt(7)/7); 538 s. The pattern with all three present (256^3 residuals per
base, 170 s each at the D(7,2) rate) was not run: 272 x 170 s = 12.8
CPU-hours, a pod item. These 1,622 are decompositions as term sets, not
reduced modulo G(W_7).

Census of the deep-stage bases (`step_l_census.py`, batched numeric
decision of the modular candidates, exact re-check of the survivors):

| base target | v | covers | candidates | time | note |
|---|---|---|---|---|---|
| D(4,2) | 2 | 6 | | 0 s | complete pair list |
| D(4,2) | 3 | 3,317 independent + 1 dependent | 1,460,239 | 105 s | all 355 pivots, 0.30 s per pivot |
| D(4,2) | 4 | pivot 0: 8,438; 1: 2,248; 240: 86; 340: 48 | 2.6M, 14.0M, 2.0M, 384 | 24 s, 139 s, 27 s, 0.1 s | pivot 120 not done in 100 s |
| W_4 | 2 | 15 | | 0 s | complete pair list |
| W_4 | 3 | 1,518 independent + 0 dependent | 476,135 | 58 s | all 124 pivots, 0.47 s per pivot |
| W_4 | 4 | pivots 0 to 5: 26,934; 80: 2,145; 120: 16 | 26.1M; 128k; 1.3k | 235 s; 1.8 s; 0.2 s | pivot 40 not done in 90 s |

The 4-cover census is dominated by the early pivots (states with large
stabilizers and many parallel classes); projecting the per-pivot times over
the orbit lists gives roughly 3 to 8 CPU-hours and 3e4 to 1e5 covers for
D(4,2), 1 to 3 CPU-hours and about 1e5 covers for W_4, both in Python. The
candidate decision was the bottleneck before batching (245 s for pivot 0
against 24 s after), and the remaining cost is the O(N) residue pass per
partner; a compiled r = 4 pair kernel (cover5.cpp is r = 5 only) would cut
it by the usual factor 50 to 100.

Matching rate, all-visible bases (`step_l_census.py ... match`, the H^6
Python matcher with the Dicke rhs table, 65 options per term): 150 full
4-covers of D(4,2) at 000, mean 0.042 s, max 0.07 s per cover, 148 dead at
the first coordinate slice, one with (1,1,1) and one with (2,4,8)
solutions, no hit; 150 full 4-covers of W_4, mean 0.049 s, max 0.09 s, all
dead at the first slice, no hit. The compiled matcher (`slice_match.cpp`)
refuses n2 = 4, so these are Python figures.

### 5.4 Controls

1. W_6 at rank 3 along two qubits, base 00 (target W_4)
   (`step_k_controls.py w6`): every one of the 272 representatives has a
   qubit pair at which all three terms are visible at 00, the bases are 14
   distinct full 3-covers of W_4, and the matcher returns the decomposition
   from each of the 272 bases (0.055 s mean, 0.46 s max). This exercises
   the per-slice table with a zero slice (11 -> 0) and the weight-0 targets.
2. D(6,2) at rank 3 along two qubits (`step_k_controls.py d62`): the Sym
   decomposition is visible in full only at 11 (target |0^4>, the point
   term |1^6> is hidden everywhere else), and the matcher recovers it from
   that base (1 genuine hit, 0.1 s). This is also the smallest instance of
   the hidden-term phenomenon of 5.1.
3. D(7,2) rank-6 witness along three qubits (`step_k_controls.py witness`):
   eight all-visible (x_0, base) pairs, four at 000, two at 001, two at
   011; all have a dependent (kappa 1 or 2) or repeated base, and the
   Python family solve at rank 6 with 65 options per term is a dense
   product of 65^3 x 65^3 (7.5e10 entries against 1.3e9 for H^6), so the
   control was not run to completion. Not a defect of the design (rank 4
   has sides of 65^2), but the rank-6 control needs either the compiled
   family solve or the two-qubit slice (five-qubit base, `witness2`, not
   run).
4. Stage 0 on W_7 is itself a positive control of the hidden-term lift:
   it returns 1,622 genuine rank-4 decompositions, every one confirmed
   against W_7 in floating point and term by term as a stabilizer state,
   one exactly in sympy.
5. Deep-stage geometry at rank 4 on the W_7 decompositions
   (`step_k_controls.py w7r4 --stride 8`, `step_m_visibility.py`): of the
   1,622, the best triple sees three terms at 000 for 1,332 and four for
   290; of 203 sampled, 171 have no all-visible base, 16 a repeated one,
   and 16 the same point cover (79, 180, 220, 231), the four basis states
   whose sum is W_4. On that cover the matcher does not finish in 15 s:
   the base states are Pauli translates of one another, so every
   coordinate slice has thousands of cancelling solutions and the plain
   product join of the H^6 matcher explodes (the same weakness section 5
   of the H^6 note records for the witness's repeated bases). The rank-4
   recovery from an all-visible point base is therefore not yet
   demonstrated; the fix is to join the composite slice x_a + x_b right
   after its two coordinate slices (the structure lemma leaves one sign
   per pair there), which prunes cancelling pairs before the product.

### 5.5 Projected cost per target (16-vCPU pod, Python except where noted)

| item | D(7,2) | W_9 (via W_7) |
|---|---|---|
| stage 0 | done, 0 hits | patterns <= 2 done; pattern 3: 272 x 170 s = 12.8 CPU-h (3 CPU-h with an integer prefilter) |
| 4-cover census | 3 to 8 CPU-h, 3e4 to 1e5 covers | 1 to 3 CPU-h, about 1e5 covers |
| v = 4 matching | <= 0.05 s x covers, <= 1.5 CPU-h | same |
| v = 3, one hidden | 3,318 bases; 65^3 residual lookups per coordinate slice at about 1 s, about 2 CPU-h (estimate, not implemented) | 1,518 bases, about 1 CPU-h |
| v = 2, two hidden | 6 bases; 65^2 combos per slice, each a rank-2 residual search over 36,720 states (modular pair kernel, about 0.5 s), about 1 CPU-h per base | 15 bases, about 8 CPU-h |
| dependent bases (stage B) | 1 dependent 3-cover; dependent 4-covers from the three routes, not yet enumerated | none at v = 3; v = 4 not enumerated |
| repeated bases (stage C) | pattern (2,1,1) with cancelling copies is T_2 + (b, b) for every b: 36,720 x 6 block runs at 0.2 to 9 s, 10 to 500 CPU-h as listed | 36,720 x 15, worse |
| lifts | | 1,622 + (pattern-3 and deep-stage hits) W_7 decompositions lifted to W_8 then W_9 with `lifts_to` at 513 options per term, 2 to 5 s each, 2 to 4 CPU-h |

Without the repeated-base list both targets are 15 to 30 CPU-hours, two
to three hours of wall time on the pod. The repeated-base list as the H^6
recipe generates it is the open cost item: a cancelling pair at 000 is
jointly hidden there, so it should be treated by the hidden-term matcher
(two hidden terms sharing one base state b, first visible at a weight-1
point as a combination of two Pauli translates of b) rather than as a
block over every b in the dictionary; that reduces it to the v = 2 and
v = 3 searches with a constrained residual and removes the factor 36,720.
This is the argument to write before any launch.

### 5.6 Decision

D(7,2): the three-qubit base at 000 with hidden terms (stage 0 plus deep
stage), not project-and-lift; the one-qubit lift is infeasible (5.1) and
the H^6 all-visible lemma does not hold (5.1, 5.4 item 5). W_9: the same
enumeration for W_7 followed by two lifts (Lemma 5.4); the alternative
"W_8 slices" route needs every 4-cover of W_7 over the seven-qubit
dictionary and is infeasible for the same reason as (a).

### 5.7 What remains before a pod launch

1. The hidden-term matcher (v = 3 and v = 2 at three sliced qubits): per
   coordinate slice, a canonical-form lookup of the residual in the
   four-qubit dictionary (one hidden term) or a rank-2 residual search
   (two hidden terms); the hidden term then continues from its own base
   point by the structure lemma (its flat is one of the 4 planes or 3
   lines through its first point that miss 000, or the point itself), and
   the composite slices are solved as now. Positive control: the 1,332 W_7
   decompositions whose best triple sees three terms.
2. The interleaved join for Pauli-related covers (5.4 item 5), with the
   cover (79, 180, 220, 231) as the control.
3. The degenerate lists: dependent full 4-covers by the three routes of
   `dependent_covers` (the completeness argument of the qutrit review,
   section 2.2, transfers to rank 4 verbatim), and the repeated-base
   treatment of 5.5.
4. The census completed and hashed (`step_l_census.py D72 4`, `W7 4` over
   all pivots), a partition into batches of about 600 s, a batch runner
   and an aggregate on the H^6 model (refusals fail the aggregate, every
   hit re-decided from phase codes mod 2013265921).
5. Stage 0 for W_7 with the pattern of size 3 (12.8 CPU-h), and the lift
   chain W_7 -> W_8 -> W_9 for every rank-4 decomposition of W_7 found.
6. Optional but worth the hour: relax `slice_match.cpp` to n2 = 4 (the
   kernel takes the slice tables as input already and uses tan only in
   its field setup), which makes the v = 4 matching and the rank-6 control
   compiled.

Pod commands, as they would be run from the repository root (all with
`nice -n 19`, one batch per process, PYTHONUNBUFFERED=1):

    uv run --extra challenge --extra test python research/private_dicke/step_i_stage0.py W7 --bases A B --max-present 3
    uv run --extra challenge --extra test python research/private_dicke/step_l_census.py D72 4 --pivots A B
    uv run --extra challenge --extra test python research/private_dicke/step_l_census.py W7 4 --pivots A B
    uv run --extra challenge --extra test python research/private_dicke/step_l_census.py D72 match research/private_dicke/data/census_D72_4.json N

with A..B ranges of about 600 s from the census's per-pivot times (16 at a
time through xargs -P 16), then the hidden-term batches and the lifts once
items 1 to 3 exist.

### 5.8 Compute

About 80 CPU-minutes on the laptop: stage 0 D(7,2) 171 s, stage 0 W_7
538 s, the two 3-cover censuses 163 s, the 4-cover samples about 800 s,
the controls about 600 s (including a 590 s run of the rank-6 witness
control that was stopped at the cap), matching samples 15 s.

### 5.9 Files

- `dicke_cover.py`: `Geometry` (the slice table of D(n, k) along n1
  qubits), `admissible` and `admissible_generators` (Lemma 5.2),
  `DickeCoverEnumerator` (a `CoverEnumerator` for an arbitrary integer
  base target and group, with the batched candidate decision and the
  complete pair list), `DickeSliceMatcher` (the H^6 matcher with the rhs
  table and the Dicke confirmation), `hidden_lift` (stage 0).
- `step_i_stage0.py`, `step_j_smoke.py`, `step_k_controls.py`,
  `step_l_census.py`, `step_m_visibility.py`: as described above.
- `data/census_D72_3.json`, `data/census_W7_3.json` (complete),
  `data/census_*_4_*.json` (pivot samples), `data/stage0_W7_0_272_p2_hits.json`
  (the 1,622 rank-4 decompositions of W_7 in the verifier's parametrisation).

## 6. Deep-stage pipeline: hidden-term matcher, degenerate lists, batches (2026-09-23, later)

Everything here was built and measured on the laptop in about 2.5
CPU-hours (one process, nice 19, 600 s cap per run); the census and the
production batches were not run. Notation as in section 5. Points of
F_2^3 along the three sliced qubits are written as integers with qubit 0
the most significant bit, so e_0 = 4, e_1 = 2, e_2 = 1, and the base point
is 0.

### 6.1 What was built

`hidden_match.py` (`HiddenMatcher`). One matcher for every visible count
v in {2, 3, 4}: the visible terms are a full v-cover of the 000-slice
target (a multiset, repeats allowed), the 4 - v hidden terms are unborn
until the first processed point where the residual of the equation is one
dictionary state (canonical-form lookup mod 65521 on two random
functionals, 274,625 residuals per point for three visible terms) or lies
in the span of two (pair kernel: every dictionary state reduced modulo
the residual, projective keys on three functionals, equal keys are the
candidate pairs, a zero key a state parallel to the residual, giving the
pair (a, a) of two hidden copies with a free split). Every term carries
its own base point and a dynamic basis: at a point with offset o from the
base, inside the span of the basis the code is the class product with one
free sign per basis pair (the structure lemma, as `composite_codes` in
`slice_cover.py`), outside it the term is absent or o is a new basis
vector with 64 free codes, and the new span may contain neither an offset
already marked absent nor, for a hidden term, its own base offset (that
would place it at 000). Hidden flats therefore miss 000 by construction;
Lemma 5.3's weight-1 first appearance is not imposed and is checked on
the hits. (Two hidden terms cancelling exactly at their common first
point leave a zero residual and are not born there; the six H2 items
were re-decided for that case in `H2_SOUNDNESS.md`, 2026-09-30, nothing
found.) The coefficient family is the cover's family extended by one
free column per hidden term; with all born coefficients pinned mod 65521
the no-birth case is meet in the middle on three functionals (the whole
equation mod 65521 on the candidates, then `Family.restrict` in the two
fields and over C), with a parameter left (the one dependent 3-cover of
D(4,2), the (a, a, b) multisets) a one-birth point uses the pencil test
rank(A, B, v) <= 2 as a cross product of three functionals against the
dictionary and the no-birth case `slice_cover._dense`. Points can be
solved in joint groups (stacked equations, options enumerated jointly per
term); the default order is [e_0], [e_1, e_0 + e_1], [e_2, e_0 + e_2,
e_1 + e_2, e_0 + e_1 + e_2], the composite point right after its two
coordinates, which is the interleaved join of section 5.7 item 2. The raw
candidate lists are memoized per run on (points, option codes, pinned
coefficients), and every candidate list with pinned coefficients passes a
batched complex least-squares check before the exact restrict. Hits are
confirmed against the full target in floating point and mod 2013265921
(`DickeSliceMatcher.confirm`) and `dicke_cover.genuine` decides rank 4.

`degenerate_lists.py`. The v = 4 dependent covers by the three routes of
the H^6 enumerator (a full 3-cover plus a state of its span; a 2-cover
plus a pair parallel modulo it, by the residue kernel; a 2-cover plus two
states of its span), the repeated multisets with every merged coefficient
nonzero (pools T u span(T) and T_2 u span(T_2), accepted by the H^6 `ok`),
the cancelling pairs T_2 + (b, b) with b outside T_2 u span(T_2), reduced
to one representative per orbit of the admissible group acting on the
pairs (T_2, b) (union-find over the dictionary permutations), and the
v = 3 repeated multisets (a, a, b). Written with their sha256 to
`data/degenerate_{D72,W7}.json`. The completeness count is the one of
`docs/notes/qutrit_m4_rank5_review.md`, section 2.2, at rank 4: a
dependency k of four distinct states with ratios c_i / k_i on its
support; a singleton ratio value at j leaves an independent full 3-cover
with u_j in its span (route one), the pattern (2, 2) leaves a full
2-cover with the pair parallel modulo it (route two), rank 2 puts every
state in the span of a 2-cover (route three), and all ratios equal is
impossible since chi of the base target is 2.

`deep_common.py`, `partition.py`, `batch.py`, `aggregate.py`,
`certificate.py`, on the H^6 model. Stages: A (independent full 4-covers
from the census, hidden matcher with no hidden term), B (dependent
4-covers, `DickeSliceMatcher` with the coefficient family), C (repeated
4-covers including the cancelling pairs, `DickeSliceMatcher` with
blocks), H3 (independent, dependent, and (a, a, b) 3-covers plus one
hidden term), H2 (the complete pair list plus two hidden terms). The
partition merges the 4-cover census files (`data/census_<which>_4_*.json`
from `step_l_census.py`, whose pivot ranges must tile the orbit list),
forms the item list with the degenerate list, and groups each stage
round robin into batches of about 600 s at the rates of
`data/rates_<which>.json`. A batch re-decides every hit from its phase
codes mod 2013265921 and numerically, records a refused run, a raised run
(including one over `--cover-cap` seconds), or a disagreeing hit as
`undecided` (exit 1), and exits 2 with DECOMPOSITION FOUND when a D(7,2)
hit is the target in the span of four independent terms with nonzero
coefficients. The aggregate checks the partition hash, the census files
and their tiling, the degenerate list hash and a fresh enumeration, the
item tiling, both hashes of every batch, every `undecided` and `refused`,
every stored hit, and re-runs `--recheck K` batches drawn by
`--recheck-seed S`; the certificate prints `CERTIFIED chi(D(7,2)) >= 5`
when the D72 aggregate passes and stage 0 recorded no hit, and
`CERTIFIED chi(W_9) >= 5` when the W7 aggregate passes, stage 0 covers
the 272 W_6 bases to presence pattern 3, and the two lifts W_7 -> W_8 ->
W_9 (`dicke_lib.lift_all_to`, Lemma 5.4) of every rank-4 decomposition of
W_7 found return nothing. Smoke test: a scratch partition of 5 stage A,
3 stage C, and 2 stage H3 items of D(7,2) ran as three batches (0.14 s,
0.25 s, 2.8 s per item, no hit), and the aggregate refused it for the
partial census and the item tiling, as it should.

### 6.2 Controls

Planted decompositions (`step_o_planted.py`: random visible terms at 000
and hidden terms at a random weight-1 base point, random flats, codes,
signs, and Gaussian-integer coefficients, target their sum, matcher given
the visible cover and the hidden count):

| hidden | recovered | missed | over the cap | cap | time of the recovered |
|---|---|---|---|---|---|
| 0 | 6 of 6 | 0 | 0 | 60 s | 0.06 s mean |
| 1 | 9 of 10 | 0 | 1 | 60 s, 100 s | 0.4 s to 9.4 s |
| 2 | 3 of 9 | 0 | 6 | 60 s to 240 s | 60 s, 75 s, 140 s |

No planted decomposition was missed by a finished run; the two-hidden
runs that finished took 60 to 140 s, dominated by the pair kernel at the
first point (4,225 residuals, each a pass over 36,720 states) and by the
number of birth states it produces.

W_7 stage-0 decompositions (`step_n_hidden_controls.py`, the 1,622 of
section 5.3; the best triple sees three terms for 1,332 and four for
290, as in 5.4 item 5). The 1,332 decompositions whose best triple sees exactly three terms lie on
14 distinct (3-cover, one hidden) bases: (79, 180, 665), (79, 220, 650),
(79, 231, 641), (79, 1586, 4082), (79, 1586, 4085), (79, 4082, 4085),
(180, 231, 543), (220, 231, 519), (231, 782, 3424), (231, 782, 3459),
(231, 3424, 3459), and the three (a, a, b) multisets (519, 665, 665),
(553, 641, 641), (3424, 10824, 10824), carrying 22 to 306 decompositions
each. With a 30 s cap per base (600 s for the run) every one of the 14
bases exceeded the cap: 0 recovered, 0 missed, 1,332 over the cap. The
control is not passed. Every base is Pauli-related (79, 180, 220, 231 are
the four basis states of W_4 and the other states are translates or
two-point states in their orbits), so the first coordinate equation has
hundreds to thousands of cancelling solutions (760 to 1,981 at e_0 in the
verbose runs) and the second point group tens of thousands of states
(81,431 after {e_1, e_0 + e_1} on the first base, against 933,295 with the
plain order); the matcher itself recovers random planted v = 3
decompositions in seconds and runs the random D(4,2) 3-covers of the
census in 10 s on average, so the failure is the join explosion of 5.4
item 5 transferred to the hidden stage, not the birth logic. Every
rank-4 decomposition of W_7 found so far lives on such a base, which is
expected from their structure (basis states and Bell-type terms), and it
means the W_7 enumeration is exactly the hard case for this matcher.

All-visible point covers (v = 4, 290 decompositions on 11 distinct
bases, the join explosion of 5.4 item 5): with the plain order the four
bases run, (79, 79, 1586, 4082), (79, 79, 1586, 4085), (79, 180, 220,
231) with its 155 decompositions, and (79, 231, 641, 641), all exceed a
50 s cap. On (79, 180, 220, 231) the interleaved default order gives 760
solutions at e_0 and 84,324 states after {e_1, e_0 + e_1} (against
933,295 after two plain coordinate slices), and the run did not finish
within 600 s; the fully joint first group {e_0, e_1, e_0 + e_1} did not
finish either. The interleaved join therefore cuts the state count by a
factor of eleven at that stage but does not bring the Pauli-related
covers within reach in Python, and the recovery of a W_7 decomposition
from that cover (section 5.7 item 2) is not demonstrated. The cause is
structural: the four base states are the four basis vectors of W_4, so
each coordinate equation has 3,076 cancelling solutions (one term at
|0000>, two others cancelling at any of the 16 positions with any of the 4
phases), and consistency only bites at the composite points. The block
treatment of `slice_cover.py` (one Pauli orbit as one block) would make
the slice equations trivial and move the whole cost into the
reconstruction, which is the same enumeration. A compiled joint solve, or
a formulation that fixes the cancelling pairs' positions first, is the
open item for these covers; they are a small, identifiable set (the
covers whose states lie in one Pauli orbit; 11 bases carry all 290
all-visible W_7 decompositions).

### 6.3 The cancelling pair: argument and status

Setting: a rank-4 decomposition with base multiset T_2 + (b, b) at 000,
T_2 a full 2-cover, the two copies s_1, s_2 of b with c_1 s_1 + c_2 s_2
vanishing on the 000 slice. The H^6 recipe runs a block for every b in
the dictionary, 36,720 x 6 (D) or 36,720 x 15 (W) block runs.

Reduction that holds: the admissible group G of Lemma 5.2 permutes the
2-covers and the dictionary together and carries decompositions to
decompositions, so one representative per G-orbit of the pairs (T_2, b)
suffices. `degenerate_lists.py` finds 1,681 orbits on the 220,305 pairs
for D(4,2) (|G| = 384) and 747 on the 550,770 pairs for W_4 (|G| =
12,288). Measured with `DickeSliceMatcher` (blocks): D(7,2) six
representatives 9.3 s mean, 0.1 s median, 55.5 s max (the slow one has
coordinate solution counts 150, 2100, 25800); W_7 four representatives
0.1 s each. So the cancelling-pair list costs about 1,681 x 9 s = 4
CPU-h for D(7,2) and under one CPU-hour for W_7. The 36,720-fold factor
of 5.5 is gone by symmetry, not by the hidden-term argument.

The hidden-term argument, and where it stops. Write s = c_1 s_1 + c_2 s_2
for the joint contribution of the pair (a 7-qubit vector vanishing on the
000 slice). If s is nonzero at some weight-1 point e_k, the pair is
"jointly born" there in the language of the hidden matcher: at e_k the
residual of the visible pair T_2 is s(e_k) = c_1 s_1(e_k) + c_2 s_2(e_k),
each summand zero or a phased Pauli translate of b, so it is one
dictionary state or the span of two, and the v = 2 pair kernel lists it.
What the hidden matcher then does not allow is the continuation: the
copies' flats contain 000, while a born hidden term may not return to
000. The fix is mechanical: allow a born term's span to contain its base
offset when at least two born terms do, and add the 000 point as an extra
equation for the born terms with right-hand side zero (their
contributions at 000 must cancel, which for two copies of b means equal
class at 000 and c_1 i^{l_1} + c_2 i^{l_2} = 0). This is not implemented,
and the reduced cancelling-pair list is kept in stage C instead.

What is still assumed if one wanted to drop the list: that s is nonzero
at some weight-1 point. The negation, s vanishing at 000 and at e_0, e_1,
e_2, leaves s supported on the four points of weight >= 2, and I could
close it only in special cases. Both flats F_1, F_2 (subspaces through
0) then contain the same coordinate vectors E, with equal classes and a
constant phase ratio there, and s is determined by the two quadratic
forms and the codes at the non-coordinate basis points. When F_1 = F_2 =
span(E) and the copies differ only in the pair signs, s is the
restriction of s_1 to the set where the sign difference is 1; for a
single differing pair sign that set is a line of F_2^3 with a coordinate
fixed to 1, so s is one stabilizer state and T_2 + s is a rank-3
decomposition of the target (excluded, chi >= 4 for both targets); for
the sum of all three pair signs it is the non-flat set {110, 101, 011,
111}, s is the sum of the restrictions to two parallel lines, each with a
coordinate fixed to 1, and T_2 plus those two terms is a rank-4
decomposition with a fixed-1 coordinate, which stage 0 enumerates
completely (for D(7,2) it found none, so the configuration cannot occur;
for W_7 the alternative decomposition is in the stage-0 list but the
original term set {T_2, s_1, s_2} is a different decomposition and would
have to be listed separately for the lift). When one flat has a
non-coordinate basis point the other lacks, s at that point is a single
term restricted to a line or point with a fixed-1 coordinate, and the
same stage-0 argument applies to the part of s outside the common flat,
but the part inside the common flat can have unequal moduli at different
points (phase ratios 1 - i, 2, 1 + i on three points of a plane), and I
have no argument that it is a sum of at most two stabilizer states
supported on fixed-1 flats. So the argument does not close in general.
For W_7 there is the further point that a cancelling pair yields a
distinct term set even where an equivalent fixed-1 decomposition exists,
so completeness of the W_7 list needs the pair enumerated in any case.
Decision: keep the cancelling-pair list, reduced by symmetry, at about 4
CPU-h for D(7,2) and under 1 CPU-h for W_7.

### 6.4 Census and partition sizes

The 4-cover census is still the sampled one of section 5.3: D(4,2)
pivots 0, 1, 240, 340 of 355 (8,572 covers), W_4 pivots 0 to 5, 80, 120
of 124 (29,095 covers). The full census was not run: the projection is 3
to 8 CPU-h for D(4,2) and 1 to 3 CPU-h for W_4, and the laptop budget of
this session (about 3 CPU-h) went to the matcher controls and the cost
measurements. `partition.py --allow-partial-census` over the files present
gives the batch counts below; a partition over a partial census never
certifies (`census4_complete` is false and the aggregate reports the
missing pivot ranges).

| | D(7,2) | W_7 |
|---|---|---|
| A, independent 4-covers (sampled pivots) | 8,572 | 29,095 |
| B, dependent 4-covers | 14,109 | 23,167 |
| C, repeated 4-covers, merged coefficients nonzero | 9,972 | 4,599 |
| C, cancelling-pair representatives | 1,681 (of 220,305) | 747 (of 550,770) |
| H3, 3-covers plus one hidden (independent, dependent, (a, a, b)) | 3,317 + 1 + 12 | 1,518 + 0 + 30 |
| H2, 2-covers plus two hidden | 6 | 15 |
| items in the partial partition | 37,670 | 59,171 |
| batches of about 600 s at the stored rates | 326 | 371 |

Multiplicity patterns of the repeated lists: D (2,1,1) 11,635, (3,1) 12,
(2,2) 6; W (2,1,1) 5,301, (3,1) 30, (2,2) 15.

### 6.5 Measured rates and projected cost

Laptop, one process, `step_p_measure.py` (random bases from each list,
per-base cap):

| stage | D(7,2) | W_7 |
|---|---|---|
| A, hidden matcher, no hidden term | 0.14 s per item (smoke batch, 5 items); 0.06 s on planted covers | not measured; same code |
| B, `DickeSliceMatcher`, kappa 1 | 5 of 6 in 0.6 to 2.0 s, 1 over a 40 s cap | not measured |
| C, repeated, merged nonzero | 6 of 6, 0.9 s mean, 2.4 s max | not measured |
| C, cancelling pairs | 6 of 6, 9.3 s mean, 55.5 s max | 4 of 4, 0.1 s |
| H3, independent 3-covers | 12 of 12, 10.3 s mean, 2.7 s median, 50.2 s max | 6 of 6, 1.0 s mean, 2.2 s max |
| H3, dependent 3-cover (pencil path) | 1 base, over a 200 s cap (before the pencil path: raised at 2.0e6 dense candidates after 70 s) | none |
| H3, (a, a, b) (pencil path) | 2 of 2 over an 80 s cap (before: raised at 2.1e6 candidates) | not measured (30 bases) |
| H2, two hidden | 3 bases, all over caps of 400 to 450 s | not measured (15 bases) |

Rates stored in `data/rates_{D72,W7}.json` (A 0.1, B 8, C 3 (D) or 1
(W), H3 10.3 (D) or 1.0 (W), H2 1,800 s as a floor). Projections at
those rates over the partial partitions: D(7,2) 54 CPU-h (A 0.2, B 31,
C 10, H3 9.5, H2 3), W_7 62 CPU-h (A 0.8, B 51, C 1.5, H3 0.4, H2 7.5).
The B figure is the dominant uncertainty: it comes from six D bases, five
fast and one over the cap, and the H^6 experience (dependent covers at
9 s each) is the basis for the 8 s rate. With the full census stage A
grows to 3e4 to 1e5 covers for D and about 1e5 for W at 0.1 s, one to
three CPU-h more. The two-hidden stage is the one item without a
finished measurement on either target: on the pod it is 6 + 15 bases,
each a batch of its own with no cover cap, and it should be started first
so that its true cost is known early. The Pauli-related all-visible
covers (stage A, at most a few dozen per target) will exceed any cover
cap and land in `undecided`, which fails the aggregate until they have a
treatment; they must be identified from the batch records and handled
separately.

### 6.6 Pod commands

From the repository root on the pod, `PYTHONUNBUFFERED=1`, one process
per command, 16 at a time through `xargs -P 16`; every command is
`nice -n 19 uv run --extra challenge --extra test python`, abbreviated
`RUN` below.

Census (both targets, per-pivot ranges of about 600 s; the early pivots
are the slow ones, so the first ranges are single pivots):

    for r in "0 1" "1 2" "2 3" "3 6" "6 12" "12 24" "24 48" "48 96" "96 160" "160 240" "240 355"; do echo $r; done \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/step_l_census.py D72 4 --pivots {}'
    for r in "0 1" "1 2" "2 3" "3 4" "4 5" "5 6" "6 12" "12 24" "24 48" "48 80" "80 124"; do echo $r; done \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/step_l_census.py W7 4 --pivots {}'

The ranges must tile [0, 355) and [0, 124) exactly (the partition checks
it); the existing sampled files `census_*_4_0_1.json`, `_240_241`,
`_340_341`, `_0_6`, `_80_81`, `_120_121` are superseded and should be
deleted before the census so that the ranges do not overlap.

Stage 0 for W_7, presence pattern 3 (12.8 CPU-h, 272 bases in ranges of
about 4):

    seq 0 4 271 | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/step_i_stage0.py W7 --bases {} $(({}+4)) --max-present 3'

Lists, partitions, batches, aggregate, certificates:

    RUN research/private_dicke/degenerate_lists.py D72 --write
    RUN research/private_dicke/degenerate_lists.py W7 --write
    RUN research/private_dicke/partition.py D72 --target-s 600
    RUN research/private_dicke/partition.py W7 --target-s 600
    seq 0 $(python3 -c "import json; print(json.load(open('research/private_dicke/data/partition_D72.json'))['batches'] - 1)") \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/batch.py D72 {} --cover-cap 3600'
    seq 0 $(python3 -c "import json; print(json.load(open('research/private_dicke/data/partition_W7.json'))['batches'] - 1)") \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/batch.py W7 {} --cover-cap 3600'
    RUN research/private_dicke/aggregate.py D72 --recheck 3 --recheck-seed 20260923
    RUN research/private_dicke/aggregate.py W7 --recheck 3 --recheck-seed 20260923
    RUN research/private_dicke/certificate.py D72 --recheck 3 --recheck-seed 20260923
    RUN research/private_dicke/certificate.py W9 --recheck 3 --recheck-seed 20260923

Results go to `research/private_dicke/results/<which>/batch_<K>.json`; a
batch that exits 1 lists its undecided items, and the aggregate does not
pass while any exists. Run the H2 batches (the last stage in the
partition order) first to learn their cost.

### 6.7 Files

- `hidden_match.py`: `Term`, `HiddenMatcher` (6.1).
- `degenerate_lists.py`, `data/degenerate_{D72,W7}.json` (hashed).
- `deep_common.py`, `partition.py`, `batch.py`, `aggregate.py`,
  `certificate.py`, `data/rates_{D72,W7}.json`,
  `data/partition_{D72,W7}.json` (partial census).
- `step_n_hidden_controls.py` (W_7 controls by visible count),
  `step_o_planted.py` (planted controls), `step_p_measure.py` (rates).

## 7. Pauli-related covers: the two-pass matcher (2026-09-23, later)

Everything here was built and measured on the laptop in about 1.5
CPU-hours (one process, nice 19, 60 s cap per base unless stated; the
laptop carried another project's load, and repeated runs of the same base
differed by up to a factor of two, so every time below is a rough figure).
Notation as in sections 5 and 6. The census files and the degenerate lists
were not touched: `data/degenerate_{D72,W7}.json` verify their stored
sha256 (356b835a..., 3e4543cb...), the census files carry the digests
6ad544c8 (D72 3), ecdfe2da, 3a44c6e9, 45e5a53e (D72 4 samples), f57ea760
(W7 3), f7036e01, ff9b37cf, e1f09396 (W7 4 samples), and `git diff` on
`data/` is empty.

### 7.1 The problem and the treatment chosen

Section 6.2 left every base carrying a known rank-4 decomposition of W_7
undecided: on the point cover (79, 180, 220, 231) and on the 14 bases of
the 1,332 decompositions with three visible terms, the first coordinate
equation has 760 to 1,981 solutions that differ only in where and with
which phase a pair of Pauli-related terms cancels, and the product over
the coordinates does not close. Of the three treatments proposed, the
block reconstruction (a) moves the whole cost into `reconstruct_block`,
which is the same enumeration (section 6.2); the algebraic exclusion (c)
was not attempted, since (b) closes the control for W_7 as well as
D(7,2). What was implemented is a form of (b): the geometry of a
decomposition is enumerated before its phases, and within the geometry
the presence pattern before the positions.

`pauli_match.py`. Every term is a stabilizer state, so along the sliced
qubits it is nonzero exactly on a flat of F_2^3 (a subspace W_i for a
visible term, one of the 35 affine flats missing 000 for a hidden one),
and at every point of its flat its slice is supported on a coset B + a(x)
of the direction space of its base support B, with a affine on the flat.

1. Presence. At a point x the set T(x) of present terms must admit
   cosets whose pointwise sums can be balanced; this is a table over the
   subsets of the terms, computed once per cover from the pinned
   coefficients. For the four basis states of W_4 it is the parity
   condition |T(x)| odd at weight one and even at weight two or three,
   which leaves 192 of the 16^4 presence patterns, and in every one of
   them each weight-1 point sees exactly one term. Patterns are reduced
   to one representative per orbit of the permutations of the three
   sliced qubits (they fix every Dicke slice target, the base point and
   the cover); the hits of the orbit are the permuted hits of the
   representative.
2. Positions. Point by point in the interleaved order, only the coset of
   every present term is enumerated (2^{4 - dim B} choices at a new basis
   offset, determined inside the span), pruned by the pointwise necessary
   condition: at every position y the set S(y) of terms whose coset
   contains y must admit fourth-root phases omega with sum_{S(y)} c_i
   omega_i = rhs_x(y). The hidden coefficient is unknown but pinned up to
   a fourth root by every position the hidden term occupies (c_h omega =
   rhs - sum_{S(y)} c_i omega_i), a finite universe of values determined
   by the cover; the hidden term carries the admissible subset as a bit
   mask, intersected at every position, and dies when it empties. A
   hidden term is born at the first point of its flat as a support flat B
   that contains every position the visible terms cannot balance, lies
   inside the positions some term or the right-hand side occupies, and
   leaves an admissible coefficient. For the point cover the positions
   are forced: 192 patterns give 168 skeletons (52 orbit representatives)
   in 0.5 s.
3. Families. With a parameter in the coefficient family (the (a, a, b)
   multisets and the dependent 3-covers, kappa = 1) the parameter is
   branched: a visible group equation that depends on lambda pins it, so
   the finite set of pinned values over all groups, phases, and
   right-hand sides is enumerated (each a pinned cover as above; values
   making a visible coefficient vanish are dropped), plus one generic
   branch in which a visible group is feasible only when its equation
   holds identically in lambda. A decomposition with lambda outside the
   pinned set meets no pinning group, so the branches are exhaustive.
4. Phases. `PhaseSolver` enumerates, on each skeleton, the codes whose
   support is the skeleton's coset (4 phases times 2^{dim B} characters at
   a basis offset, the pair signs of the structure lemma at a composite
   offset), checks the slice equation position by position (sums of at
   most four Gaussian rationals, decided at 1e-7), births the hidden term
   when the residual is a phased dictionary state with the skeleton's
   support, and confirms every complete assignment exactly
   (`DickeSliceMatcher.confirm`, floating point and mod 2013265921).
   The generic branch runs `HiddenMatcher` with the skeleton as a
   restriction (`Term.geo`, `HiddenMatcher.birth_plan`, new in
   `hidden_match.py`); on the point cover and the two hidden bases run
   both ways the two solvers return the same hit sets (456, 708, 76).

Completeness rests on: every flat and every coset is enumerated; the
feasibility tables are necessary conditions; the lambda branches are
exhaustive; the symmetry acts on patterns, and the pattern list is
checked to be closed under it; the phase pass enumerates every code of
the skeleton's coset. Nothing from Lemma 5.3 is imposed. Where the two
matchers were run on the same base they agree, and every hit is
confirmed against the full target.

Two side changes: `FastTermOptions` in `hidden_match.py` builds the class
product table from a hash of the 64 phased translates (about 50 times
faster than `code_of`, which mattered once hidden terms were born with
many distinct base states), and `HiddenMatcher.run` takes a `fam`
argument (a branch's pinned family) and a `skeleton`.

### 7.2 Controls

W_7 stage-0 decompositions (`step_n_hidden_controls.py --matcher pauli
--cap 60`, the 1,622 of section 5.3, grouped by base):

| control | bases | recovered | missed | over 60 s | time per finished base |
|---|---|---|---|---|---|
| v = 4, all-visible (290 decompositions, 11 bases) | 9 of 11 finished | 197 | 0 | 93 on (79, 231, 641, 641) and (220, 231, 519, 519) | 0.6 s on (79, 180, 220, 231) (155 decompositions, 456 genuine hits); 18 s on the seven bases with two point copies (kappa = 1, 38 branches); 51 s on (220, 220, 231, 519) |
| v = 3, one hidden (1,332 decompositions, 14 bases) | 10 of 14 finished | 924 | 0 | 408 on (79, 4082, 4085), (231, 3424, 3459), (519, 665, 665), (553, 641, 641) | 8 s on the five bases with a plane state, 46 to 54 s on the five point-and-line bases (2,012 patterns, 50 skeletons, 708 genuine hits each), 34 s on (3424, 10824, 10824) |

Section 6.2's failed control is therefore closed for the point cover and
for 10 of the 14 bases; no finished base missed a decomposition, and the
point cover carries 456 rank-4 decompositions of W_7 (the stage-0 list
knew 155 of them, those with a fixed-1 coordinate and presence pattern at
most 2; the other 301 are new). Run without the cap, (519, 665, 665)
finishes in 163 s with 411 genuine hits (4,960 skeletons, 390 phase
states, the phase pass at about 30 ms per skeleton), and (79, 4082,
4085) reaches 47,333 skeletons in 50 s and did not finish its phase pass
within 100 s. The four bases over the cap share one structure: a pair of
states of equal coefficient modulus and equal support dimension (the
plane pair 4082, 4085 with c = 1/2 each; two copies of a line state),
which the pointwise table lets cancel at any common coset, so the
geometric pass enumerates completions that only the phases kill. This is
the same weakness in a smaller form: positions freed by a cancelling
pair. It is now confined to bases with such a pair.

Planted decompositions (`step_o_planted.py --matcher pauli --hidden 1,0
--count 10 --cap 60`; the symmetry reduction is switched off, since a
planted target is not symmetric): hidden 0, 10 of 10 recovered, 0.48 s
mean, 2.1 s max; hidden 1, 9 of 10 recovered, 0 missed, 1 over the cap
(a cover with a full-support term). Two hidden terms are not supported by
the two-pass matcher (H2 stays with `HiddenMatcher`).

### 7.3 Rates and the hybrid

`step_q_pauli_rates.py` (random items from the census and degenerate
lists, 60 s cap):

| stage | D(7,2) | W_7 |
|---|---|---|
| A, independent 4-covers | 7 of 8 in 0.17 s (median 0.17 s), 1 over the cap | 5 of 6, 0.80 s mean, 0.20 s median, 3.1 s max, 1 over the cap |
| H3, independent 3-covers | 6 of 8, 0.62 s mean, 0.03 s median, 3.5 s max, 2 over the cap | 5 of 6, 3.3 s mean, 0.06 s median, 8.8 s max, 1 over the cap |
| H3, (a, a, b) | 6 of 8 in 1.4 s, 2 over the cap | not measured (30 bases) |
| H3, dependent 3-cover | the one base over the cap | none |

The items over the cap are of the class above: the D(7,2) outliers (0,
2083, 11496, 13675) and (167, 12659, 26192) contain two full-support
states with coefficients (1 +- i)/2, which balance any position, so the
pointwise table prunes nothing. On exactly these covers the hidden
matcher is fast (0.1 s at stage A, 10 s at H3 for D(7,2), section 6.5),
and on the Pauli-related covers the two-pass matcher is fast where the
hidden matcher does not finish. `batch.py` therefore runs stages A and H3
as a hybrid (`--matcher hybrid`, the default): `HiddenMatcher` under
`--first-cap` seconds (default 60), then, on a timeout, `PauliMatcher`
under the cover cap; both are complete searches, so either result decides
the item, and the record stores which matcher decided each item
(`matcher_used`). Smoke test on a scratch partition of two W_7 stage A
items and two H3 items, with a 20 s first cap and a 240 s cover cap: each
batch decided one item with the hidden matcher and the Pauli-related one
with the two-pass matcher, 456 and 76 rank-4 decompositions, no
undecided item.

`data/rates_*.json` and the partitions are unchanged: the hidden matcher
still runs first, so the bulk rates of section 6.5 stand, and the hybrid
adds at most first cap plus the two-pass time on the covers that fall
through.

### 7.4 Revised projected cost

D(7,2): the section 6.5 figure of 54 CPU-h stands as the bulk (B 31,
C 10, H3 9.5, H2 3, A 0.2, plus 1 to 3 CPU-h for stage A with the full
census). The Pauli-related stage A and H3 covers, which were going to
land in `undecided` and block the aggregate, now cost about 60 s (first
cap) plus 0.5 to 50 s each, at most a few dozen items, under 1 CPU-h.
The remaining risk items are the 12 (a, a, b) bases and the dependent
3-cover: with the hidden matcher's pencil path over its 80 to 200 s caps
(6.5) and the two-pass matcher finishing 6 of 8 in 1.4 s, budget them at
one cover cap each, 13 x 600 s = 2 CPU-h; two or three may still be
undecided and would need a longer cap or a case analysis. Total about
57 CPU-h, four hours of wall time on the 16-vCPU pod.

W_9 via W_7: 62 CPU-h as the bulk (B 51, H2 7.5, C 1.5, A 0.8, H3 0.4),
plus the Pauli-related bases: 10 of the 14 known H3 bases finish in 8 to
54 s, the point cover in 0.6 s. The four bases with an equal-modulus
pair are the open cost item: (519, 665, 665) needs about 170 s, (553,
641, 641) is of the same type, and the plane pairs (79, 4082, 4085) and
(231, 3424, 3459) exceed 100 s with 47k skeletons; give the H3 batches a
cover cap of 1,800 s and expect these four either to finish or to be
the only undecided items of the W_7 run. The two v = 4 bases with a
repeated line state, (79, 231, 641, 641) and (220, 231, 519, 519), are
stage C items in the pipeline (repeated 4-covers, `DickeSliceMatcher`
with blocks), which this session did not measure on them. Total about
64 CPU-h plus the lifts of every W_7 decomposition found: the count is
now known to exceed the 1,622 of stage 0 by at least 301 on the point
cover alone, so the lift step (2 to 5 s each, 6.5) grows accordingly, to
perhaps 3 to 6 CPU-h.

### 7.5 Pod commands

The commands of section 6.6 are unchanged except for the batch runs,
which take the new flags; the recommended form is

    seq 0 $(python3 -c "import json; print(json.load(open('research/private_dicke/data/partition_D72.json'))['batches'] - 1)") \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/batch.py D72 {} --cover-cap 3600 --first-cap 60'
    seq 0 $(python3 -c "import json; print(json.load(open('research/private_dicke/data/partition_W7.json'))['batches'] - 1)") \
      | xargs -P 16 -I{} sh -c 'RUN research/private_dicke/batch.py W7 {} --cover-cap 3600 --first-cap 60'

(`--matcher hybrid` is the default; `--matcher hidden` reproduces the
section 6 behavior, `--matcher pauli` runs the two-pass matcher alone).
Before the launch, rerun the two controls above on the pod as a check of
the environment:

    RUN research/private_dicke/step_n_hidden_controls.py --v 4 --cap 300 --matcher pauli
    RUN research/private_dicke/step_n_hidden_controls.py --v 3 --cap 300 --matcher pauli

### 7.6 Files

- `pauli_match.py`: `GeoTerm`, `Coefficients`, `parameter_values`,
  `pin_family`, `Skeletons` (presence table, patterns, orbit
  representatives, positions with the hidden-coefficient universe,
  births), `PhaseSolver`, `PauliMatcher` (the interface of
  `HiddenMatcher.run`; `mode="presence"` keeps the pattern-only variant,
  measured 20 times slower on hidden bases and not used).
- `hidden_match.py`: `FastTermOptions`, `Term.geo`, `ANY`,
  `HiddenMatcher.birth_plan`, `run(..., skeleton=, fam=)`.
- `batch.py`: `--matcher hybrid|pauli|hidden`, `--first-cap`,
  `matcher_used` in the record.
- `step_n_hidden_controls.py --matcher pauli`, `step_o_planted.py
  --matcher pauli`, `step_q_pauli_rates.py`.

## 8. Stage C on the pod: the reshape error and the two timeouts (2026-09-25)

Laptop, one process, nice 19, at most 600 s per run. Notation as in
sections 5 to 7.

### 8.1 What the pod reported

The D(7,2) run (`batch.py D72 K --matcher hybrid --cover-cap 3600
--first-cap 60`) left three stage C items undecided: batch 297, cover
(167, 167, 21746, 21746), raised `ValueError: cannot reshape array of
size 0 into shape (0,newaxis)` in `slice_cover.solve_slice`; batches 300
and 302, covers (1285, 5211, 5211, 7961) and (1285, 15587, 15587, 21746),
over the 3600 s cover cap.

### 8.2 The reshape error

Root cause. `slice_cover.solve_slice` computes the parameter columns of
the coefficient family as `K1[ords].reshape(r, -1)` with `r = len(opts)`
the number of ordinary (unrepeated) terms and `ords` their positions in
the family. On the (2, 2) multisets a, a, b, b both distinct states are
blocks, so `r = 0`, `K1[ords]` is an empty (0, kappa1) array, and numpy
refuses to infer the `-1` of a reshape from an empty array. The family
itself is in order (kappa = 0: {a, b} is an independent full 2-cover, so
both merged coefficients are pinned); nothing about the mathematics is
degenerate, and the raise happens before the first slice equation is
solved. The same line is in `research/qutrit_m4_rank5/matcher.py`, where
no (2, 2) base occurs at rank 5 with three distinct states. Every (2, 2)
item reaches this line: 6 of D(7,2) (the six full 2-covers of D(4,2)
doubled) and 15 of W_7; the (3, 1) and (2, 1, 1) items have r >= 1 and
the cancelling pairs r = 2, so no other stage C pattern does.

Correct behavior at r = 0. The slice equation reads "block contributions
= rhs", so a translate choice (a set of at most g translates per block)
solves it exactly when rhs lies in the span of the chosen translates,
which is the case the generic routine would have handled correctly after
the reshape (its hash step returns the empty combination exactly when
the projected rhs vanishes on a random functional, and `Family.restrict`
on the projected system with all-zero columns decides P rhs = 0 in the
three fields). Since the private branch does not touch
`verify_challenge/`, the fix is `dicke_cover.solve_slice`, a wrapper that
delegates every base with an ordinary term to the generic routine and
handles r = 0 directly (annihilator of the chosen translates mod P1
first, then the exact restriction), installed into `slice_cover`'s
namespace so that `SliceMatcher.run` and `_complete` take it. The public
one-line fix, `K1[ords].reshape(r, K1.shape[1])`, belongs in a public
pull request together with the same line of the qutrit matcher.

What happens next on that item. With the equation solved, (167, 167,
21746, 21746) joins 64, 256, 1024 coordinate solutions (4, 16, 64 states)
and then raises `UnpinnedFamily` at the block reconstruction: the two
blocks choose linearly dependent translates (one free coordinate in the
split of the residual between them), which the reconstruction cannot use
(`slice_cover.UnpinnedFamily`). The same happens on (167, 167, 1285,
1285). The three (2, 2) items over the 2-covers (3744, 10472), (3745,
10503), (3808, 10469) have no coordinate solution at all and decide in
1 s. The sixth, (1285, 1285, 21746, 21746), exceeds a 590 s cap in the
slice matcher: its coordinate join is trivial (256 solutions and one
state after each slice), and the whole time goes to the composite stage,
where the two blocks enumerate 137 x 137 translate sets per composite
equation per state; the hidden matcher decides it in 115 s (169 solutions
at e_0, none survive [e_1, e_0 + e_1]).

### 8.3 The two timeouts

Both are (2, 1, 1) items over the Pauli-related 2-cover (1285, 21746) of
D(4,2), with a repeated third state. Each matcher alone under a 590 s cap:

| cover | slice matcher | hidden matcher (no hidden term, kappa = 1) | two-pass matcher |
|---|---|---|---|
| (1285, 5211, 5211, 7961) | over the cap; coordinate solutions 140, 9,100, 591,500 (65, 4,225, 274,625 states), then 390 s in the composite stage without finishing | decided, 0 hits, 12 s | decided, 0 hits, 111 s |
| (1285, 15587, 15587, 21746) | over the cap; coordinate solutions 279, 23,157, 1,922,031 (83, 6,889, 571,787 states) | decided, 0 hits, 281 s | over the cap |

The time goes to the coordinate join: every coordinate equation has 65
(83) solutions per state and they are independent across the three
coordinates, so the joined state count is their product (the join
explosion of section 5.4 item 5 in the repeated setting; the repeated-pair
coefficient family and the block reconstruction are not the cost). The
hidden matcher's interleaved order and joint solve of [e_1, e_0 + e_1] cut
this to 12 s and 281 s, and it is a complete search on a repeated cover
(the (a, a, b) items of stage H3 already run through it). No cover cap
rescues the slice matcher on these two within a working day.

### 8.4 Treatment: the stage B/C hybrid

`batch.py` runs stages B and C as a hybrid, on the model of the stage A
and H3 hybrid of section 7.3: the slice matcher under `--first-cap`
seconds, then, on a timeout or on `UnpinnedFamily`, the hidden matcher
with no hidden term under the cover cap; both are complete searches, so
either result decides the item, `matcher_used` records `slice->hidden`,
and the record lists every fallback with its reason under `fallbacks`
(the aggregate does not read that list; it is diagnostic). `--bc-matcher
slice` or `hidden` runs one of them alone. The default first cap of 60 s
is above the 55.5 s maximum measured on the cancelling pairs (section
6.5) and far above the 1 s of the ordinary repeated items.

### 8.5 Controls and the decisions

Planted controls (`step_o_planted.py --matcher slice --pattern P`, new:
one random base state per part of the pattern, distinct random copies on
it at 000, every merged coefficient nonzero; `--matcher hidden --pattern
P` runs the fallback on the same construction):

| control | recovered | missed | over the cap | raised | cap | time of the recovered |
|---|---|---|---|---|---|---|
| slice, (2, 2) | 4 of 7 | 0 | 3 | 0 | 120 s | 4 s to 60 s |
| hidden, (2, 2) | 4 of 7 | 0 | 3 | 0 | 120 s | 72 s mean over all seven |
| slice, (2, 1, 1) | 4 of 4 | 0 | 0 | 0 | 120 s | 0.3 s mean |
| slice, (3, 1) | 2 of 5 | 0 | 3 | 0 | 120 s | 0.6 s |
| hidden, (2, 1, 1) | 5 of 5 | 0 | 0 | 0 | 120 s | 5.5 s mean, 7.9 s max |
| hidden matcher, hidden 0 (section 6.2 control) | 8 of 8 | 0 | 0 | 0 | 60 s | 0.03 s |
| two-pass matcher, hidden 0 (section 7.2 control) | 8 of 8 | 0 | 0 | 0 | 60 s | 0.3 s |

No finished run missed a planted decomposition and no run raised. The
planted (2, 2) and (3, 1) bases that exceed 120 s are random states with
full-support flats (a g = 2 block enumerates 137 translate sets per slice
equation, a g = 3 block 697, and the product over the blocks is taken
per state); the real (2, 2) items are much sparser.

The problem items through `batch.py` (scratch partitions of single items,
`--first-cap 60`):

| cover | pattern | path | decision | wall |
|---|---|---|---|---|
| (167, 167, 21746, 21746) | (2, 2) | slice raised UnpinnedFamily, hidden decided | 0 hits, 0 undecided | 55 s (cover cap 3600) |
| (167, 167, 1285, 1285) | (2, 2) | slice raised UnpinnedFamily, hidden decided | 0 hits | 55 s |
| (3744, 3744, 10472, 10472), (3745, 3745, 10503, 10503), (3808, 3808, 10469, 10469) | (2, 2) | slice | 0 hits | 1 s each |
| (1285, 1285, 21746, 21746) | (2, 2) | slice over the 60 s first cap, hidden decided (169, 1,001 point solutions) | 0 hits | 185 s |
| (1285, 5211, 5211, 7961) | (2, 1, 1) | slice over the first cap, hidden decided (206, 412) | 0 hits | 73 s |
| (1285, 15587, 15587, 21746) | (2, 1, 1) | slice over the first cap, hidden decided (769, 49,985) | 0 hits | 365 s |

Every one of the three pod items is decided negative (no rank-4
decomposition of D(7,2) on those bases), within a 590 s cover cap on the
laptop, so the pod's 3600 s cap has a margin of six or more. The slowest
fallback, (1285, 15587, 15587, 21746), spends its time in the joint solve
of [e_1, e_0 + e_1] on 769 states from e_0 (49,985 solutions).

### 8.6 Rerun on the pod

Files to sync into `/root/stabrank-dicke/research/private_dicke/`:
`dicke_cover.py`, `batch.py`, `step_o_planted.py`, `NOTES.md`. Then, from
the repository root (`RUN` as in section 6.6):

    RUN research/private_dicke/batch.py D72 297 --cover-cap 3600 --first-cap 60 --force
    RUN research/private_dicke/batch.py D72 300 --cover-cap 3600 --first-cap 60 --force
    RUN research/private_dicke/batch.py D72 302 --cover-cap 3600 --first-cap 60 --force

(`--matcher hybrid` and `--bc-matcher hybrid` are the defaults.) The
other items of those batches are re-run as well, since a batch record is
one file; their earlier decisions were made by the slice matcher within
the first cap and are reproduced by the same path. The W_7 run has 15
(2, 2) items, all of which would have raised the same error, and its
Pauli-related (2, 1, 1) items take the same fallback; the W_7 batches
should be launched with the synced files from the start.

### 8.7 Stage H3 timeouts: the equal-modulus same-support pair (2026-09-25, later)

The pod reported two H3 items over the 3600 s cover cap under the run's
defaults (`--matcher hybrid --first-cap 60`): (2035, 3454, 12245) in
batch 359 and (2035, 3563, 12244) in batch 360, both with one hidden term.

Geometry. 2035 is the two-point state |0101> + |0110> with coefficient 1;
3454, 3563, 12244, and 12245 are four states with the full even-weight
code {0000, 0011, 0101, 0110, 1001, 1010, 1100, 1111} as support and
real signs, with coefficients +1/2 and -1/2 in each cover (kappa = 0,
rank 3). D(4,2) = 2035 + (3454 - 12245)/2: the pair agrees at 0000,
0101, 0110, and 1111 and differs on the other four weight-2 strings.
No two of the four full-support states are Pauli-related (no X^a Z^b
carries one to a multiple of another; they differ by quadratic sign
patterns, that is, by CZ-type Cliffords), so the "translates" guess is
false. What they are is the class of section 7.2: two visible states of
equal coefficient modulus and the same support, which the pointwise
feasibility table lets cancel at any common coset, so the two-pass
matcher enumerates geometric completions that only the phases kill. The
two covers are images of one another under the swap of the last two
unsliced qubits (it fixes 2035 and D(4,2) and carries 3454 to 3563 and
12245 to 12244), which is why they fail together.

Each matcher alone, 590 s cap:

| cover | hidden matcher | two-pass matcher | hybrid (60 s first cap, then two-pass) |
|---|---|---|---|
| (2035, 3454, 12245) | decided, 0 hits, 182 s; point solutions 2,754 at e_0, 24,846 at [e_1, e_0 + e_1] leaving 60 states, none at the last group | over the cap (701,970 skeletons after 88 s, then the phase pass) | hidden matcher cut at 60 s, two-pass matcher stalls (the pod's failure; the local reproduction was stopped once the two single-matcher runs explained it) |
| (2035, 3563, 12244) | decided, 0 hits, 173 s; the same counts 2,754, 24,846, 60, 0 | over the cap (701,970 skeletons after 82 s) | same |

Where the time goes. In the hidden matcher it is the first coordinate
point and the second group: 2,754 births or cancellations at e_0 (the
pair's 64 x 64 code combinations against the two-point state leave many
residuals that are a single dictionary state), and the joint solve of
[e_1, e_0 + e_1] on 2,754 states. The pinned family costs nothing (kappa
= 0) and there is no rank-2 residual step (one hidden term). In the
two-pass matcher the geometric pass alone produces 701,970 skeletons on
223 presence patterns in 88 s, and the phase pass at about 30 ms per
skeleton (section 7.2) would need six hours: the pruning that makes the
two-pass matcher fast is exactly what the equal-modulus pair disables.
So the pod's failure is the hand-off: the hidden matcher is cut at 60 s
and the two-pass matcher then spends the remaining 3540 s.

How many H3 items share the shape. Of the 3,330 H3 items of D(7,2) (3,317
independent 3-covers, 1 dependent, 12 (a, a, b)), 1,950 contain a pair of
visible states with equal coefficient modulus and the same support (916
with the 8-point support, 911 with the full 16-point support, 120 with a
4-point and 3 with a 2-point support), and every one of the 58 H3
batches of the local partition carries some of them. The pair alone does
not make an item slow (section 6.5 measured 12 of 12 random H3 items in
10.3 s mean, 50 s max, and section 7.3 found the same class fast in the
hidden matcher), so the number that fall through the 60 s first cap is
the question. A random sample of 8 of the 914 independent 3-covers with
an 8-point equal-modulus pair, hidden matcher under 60 s: 7 decided in
2.2 s to 8.0 s (168 to 628 solutions at e_0, none survive the second
group) and 1, (1285, 20488, 29177), exceeded 60 s. At that rate about
one item in eight of the class, some 110 to 250 of the 1,950 pair items,
crosses the first cap, and each of them is then handed to the two-pass
matcher, where this class stalls; with about 57 H3 items per batch,
most of the 58 H3 batches would carry one or more of them. The two pod
items are the first of these, not an isolated pair. The slow ones are
those whose third state gives the first coordinate equation thousands of
solutions (2,754 on the pod items, against a few hundred on the fast
ones).

Treatment. `batch.py` gives the stage A and H3 hybrid a third leg:
hidden matcher under `--first-cap`, two-pass matcher under
`--second-cap` (default 120 s: on the pod the first patched H3 batches
with a 600 s second cap spent ten minutes per stalled item in the
two-pass leg, while the planted pair-class controls that the two-pass
matcher does decide take seconds), then the hidden matcher again under
what is left of the cover cap; every hand-off is recorded under `fallbacks`
and `matcher_used` says `hidden->pauli->hidden`. `--second-cap 0`
restores the section 7.3 behavior. The order is kept (hidden first)
because on the W_7 bases of section 7.2 the hidden matcher never
finishes and the two-pass matcher does, and the (519, 665, 665) type
there is also an equal-modulus pair, so a structural rule that skips the
two-pass matcher on this class would hurt W_7; the three-leg chain
serves both targets at the price of the second cap on the items where
the two-pass matcher stalls.

Controls (`step_o_planted.py --shape pair --hidden 1`: the first two
visible terms on distinct base states with the same 8-point support,
coefficients of equal modulus, one random hidden term, 90 s cap, seed
11): hidden matcher 6 of 6 recovered, 0 missed, 2.3 s mean, 4.5 s max;
two-pass matcher 5 of 6 recovered, 0 missed, 1 over the cap, 16 s mean
over all six. No finished run missed its planted decomposition, and the
two-pass matcher's one timeout on a planted base of this shape is the
same stall as on the pod items.

The two pod items through `batch.py` (`--first-cap 60 --second-cap 240
--cover-cap 590`): both decided with `hidden->pauli->hidden`, 0 hits, 0
undecided, 477 s and 474 s (60 s first leg, 240 s second leg, then the
hidden matcher in about 175 s; point solutions 2,754, 24,846, 0), the
hand-off recorded under `fallbacks`.

Rerun on the pod (files as in 8.6; `batch.py` is the one that changed
since):

    RUN research/private_dicke/batch.py D72 359 --cover-cap 3600 --first-cap 60 --second-cap 600 --force
    RUN research/private_dicke/batch.py D72 360 --cover-cap 3600 --first-cap 60 --second-cap 600 --force

An item of this class then costs 60 + 600 + (hidden matcher time), about
15 minutes, well inside the 3600 s cap. The remaining H3 batches that
have not finished should use the same flags (`--second-cap 600` is the
default, so the flags of section 7.5 suffice).

### 8.8 Stage C: the structured-array TypeError (2026-09-25, later)

The pod's rerun pass left (1285, 1285, 5029, 13361), a (2, 1, 1) item
of batch 310, undecided with `TypeError: Cannot compare structured arrays
unless they have a common dtype`, innermost frame `mask[1:] = aux[1:] !=
aux[:-1]` in numpy's `_unique1d`. The same batch had one undecided item
in the first pass as well.

Site. With `np.unique` instrumented to log every call (file, line,
shape, dtype, axis) the hidden-matcher path on this item makes no
`np.unique` call at all, so the slice-to-hidden fallback and the hidden
matcher are excluded; the slice-matcher path makes 5,488 calls, every
one at `_complete` (slice_cover.py:1490) on a one-dimensional int64
column, which cannot produce a structured comparison, and none at the two
`axis=0` sites `composite_codes` and `copy_composite_rows`, because on
this item every joined state dies at the first composite equation
(`composite_solutions` 0, `reconstructions` 0) and the composite code
rows are built by `composite_codes` only for terms whose flat has a
composite point (2,744 flat types, all of them coordinate-only here). So
the structured comparison must come from an `axis=0` call that the
laptop run never reaches, or from the pod's numpy comparing something the
laptop's does not.

Reproduction attempts. The item decides on the laptop under numpy 2.4.4
and Python 3.14 (68 s, 0 hits; coordinate solutions 149, 2,086, 29,204,
2,744 joined states, 2,744 flat types, no composite solution) and under
the pod's numpy 2.3.5 and Python 3.12 in a pinned environment, with the
original `slice_cover` functions (75 s, the same counts) and with the
patch below. `np.unique(axis=0)` on every shape the two functions build
((1, 4) to (64, 4), the vstack of several blocks, a strided view, (1, 0),
(0, 4), (5, 0)) returns normally under numpy 1.26.4, 2.1.3 to 2.4.0, and
2.3.5. The file checksums of `slice_cover.py`, `dicke_cover.py`, and
`hidden_match.py` are identical on the pod and here. What differs is the
platform (x86_64 against arm64) and that the pod ran the item inside a
batch after 15 fallbacks and 182 slice runs: the `_composite_rows` cache
on each `TermOptions` object and the memo of the hidden matcher are then
populated by earlier items, and `copy_composite_rows` returns cached
arrays. The pod's record kept only the last three traceback lines
(numpy's `mask[1:] = aux[1:] != aux[:-1]`, the caret line, the message),
so the calling frame is unknown; `batch.py` now stores the whole
traceback. The raise is therefore not reproduced; the fix below removes
the one primitive that can raise this message from the slice matcher's
path, so that the item cannot fail this way again whatever its cause.

Fix. `dicke_cover.unique_rows` computes `np.unique(M, axis=0)` for an
integer matrix without a void view (lexicographic sort by column, then
consecutive duplicates dropped by an elementwise integer comparison; same
rows in the same order, checked against `np.unique` on 300 random
matrices including the (k, 0) and (0, n) shapes), and `composite_codes`
and `copy_composite_rows` are copied into `dicke_cover.py` with that call
replaced and installed into `slice_cover`'s namespace, as `solve_slice`
was in 8.2. After this the slice matcher's path calls `np.unique` only
on one-dimensional integer columns, and the message of batch 310 cannot
arise from it. The search is unchanged: the same rows are produced and
deduplicated, only the comparison primitive differs.

Which items reach the composite stage. A probe that replaces
`_complete` by a marker exception, 3 s per item, over the seven local
stage C batches that correspond to pod batches with one first-pass
undecided item and no other explanation (the pod's stage C batch K is
the local batch K - 103; the C items are census-independent and the two
partitions agree on all four known covers): 36 to 45 of the 197 or 198
items of every batch reach the composite stage within 3 s, about 130
decide at the coordinate join, and 17 to 24 need more than 3 s (the
Pauli-related joins of 8.3, which the first cap hands to the hidden
matcher). So every stage C batch has some 40 items that call
`composite_codes` and `copy_composite_rows`, and on the pod each of
these was a candidate for the raise; that only one item per batch failed
says the failing comparison needs a particular row set, not merely the
composite stage.

Controls and the decision. Planted (2, 1, 1) bases through the patched
slice matcher (`step_o_planted.py --matcher slice --pattern 2,1,1
--count 8 --cap 120 --seed 13`): 5 of 7 recovered, 0 missed, 2 over the
cap, 0 raised. The item through `batch.py` with the defaults
(`--first-cap 60 --cover-cap 590`): the slice matcher exceeds the 60 s
first cap (it needs about 70 s alone), the hidden matcher decides it, 0
hits, 0 undecided, 151 s, `matcher_used` `slice->hidden`; alone, both
matchers decide it with 0 hits (slice 68 s to 82 s, hidden 96 s).

Rerun on the pod. `dicke_cover.py` is the file that changed. Batches
whose single first-pass undecided item is explained: 297, 312, 317, 331,
349, and 352 each hold one of the six (2, 2) items (the reshape error of
8.2), 300 and 302 the two timeouts of 8.3. The other six of the fourteen
C batches with one first-pass undecided item, 294, 296, 309, 315, 318,
and 347, hold (2, 1, 1) items only (294 also one (3, 1)), and their
undecided items were not reported; if they are of this kind they are
covered by the same fix. Rerun batch 310 and those six with the synced
`dicke_cover.py` and `batch.py`, the flags of 8.6 (`--cover-cap 3600
--first-cap 60 --force`), and read the full traceback from any record
that still lists an undecided item:

    for K in 294 296 309 310 315 318 347; do RUN research/private_dicke/batch.py D72 $K --cover-cap 3600 --first-cap 60 --force; done

Every other stage C batch that finished with no undecided item stands.

### 8.9 Stage H3: (a, a, b) over the Pauli-related pair, per-item overrides
(2026-09-25, later)

The pod's rerun of H3 batches 369 and 370 left (1285, 1285, 21746) and
its mirror (1285, 21746, 21746), each with one hidden term, undecided
over the 3600 s cover cap under the three-leg hybrid (`--first-cap 60
--second-cap 120`), so the hidden matcher had about 3400 s in the third
leg and did not finish. These are the two (a, a, b) items of the
repeated-3 list over the Pauli-related 2-cover (1285, 21746) of D(4,2),
coefficient family with one parameter (kappa = 1), the class that
section 6.5 already measured over an 80 s cap on the pencil path. The
first item, each matcher alone on the laptop (`itemh3.py`, 3600 s cap,
one process):

| matcher | result |
|---|---|
| two-pass | over the 3600 s cap: geometric pass 49 s, 487,143 skeletons over 47 parameter branches, phase pass unfinished at 3600 s |
| hidden | decided, 0 hits, 2,593 s; point solutions 4,841 at e_0, 41,500 at [e_1, e_0 + e_1] leaving 51 states, 26 at the last group leaving none; 63.5 M candidates, 4,558 joint groups |

The two-pass matcher's geometric pass branches the parameter over 47
pinned values (6 with 223 presence patterns and about 50,000 skeletons
each, 41 with 31 patterns and about 4,460) and finishes in 49 s with
487,143 skeletons; the phase pass at about 30 ms per skeleton (section
7.2) is then about four hours, so the second leg's 120 s were never
going to reach it. The hidden matcher decides the item in 43 minutes, so
the pod's third leg (about 3400 s) fell short of it by a few minutes on
a slower core; with the whole cover cap it finishes. The cost is the
second point group: 4,841 states from e_0 (against 2,754 on the 8.7
items), each a joint solve of [e_1, e_0 + e_1] with the one-parameter
family unpinned (the pencil path), 41,500 solutions in all. The mirror
item was not run: an admissible symmetry of the D(4,2) slice (one of the
five generators of `DickeCoverEnumerator.info["perms"]`) swaps the
dictionary indices 1285 and 21746, so it carries (1285, 1285, 21746) to
(1285, 21746, 21746) and every decomposition on one base to a
decomposition on the other (Lemma 5.2); the mirror item is the same
search up to a relabeling of the dictionary, with the same counts, the
same outcome (no rank-4 decomposition), and the same cost to within the
relabeling.

Per-item overrides. `batch.py --overrides FILE` takes a JSON list of
`{"cover": [...], "hidden": h, "matcher": ..., "cover_cap": s,
"first_cap": s, "second_cap": s}`; an item whose sorted cover and hidden
count match an entry runs with those settings (for stages A, H3, and H2
`matcher` is `pauli`, `hidden`, or `hybrid`; for B and C it selects the
`--bc-matcher` path), every other item with the batch defaults. The
record stores the file's entries and the settings applied under
`overrides`, placed after `deterministic_sha256`, so the deterministic
hash does not depend on them. `matcher_used` and `fallbacks` remain
inside the hash, as they were: moving them would change the stored hash
of every finished batch. The aggregate's `--recheck` re-runs a batch
with no flags at all, so a batch that needed an override, or whose items
took a hybrid hand-off, will not reproduce its deterministic hash on a
recheck with the default caps; the recheck should either pass the same
flags or be pointed at batches that ran on the defaults. Smoke test on a
two-item stage C batch with one override (the batch 310 item on the
hidden matcher at a 300 s cap, the other item on the defaults): the
overridden item ran on the hidden matcher and the other on the slice
matcher (`matcher_used` {hidden: 1, slice: 1}, no fallback, 0 hits, 0
undecided, 43 s), the record lists the one entry and the one application
under `overrides`, that key follows `deterministic_sha256`, and
`aggregate.split_record` leaves it out of the deterministic part, whose
hash matches.

Rerun of pod batches 369 and 370, with the equal-modulus pair items of
those batches on the default three-leg hybrid and the two (a, a, b) items
on the matcher that finishes: one override file for both,

    printf '%s\n' '[{"cover": [1285, 1285, 21746], "hidden": 1, "matcher": "hidden", "cover_cap": 14400}, {"cover": [1285, 21746, 21746], "hidden": 1, "matcher": "hidden", "cover_cap": 14400}]' > /root/stabrank-dicke/research/private_dicke/overrides_h3.json

and

    RUN research/private_dicke/batch.py D72 369 --cover-cap 3600 --first-cap 60 --second-cap 120 --overrides research/private_dicke/overrides_h3.json --force
    RUN research/private_dicke/batch.py D72 370 --cover-cap 3600 --first-cap 60 --second-cap 120 --overrides research/private_dicke/overrides_h3.json --force

(an entry that matches no item of the batch is ignored, so the same file
serves both; the 14,400 s cap is five to six times the laptop's 2,593 s,
and `matcher: hidden` skips the two legs that cannot finish). The four
other (a, a, b) items over Pauli-related pairs, (167, 167, 1285), (167,
1285, 1285), (167, 167, 21746), and (167, 21746, 21746), sit in other H3
batches and can be added to the same file if they exceed the cap; the
six over the unrelated 2-covers (3744, 10472), (3745, 10503), (3808,
10469) are not expected to.
### 8.10 Re-run check on decision content (2026-09-25, later)

Motivating example. The pod's D(7,2) run finished with all 429 batches
present, 655,139 items, 0 hits, 0 undecided, 0 refused (batches 369 and
370 decided with the overrides of 8.9 in 7,777 s and 8,151 s), and
`aggregate.py D72 --recheck 3 --recheck-seed 20260923` re-ran batches
25, 393, and 423 and reported a re-run mismatch on 25 and 393. Neither
mismatch is in a decision: batch 25 (stage A, a first-pass record from
the code before 8.7) differs from its re-run in `fallbacks` (absent
against `[]`), `second_cap_s` (absent against 120), `overrides` (absent
against an empty entry), and `bc_matcher`, that is, in fields added to
the record since the first pass; batch 393 (H3) differs in
`matcher_used` ({hidden: 51, hidden->pauli->hidden: 6} against {hidden:
56, hidden->pauli->hidden: 1}, since the stored run had a 600 s second
cap and the re-run 120 s) and in `fallbacks` accordingly. The items,
hits, undecided lists, and the matched, refused, and decomposition
counts agree in all three. The stored `deterministic_sha256` is the hash
of everything before it in the record, which includes the matcher
settings, the per-item matcher path, and every field added since, so it
changes whenever the caps or the code's record layout change, which is
exactly what a re-run on a later day does.

Content record. `aggregate.content_record` reduces a batch record to
what certifies the mathematics: the batch geometry (index, stage, item
ids); `which`, `target`, `n1`, `rank`, `N`; the partition and
degenerate-list hashes; `covers`, `matched`, `refused`, `hit_count`,
`decompositions`; the undecided list as (stage, cover, hidden, reason);
and every hit as (stage, cover, hidden, terms as phase codes,
exact_mod_p2, numeric, agree, decomposition, span, rank, terms_count,
independent, nonzero), the hits sorted canonically since the order in
which a matcher path finds them is not content. Left out: `matcher`,
`bc_matcher`, `first_cap_s`, `second_cap_s`, `matcher_used`,
`fallbacks`, `solution_hist` (its keys are the point or coordinate
solution counts of whichever matcher decided, so it too depends on the
path), `overrides`, a hit's `free_parameters` (which path produced it),
timings, host, versions, and the legacy hash. `content_sha256` is the
sha256 of the canonical JSON of that record, computed by the aggregate
from each record; nothing is read from a stored hash string.

Re-run check. For each re-run batch the aggregate computes both content
hashes, runs `compare_decisions` (field by field over the same content,
printing every difference), and passes the batch only when the hashes
agree and the difference list is empty; the equality of the legacy
`deterministic_sha256` is printed as informational. The check stays
strict: a changed term in a hit, a hit added or dropped, an undecided
entry added, a count off by one, or an item id missing from the
geometry each fails it. After the re-runs the aggregate prints the
content hashes of the rechecked batches and a digest over the content
hashes of all batches, and one line stating which fields were compared
and which were not. `certificate.py` repeats these lines under
"certificate basis" and refuses to certify when they are absent from the
aggregate output. The per-record checks of `check_batch` (both stored
hashes match the stored content, geometry, counts, empty undecided list,
zero refused) and the re-decision of every hit are unchanged.

Test. The H3 scratch batch of 8.7 (item (2035, 3454, 12245), one
hidden term) run twice, with second caps 240 s and 120 s: the two records
differ in `second_cap_s` and in the time of the hand-off, their legacy
deterministic hashes differ, their content hashes agree
(ea8fee4eeba8e970) and `compare_decisions` is empty, so the re-run check
passes. On copies of the stored record with a synthetic hit, changes to
`second_cap_s`, `matcher_used`, and the hit's `free_parameters` leave the
comparison equal, while an altered term in the hit, an added undecided
entry, `matched` off by one, the hit flagged as a decomposition, an item
id dropped from the geometry, and the hit dropped each produce a
difference and a changed content hash.

Pod commands, from the repository root (`RUN` as in 6.6):

    RUN research/private_dicke/aggregate.py D72 --recheck 3 --recheck-seed 20260923
    RUN research/private_dicke/certificate.py D72 --recheck 3 --recheck-seed 20260923

The same seed re-runs batches 25, 393, and 423; with the content
comparison the first two pass on their decision content and the legacy
hash is reported as differing. Sync `aggregate.py` and `certificate.py`
(and this file) before running.

### 8.11 The D(7,2) rank-4 exclusion: run summary (2026-09-26)

Result. `CERTIFIED chi(D(7,2)) >= 5` at 2026-09-26T02:10:37Z
(`results/D72_logs/dicke_cert4_D72.log`, committed with the 429 batch
records at private-dicke `85ef0d1`). With the rank-6 witness of section
2, chi(D(7,2)) is 5 or 6. Since a slice of a stabilizer state along one
qubit is a stabilizer state or zero, slicing does not increase the
stabilizer rank, and the slice x_q = 0 of D(8,2) and the slice x_q = 1
of D(8,3) are both D(7,2), so chi(D(8,2)) >= 5 and chi(D(8,3)) >= 5 as
well.

Partition (pod, full census). Base slice D(4,2) along three qubits at
000, 36,720 four-qubit states, 355 pivot orbits. The complete 4-cover
census (11 pivot ranges, `step_l_census.py D72 4`, about 7 h of wall on
16 cores including two reruns of ranges that a chain restart had
killed) gave 626,041 independent full 4-covers, against the 8,572 of the
three sampled pivots of section 6.4. Items by stage and the measured
cost (`dicke_cert4_D72.log`):

| stage | items | batches | CPU-h | s per item |
|---|---|---|---|---|
| A, independent 4-covers | 626,041 | 105 | 7.3 | 0.04 |
| B, dependent 4-covers | 14,109 | 189 | 131.8 | 33.6 |
| C, repeated 4-covers and cancelling pairs | 11,653 | 59 | 45.5 | 14.1 |
| H3, 3-covers plus one hidden term | 3,330 | 58 | 30.7 | 33.2 |
| H2, 2-covers plus two hidden terms | 6 | 18 | 2.0 | 1,171 |
| total | 655,139 | 429 | 217.3 | |

Against the section 6.5 projection (54 CPU-h over the partial census,
about 57 with the full census at the A rate): stage A came in at 0.04 s
per item instead of 0.1, stage B at 33.6 s instead of 8 (the one-in-six
over-the-cap sample of 6.5 was the representative one), stage C at 14 s
instead of 3 (the Pauli-related joins of 8.3 and the (2, 2) items), H3 at
33 s instead of 10.3 (the equal-modulus pair class of 8.7). The first
pass ran from 2026-09-24T21:48Z to 2026-09-25T18:37Z on the 16-vCPU pod;
the reruns of 8.2 to 8.9 and the certificate took until 2026-09-26T02:10Z.

Bugs found by the run and their fixes (private-dicke hashes; the
worktree commits they were taken from in parentheses):

1. `ValueError: cannot reshape array of size 0` on the six (2, 2) items
   a, a, b, b (8.2): `K1[ords].reshape(r, -1)` with r = 0 ordinary
   terms; fixed by `dicke_cover.solve_slice`, which handles the no-ordinary-
   term slice equation directly, `f63780c`. The same commit added the
   slice-to-hidden fallback for stages B and C (8.4), after the (2, 1, 1)
   items over the Pauli-related 2-cover (1285, 21746) exceeded the cover
   cap in the slice matcher's coordinate join (8.3) and the (2, 2) items
   over the same pair raised `UnpinnedFamily` at the block reconstruction.
2. Two H3 items with an equal-modulus same-support pair timed out in the
   two-legged hybrid (8.7): the hidden matcher was cut at 60 s and the
   two-pass matcher stalls on that class (701,970 skeletons). Fixed by the
   third hybrid leg, `8ac24cd` (867f64f), second cap 120 s in `259a8b8`.
3. `TypeError: Cannot compare structured arrays` on (1285, 1285, 5029,
   13361) in the composite stage (8.8): not reproduced under the pod's
   numpy 2.3.5 or under 2.4.4; the two `np.unique(axis=0)` sites of the
   slice matcher were replaced by `dicke_cover.unique_rows`, and batch
   records keep the whole traceback, `db70bf6` (85c3e6f).
4. The two (a, a, b) items over (1285, 21746) with one hidden term,
   (1285, 1285, 21746) and (1285, 21746, 21746), exceeded 3600 s in the
   three-leg hybrid (8.9): the hidden matcher alone needs about 2,600 s
   on the laptop and 7,777 s and 8,151 s on the pod; the two-pass matcher
   needs about four hours. Per-item overrides, `batch.py --overrides`,
   `4ca5e37` (c68f464); the override file used is
   `results/D72_logs/dicke_overrides_369_370.json`.

The aggregate's re-run check (8.10) was moved from the stored
`deterministic_sha256`, which covers matcher settings, the matcher path
per item, and every field added to the record during the run, to a
content hash over the decision content with a field-by-field comparison,
`7ed0964` (09659dd); the final aggregate re-ran batches 25, 393, and 423
(seed 20260923) and all three match on content (25 and 393 differ on the
legacy hash), content digest over the 429 records bce7d65d494d552b.

What the certificate rests on: the complete census with its hashes and
tiling; the degenerate lists re-enumerated (75 s) and equal to the stored
ones; the item list tiled exactly once by the 429 batches; every batch
record present with both stored hashes matching its content, no
undecided or refused item, every hit re-decided (there were none); three
batches re-run and compared on content; stage 0 (16,974,593 residuals,
none a stabilizer state); and the two Lemmas of section 5 that reduce a
rank-4 decomposition of D(7,2) to a base at 000 in one of the five
stages. The matchers are complete searches on their classes; where two
matchers were run on the same base they agreed (7.1, 8.3, 8.7, 8.9).
One exception was found afterwards: the hidden matcher's birth rule
misses a hidden pair that cancels at its common first point, which can
only arise in stage H2; the six H2 items were re-decided for every
hidden pair in one Pauli orbit (`H2_SOUNDNESS.md`,
`results/D72_h2_recheck/`, 2026-09-30) and carry no decomposition, so
the certificate stands.
A second defect of the hidden matcher, a candidate memo keyed without the
born terms' base states (it can lose solutions, never add any, and only in
stage H2), was fixed on 2026-10-03 (commit 9b74b78) and the six H2 items
were re-run with the fix: no hit (`H2_SOUNDNESS.md` section 9,
`results/D72_rank4_h2_rerun/`).

### 8.12 Cost of a rank-5 exclusion at D(7,2) (estimates, 2026-09-26)

Every number in this section is an estimate unless it is marked
measured. The question is whether chi(D(7,2)) = 5 or 6; the rank-6
witness of section 2 exists, so a rank-5 exclusion would settle it.

Base structure. The reduction of section 5 is unchanged: after stage 0
(no term with a coordinate fixed to 1, to be re-run with five terms;
the rank-4 run took 171 s) every term is visible at 000 or first visible
at a weight-1 point (Lemma 5.3), so a rank-5 decomposition has v visible
terms at 000 forming a full v-cover of D(4,2) and 5 - v hidden terms,
with v in {2, 3, 4, 5} (v = 1 is impossible since chi(D(4,2)) = 2). The
stages by analogy with the rank-4 partition:

| stage | base at 000 | matcher | new at rank 5 |
|---|---|---|---|
| A | independent full 5-covers | slice matcher, no family | none |
| B | dependent 5-covers of distinct states | slice matcher, family kappa = 1 or 2 | kappa = 2 families (rank-3 spans) |
| C | 5-multisets with a repeat: patterns (2, 1, 1, 1), (2, 2, 1), (3, 1, 1), (3, 2), (4, 1), cancelling pairs T_3 + (b, b) | slice matcher with blocks, hidden fallback | (2, 2, 1) has r = 1 ordinary term and two blocks; (3, 2) two blocks with g = 3 and 2 |
| H4 | 4-covers (independent, dependent, repeated) plus one hidden term | hidden matcher, two-pass matcher | kappa up to 2 with a repeat and a dependency |
| H3 | 3-covers (independent, dependent, (a, a, b)) plus two hidden terms | hidden matcher (pair kernel) | two-pass matcher does not take two hidden terms |
| H2 | the six full 2-covers plus three hidden terms | none | three hidden terms: not implemented |

Completeness count at five states (to be redone before a run; the
section 6.1 count is for four). A dependency k of five distinct states
with ratios on its support: a singleton ratio value leaves an independent
full 4-cover with the fifth state in its span (route one, from the
4-cover census); the pattern (2, 2) on a 4-point support leaves a full
3-cover with a pair parallel modulo it (route two); (2, 2, 1) and (2, 1,
1, 1) have singletons; a 3-point support with all three ratios equal
leaves a full 2-cover with a triple summing to zero modulo it, which is
a new route (a parallel triple, absent at rank 4 because the complement
of a 3-point support had one state and chi(D(4,2)) = 2 excludes it);
rank-3 spans put states in the span of a 3-cover (route three) and
rank-2 spans in the span of a 2-cover. The parallel-triple route and the
kappa = 2 families are the two items the present `degenerate_lists.py`
and `pauli_match.py` (kappa at most 1) do not cover.

Census (measured on one pivot, extrapolated). `DickeCoverEnumerator.covers`
takes r = 3 and 4; a scratch extension of the r = 4 route by one level
(pivot, partner, third member, pair kernel) on the late pivot 340 (1,029
members at or above it, 34 partner classes) gave, measured: r = 3, 0
covers; r = 4, 48 covers, 408 candidates, 0.1 s; r = 5, 1,103 covers
(all independent), 219,757 candidates from 23,602 (pivot, partner,
member) triples, 30.8 s. So on that pivot r = 5 has 23 times the covers
and 300 times the time of r = 4. The early pivots carry the count: pivot
240 has 11,137 members and 3,025 partner classes, 3.4e7 triples against
23,602, so its r = 5 enumeration in Python would take about 11 hours,
and pivot 0 (8,438 4-covers in 23.5 s) longer still; the whole r = 5
census is out of reach in Python and needs a compiled kernel of the
kind the H^6 pipeline has for its 1,080-state dictionary (835 million
candidates in 459 s there; the Dicke dictionary has 36,720 states, so
the kernel has to be written for n2 = 4). Cover count: the H^6 census
grew 1,700-fold from r = 4 to r = 5 (3,460 to 5,939,465), the late Dicke
pivot 23-fold; taking 50 to 500 as the range for the Dicke base gives an
estimated 3e7 to 3e8 independent full 5-covers (the rank-4 census had
626,041). Estimated census cost with a compiled kernel: 50 to 500 CPU-h,
scaling the H^6 figure by the dictionary size.

Stage sizes (estimated, by the rank-4 ratios). Stage B: at rank 4 the
dependent covers were 2.3 percent of the independent ones (14,109 of
626,041); the H^6 rank-5 lists had 3.6 dependent 5-covers per full
4-cover. Taking 3 per 4-cover gives about 2e6 stage B items. Stage C: at
rank 4 there were 3 repeated multisets per full 3-cover and the
cancelling pairs came to 1,681 orbit representatives of 220,305 pairs;
at rank 5 the same construction on the 626,041 4-covers gives about 2e6
repeated multisets, and the cancelling pairs T_3 + (b, b) over the 3,317
3-covers about 3,317 x 36,720 / 384 = 3e5 representatives. Stage H4:
the 626,041 + 14,109 + 11,653 = 651,803 four-term bases of the rank-4
run, each with one hidden term. Stage H3: the 3,330 three-term bases
with two hidden terms. Stage H2: 6 bases with three hidden terms.

Rates (the rank-4 figures measured on the pod, 8.11, taken as lower
bounds for rank 5). Stage A 0.04 s per item (five terms instead of four:
say 0.1 s); B 33.6 s; C 14 s; one hidden term 33 s; two hidden terms
1,171 s (the rank-4 H2 items, measured on 6 bases).

| stage | items (est.) | s per item (est.) | CPU-h (est.) |
|---|---|---|---|
| census, compiled kernel | | | 50 to 500 |
| A | 3e7 to 3e8 | 0.1 | 800 to 8,000 |
| B | 2e6 | 34 | 19,000 |
| C | 2.3e6 | 14 | 9,000 |
| H4 | 6.5e5 | 33 | 6,000 |
| H3 | 3,330 | 1,200 | 1,100 |
| H2 | 6 | not implemented | |
| total | | | 36,000 to 44,000 |

On the 16-vCPU pod that is 95 to 115 days of wall time. Stage B
dominates (about half), then C and A. The rank-4 run's stage B rate is
the Python slice matcher with a one-parameter family; the H^6 note
(section 3 there) already names a compiled one-parameter dense solve as
the piece of code to write, and with the stage A speed-up factor of that
pipeline (about 30) stages B and C would fall to about 900 CPU-h and the
total to 3,000 to 10,000 CPU-h, dominated by stage A in Python, or to
under 1,000 CPU-h if stage A also runs through a compiled slice matcher
for n2 = 4 (the existing `cpp/src/slice_match.cpp` is written for n2 <=
3). So the exclusion is a matter of writing two kernels, not of pod
time; in the present Python it is not feasible.

New matcher classes. (i) Three hidden terms (stage H2): the hidden
matcher births at most two terms per point (`_birth2`, the pair kernel);
a triple kernel over the dictionary (rank-3 residuals) is new code, and
the six items could instead be handled by the two-pass matcher if it
took several hidden terms, which it does not. (ii) Two hidden terms with
a repeated or dependent visible base (H3 with kappa = 1 plus two
births): the pencil path of the hidden matcher handles one parameter
with one birth; with two births and a parameter it raises. (iii) kappa =
2 coefficient families in stages B and C and in the two-pass matcher's
skeleton pass (`parameter_values` and `pin_family` branch one
parameter). (iv) The parallel-triple route in the degenerate lists.
(v) The equal-modulus pair class of 8.7 will recur at every stage with
five terms, and the pod-side share of items that need the third leg or
an override grows with the count of Pauli-related bases; the overrides
of 8.9 cover it item by item but not in bulk. None of these is
conceptually hard; each is code that has not been written, and the
count of items in each class should be measured on the census before
any pod time is committed.

### 8.12a. Addendum (2026-10-01): corrected rank-5 cost

The two-kernel figure "under about 1,000 CPU-h" in 8.12 omitted stages H4
and H3, which stay in Python at about 7,100 CPU-h; the corrected two-kernel
baseline is 8,100 to 8,800 CPU-h. The 2-adic depth filter and the (u, v)
pair exclusions (genesis/dicke/proofs/free_weights_and_filtration.tex and
rank5_costing.md) remove 30 to 60 percent of stage A, 30 to 50 percent of
H4, 42.5 percent of H3 outright, and 1 of 6 H2 bases, but nothing from B
and C (a free family parameter reaches any depth), which are 28,000 CPU-h
with the present matchers. Revised totals, all estimates: 30,800 to 37,700
CPU-h with the present matchers; 3,400 to 5,800 with the two kernels;
1,500 to 2,800 (4 to 7 days on 16 vCPU) with a third compiled path for the
one-hidden-term class, plus a hidden same-support block for 1,911 H3 and
H2 items and a three-hidden route for one H2 base. The depth filter costs
about 3 CPU-h over 3e8 covers and belongs in the census kernel.

### 8.13. chi(D(8,2)) <= 6 (2026-10-01)

Two six-term decompositions of D(8,2), both verified exactly with the
public challenge verifier (results/witnesses/d82_rank6_witness.json, a hand
construction: core (1/2)(1_A - (-1)^{C(|x|,2)} 1_A) on A = {x_8 = 0, |x|
even} giving K_7 plus seven weight-6 junk points, then three four-point
terms and one line cancelling the junk and adding the seven edges at vertex
8; and results/witnesses/tile_hit_d82_K8-rank6.json, an annealer hit). So
chi(D(8,2)) in {5, 6}, and all three open cells at n <= 8 are within one.
If the rank-5 exclusion at (7,2) passes, slicing gives chi(D(8,2)) =
chi(D(8,3)) = 6 exactly. The c*_2 pin 6/28 does not beat 3/16. No rank-6
search at (8,2) had been run before; the old 7-term witness was the hand
construction |00> D(6,2) + W_2 W_6 + |11>|0^6>.

Lean: the hand-constructed six-term witness is checked by
lean/Dicke/DickeD82Rank6.lean (theorem dicke_8_2_stabRankP_le_six,
stabRankP 2 (dickeVec 8 2) <= 6, generated by gen_dicke_lean.py --dicke
"D(8,2)_6" from d82_rank6_witness.json; integer coefficients (1, -1, 2, 2,
2, 2) over Den = 2 in the basis (1, sqrt2, i, sqrt2 i); compile 10 s;
axioms propext, Classical.choice, Quot.sound only). The rank-7 module
DickeD82Rank7.lean stays in the audit.

### 8.14. Rank-5 design and the census kernel (2026-10-01)

`RANK5_DESIGN.md` is the design of the rank-5 exclusion: the base-slice
argument at five terms without stage 0 (not available at rank 5; the
matchers never needed it), the item classes A, B, C, H4, H3, H2 with the
completeness count (routes R1, R1', R2, and the new parallel-triple route
R3; cancelling pairs over 3-covers and cancelling triples over 2-covers;
the hidden same-support block, which also closes a gap in the hidden
matcher's birth logic for pairs cancelling at their first point and which
the rank-4 H2 stage should be re-examined for), the six filters F1 to F6
from 08f with their soundness statements, the certificate format (content
hashes, merge, seeded recheck), the pod scripts, and the phase plan (about
16 working days of kernels and matchers after the census starts).

Kernel: `cpp/src/dicke_census.cpp` (`stabrank_core.dicke_census_pivot`),
the pivot/partner enumeration at r = 3, 4, 5 with every candidate decided
exactly over Z[i] (Cramer on the Gram system, integer verification,
pi-adic valuations and depth), the depth filter inside, and an exact
dependence test on hash matches (section 4 of the design). Driver
`census5.py` (census, control, bench, work, ranges, merge, recheck);
tests `cpp/tests/test_dicke_census.cpp`, `tests/test_dicke_census.py`.
Controls passed: the r = 3 census (3,317), the stored r = 4 pivots 0, 1,
240, 340 (8,572 covers, depth histogram equal to the costing counts,
2,456 survivors), r = 5 pivot 340 (1,103), pivots 337 to 354 (23,072 and
11,556 survivors), pivot 320 (586, all of depth 2), valuations against a
Fraction reference. Throughput 7.8 ns per inner step on pivots 300 to 302
(laptop, nice 19; 38.8 before the dependence test); work model 2.73e14
steps, so the census is about 600 to 900 laptop CPU-h, 1,200 to 1,800 on
the pod, 3.5 to 5 days of wall time with 14 workers (estimates); the five
largest pivots are 9 to 16 h each and are split into partner chunks by
`census5.py D72 ranges`. The cpu5c pod is gone; `pod/rank5_pod_setup.sh
HOST PORT` and `pod/rank5_census_chain.sh` set up a fresh pod and run the
census with markers C5_*.

### 8.15. The rank-5 exclusion on Perlmutter (2026-10-03)

Compute: NERSC Perlmutter CPU nodes (128 cores, 512 GB), project
gen0030, directory `/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/`
(repo/stabrank = the private-dicke worktree with this directory as
research/private_dicke, venv-d72 with numpy 2.4.6 and the extension built
by `nersc/build.sh`; jobs/d72, out/d72/CAMPAIGN.md, logs/d72). Budget 400
node-hours. Every job is `-A gen0030 -C cpu --exclusive --cpus-per-task=256`,
debug queue for probes (30 min), regular queue for runs (12 h,
self-resubmitting; every unit or batch writes its own record and is skipped
when its record exists, no wall-clock logic inside a matcher).

Design changes against RANK5_DESIGN.md, made for soundness and reuse on
a machine where compute is cheap:

1. No compiled matchers beyond the census kernel. Stage A runs the hidden
   matcher without hidden term (0.04 s per cover on the laptop, every
   sampled cover dead at e_0); B and C run the slice matcher with the
   coefficient family (kappa = 1 and 2 through `slice_cover._dense`, whose
   Laplace features are generic in the number of parameters) and blocks,
   with the hidden-matcher fallback of 8.4.
2. Hidden flats as parameters (`flat_match.py`, after the public T^5 and
   N^4 pipelines): `FlatMatcher.run(cover, flats)` enumerates the
   decompositions whose hidden term j is present exactly on the flat
   flats[j]; one flat multiset per orbit of the sliced-qubit permutations
   (12 for H4, 145 pairs for H3, 1,509 triples for H2; 46 subspace pairs for P3 and 220 triples for P2; `lists5.flat_tables`).
   Points are processed hidden-free first (jointly in the interleaved
   groups when the family is pinned), then by the fewest fresh terms, so
   two births at one point happen only for equal flats and three never
   on these bases (three equal flats leave weight-2 points to the two
   visible terms of an H2 base, which never solve them alone).
3. Cancelling groups as ghosts, not lists. Two hidden terms cancelling at
   their common first point, and the stage C classes T_3 + (b, b),
   (a, a, c) + (b, b), T_2 + (b, b, b) at 000, are copies of one unknown
   state born as a ghost; the first later point where the residual is
   nonzero must expand to at most g nonzero coordinates in the orthogonal
   translate basis of some Pauli orbit (all 2,295 orbits at once, mod
   65521), and the copies are then instantiated over the 16 members of
   the orbit, the class assignments, the phases, and the pending points,
   every step an exact `Family.restrict`. The pair list over the 3-covers
   would have been about 10^8 orbit representatives (the stabilizer of a
   3-cover is small, so the 384-fold reduction of 6.3 does not apply);
   the ghost search costs one run per subspace-pair orbit (46) per base.
   The same block, with the same-support filter, is the restricted class
   of filter F3 for the 1,906 low-depth H3 bases.
4. Stage A reads the census unit files directly (`census5.py summary`
   writes the per-unit content hashes and counts; the survivors are not
   concatenated), the partition lists ranges of units, and the aggregate
   checks that the ranges tile every unit.
5. Dependent 5-covers by the four routes of RANK5_DESIGN 2.2 (`lists5.py`:
   R1 over the 626,041 independent 4-covers, R1' over the 14,109
   dependent ones, R2 over the 3,318 3-covers, R3 over the dependent
   triples of distinct states and the six 2-covers), repeated multisets
   by `ok`, every candidate decided exactly, parts hashed and merged.

Controls: `flat_controls.py` (ten planted kinds: h4, h3, h3same, h3par,
h3cancel, h3supp, p3, h2, h2cancel, p2), `abc_controls.py` (A, B1
kappa = 1, B2 kappa = 2, C2111, C221, C311, C32, C41 through both legs),
`witness_control.py` (the rank-6 witness with one term removed along
every triple, routed to the class of the configuration), the census
controls of 8.14 re-run on Perlmutter (PASSED, 106 s).

Run log (UTC, job ids in out/d72/CAMPAIGN.md on Perlmutter):

- 2026-10-03 16:27 UTC: venv-d72, extension built (gcc 14, kernel dicke_census/1), kernel tests pass.
- 16:42 UTC, job 59271117 (debug, 0.5 node-h): census controls PASSED (106 s); bench 20.4 ns per
  inner step (laptop 7.8), full census 1,543 CPU-h; r = 3 census 3,317 (content cd7fb65d883d1aef);
  the r = 4 census (626,041, content as pushed from the laptop) did not finish in 30 min there.
- 16:5x UTC, jobs 59271920 and 59271921 (regular, 2 nodes, 12 h, self-resubmitting): the five-cover
  census at min_depth 2, 3,221 units of about 1,800 s (34 pivot ranges, 3,187 partner chunks over
  234 split pivots), 192 workers per node. Still pending in the regular queue at 19:10 UTC.
- 17:13 to 19:00 UTC, debug jobs 59271817, 59272540, 59271818, 59273635, 59274730, 59274731,
  59275388, 59276165 (about 4 node-h in all): planted controls, item lists, rate measurements.
  Bugs found and fixed by the controls: the ghost's slots counted as fresh terms at later points
  (flat_match.next_group/solve_group); the candidate memo of solve_point_group keyed without the
  born terms' base states (hidden_match.py too: two pair births from one residual with equal
  coefficients shared a candidate list, which can only lose solutions; the six rank-4 H2 items
  were re-run with the fix, job 59276117: items 0, 1, 3, 4, 5 again 0 hits, item 2 running);
  the kappa = 2 dense solve and the hidden leg on repeated bases hit the 2e6 candidate cap through
  invisible family directions (dicke_cover._dense_exact now decides u in span(v) exactly mod p
  inside the product); lists5 route R2 on the dependent 3-cover and the triples functional width.
- Controls after the fixes (Perlmutter, 6 cases per kind and seed, 600 s cap): h4 18/18, h3
  18/18, h2 18/18, h3par 15/18 (3 over cap), h3same 9/12 (3 over cap), h3supp 14/18 (4 over cap),
  h3cancel 10/12 (2 over cap), h2cancel 15/18 (3 raised: a fresh term meeting the ghost at one
  point, a configuration with the third flat inside the pair's flat, which on the real target dies
  at a hidden-free weight-two point before the ghost point), p3 and p2 recovered; abc: A, B1, B2,
  C2111, C221, C311 recovered through both legs, C32 and C41 through the slice leg (the hidden
  leg has kappa = 3 and hits the cap); no planted decomposition was missed by a finished run.
  Over-cap cases are planted plane configurations with full-support random visible terms.
- Item counts (lists5, Perlmutter, final merge 19:19 UTC, sha256 9a7e664c8fa0dc91): class B
  70,352,543 (R1 4,805,521, R1' 13,442, R2 15,323,249, R3 52,133,883 over 8.7 million dependent
  triples; kappa 1 for all but the 13,442 of R1', kappa 2); class C
  2,580,532 ((2,1,1,1) 2,560,600; (2,2,1) 9,954; (3,1,1) 9,954; (3,2) 12; (4,1) 12); H4 416,723
  after filter F2 (390,961 independent of depth >= 2 plus 25,762); H3 3,330 (1,411 of depth >= 2);
  flat orbits H4 12, H3 145, H2 1,509, P3 46, P2 220.
- Measured rates (Perlmutter, one process per item, real items): A 2.79 s mean with the hidden
  matcher (median 0.04 s; 27 percent of covers have 16 to 268 first-point solutions and cost 10 to
  50 s in the joint second group) and 0.05 to 0.3 s with a5_match.py (identical results on 18
  covers); B 190 s mean (94 items; median 30 s; 54 percent have a first-point solution, typically
  1,000 to 34,000 of them; the dead ones cost 20 s in the dense solve); C 115 s mean (86 items;
  median 0.3 s; 27 percent survive the first point and cost 90 to 1,200 s); H4 33 s mean (one
  over the 1,500 s cap in 96); H3 168 s mean with 10 of 48 over the 600 s config cap (the
  equal-flat plane configurations); P3 about 2,000 laptop-seconds per 3-cover (the configurations
  with a full plane copy, about 300 s each); H2 about 2,500 to 5,000 s per 2-cover (1,509
  configurations); the compiled first-point filter (cpp5/point_filter.cpp) 0.78 laptop-seconds per
  kappa = 1 cover, agreeing with Python on nine covers.
- Projection at these rates: census 15 to 25 node-h; A about 25 (a5); H4 30; H3 30 with wider
  caps; P3 30; H2 and P2 under 5; B 29,000 (70 M items at 190 s); C 640. Total about 30,000 node-hours, 75 times the
  budget, 99 percent of it in classes B and C; the compiled first-point filter removes only the 46
  percent of B that is dead at the first point, and the survivors have thousands of first-point
  solutions each. STOPPED before any production matcher stage (2026-10-03 19:15 UTC); the census
  jobs were left in the queue. See the report of 2026-10-03.

### 8.16. Orbit reduction of the rank-5 lists at D(7,2) (2026-10-04)

Feasibility study after the stop of 8.15 (campaign sd-d72b on Perlmutter,
about 5 node-hours in debug jobs; no production). Full account in
RANK5_DESIGN.md, section 9; records in results/D72_rank5/orbits/.

1. The class-B list (70,352,543 dependent five-covers) and the class-C
   list (2,580,532 repeated multisets) of lists5.py were reduced by no
   symmetry at the level of five-covers: the routes inherit a partial
   G-reduction from the census 4- and 3-covers (R1, R1', R2), route R3
   runs over the complete lists of six 2-covers and 8.7 M dependent
   triples, and the merge deduplicates index tuples only. The union of
   the G-orbits of the listed class-B covers has 131,539,872 five-covers
   (the list is 53 percent of its class; R3 is complete under the group,
   R1 and R2 are at 6 and 33 percent).
2. The sliced problem admits a larger group than G of 05b (order 384):
   the Clifford unitaries of block form sum_y |y><y| (x) lambda_y
   P^{|y|} g with a Pauli twist P per sliced qubit (symmetry5.py), 12,288
   maps g on the base qubits, order 24,576 on the dictionary with
   conjugation, 146 state orbits against 355. Each lift is verified to be
   a Clifford fixing delta_{7,2}; it preserves the visible sets and acts
   on the base cover by g, so one item per G'-orbit suffices for classes
   B and C (and for the hidden classes with the flats, which are
   preserved pointwise).
3. Orbit counts (orbits5.py, exact canonical forms on cosets, both
   groups): class B 973,560 orbits under G (72x) and 540,347 under G'
   (130x); class C 633,260 and 297,805 (4.1x and 8.7x). By route under
   G': R1 505,519, R1' 1,398, R2 235,112, R3 23,176 (1,117x: the
   unreduced route collapses); 224,737 orbits are produced by both R1
   and R2. Stabilizer orders under G' peak at 1,024 (orbit size 24).
4. Heavy items (the 94 measured R1/R2 items, 94 distinct orbits): alive
   at the first point 54 percent on both routes (333 s mean against 20 s
   for dead items); 24 of the 26 items containing u_{4,0} or v_{4,0}
   (1285, 21746) are alive against 27 of 68 others. The compiled
   first-point filter agrees with the records on alive/dead for all 94.
5. Matcher cost on the representatives (measure5.py with MEASURE5_ORBITS,
   24 per route tag, 1,500 s cap, 312 processes on a node): the kappa = 1
   routes R1, R1 and R2, R2 (96 percent of the class-B orbits) decided
   with 0 undecided at 160, 259, 481 s mean; R3 575 s with 5 of 24 over
   the cap; the kappa = 2 orbits (1,398) and the class-C patterns with two
   repeats mostly over the cap; (2,1,1,1) 153 s mean, 0 undecided. No hit
   on 258 items. Estimate at 256 processes per node: B 150, C 60, the other
   stages about 130 (NOTES 8.15), total about 340 node-hours, under the
   600 node-hour cap set for production on 2026-10-04 (RANK5_DESIGN 9.6).
6. Production plan: lists5_orbits.py writes data/lists5_D72_orbits_Gp.json
   (the lists file with representatives in place of the class-B and
   class-C lists and an orbit_reduction block), selected by LISTS5_FILE or
   partition5 --lists and recorded in the partition; aggregate5 re-derives
   the group and checks the representatives (check_orbit_reduction);
   orbit_controls.py transports planted decompositions by random
   twisted and antiunitary elements and recovers them at the image cover
   (24 of 24 on the laptop). Launch: nersc/launch_prod.sh (census summary,
   partition at 3,600 s batches, sd-d72-prod-<i> node jobs with the
   production caps). The census chain of 8.15 had left 56 of 3,221 units
   unrun (its todo file carried trailing blanks, which xargs -L joins into
   the next line); they run as 233 finer sub-units.
7. Census complete (3,404 unit files, 810,769,657 class-A covers at depth
   >= 2) and production launched 2026-10-04 17:16 UTC: partition5
   2cfbfd66 (1,303,816 items, 167,745 batches of about 3,600 s), eight
   self-resubmitting 12 h node jobs sd-d72-prod-0..7 (59324902 to 59324909,
   192 workers, MAXRESUB 5), released at 18:05 UTC after the class-A rate
   measurement (0.127 s per cover through a5 on 8,000 survivors). Revised
   estimate about 500 node-hours (A 150 to 220, B 150 to 190, C 60, hidden
   stages about 95, aggregate 10), cap 600, chain cap 576. Campaign log
   out/d72b/CAMPAIGN.md on Perlmutter; RANK5_DESIGN 9.6.
