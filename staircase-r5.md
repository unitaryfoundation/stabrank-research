# STAIRCASE pivot: deciding r(5) — working file (Fable 5, branch main)

Successor session to the 2026-08-02/03 campaign. Target: the designated pivot
r(5) ∈ {4, 6, 8} via the case-(iii) elimination (campaign-registry.md, "Final
state" A). The detailed agent derivations (Theorem A2, matching-parity kills)
were delivered in conversation and not committed, so this file re-derives the
whole 4-family exclusion from the definition; nothing is imported untrusted.

Status labels as in the repo convention: [PROVED-HERE], [SKETCH], [OPEN].

## §1. Definition and reconstruction check

**Definition (r(n)).** r(n) is the least N such that there exist symmetric
matrices M₁, …, M_N ∈ F₂^{n×n} with

    Σ_{i=1}^N det(M_i + diag x) = 1   for all x ∈ F₂ⁿ.

**Reconstruction note [PROVED-HERE].** The registry states the system only as
"Σ det(M_i + diag x) = 1"; symmetry is not written there but is forced by the
recorded facts, and the asymmetric relaxation is strictly weaker:

  * With arbitrary (non-symmetric) matrices, N = 2 works already at n = 3:
    take M₁ the cyclic permutation matrix (entries (1,2), (2,3), (3,1) equal
    to 1) and M₂ = 0. Then det(M₁ + diag x) = x₁x₂x₃ + 1 and
    det(M₂ + diag x) = x₁x₂x₃, summing to 1 for all x. This contradicts the
    multiply-audited value r(3) = 4, so the intended dictionary is symmetric.
  * With symmetry, the registry's size-4 structure equation
    (ΣM_i)_{jk} = ⟨w_j, w_k⟩ is exactly the |T| = 2 constraint derived in §2
    below (it is false as stated for general matrices, where the constraint
    involves products (M_i)_{jk}(M_i)_{kj} instead of entries of ΣM_i).
  * The matchings formula of §2 reproduces the campaign's "labeled-matching"
    and "matching-parity" language, and gives r(1) = r(2) = 2, N even, and
    r(5) ∈ {4, 6, 8} (§3), matching the registry ledger.

All of §2–§3 is proved from the definition; agreement with the recorded
campaign facts is treated as corroboration, not as a source.

## §2. The constraint system [PROVED-HERE]

**Lemma 2.1 (multilinear expansion).** For any M ∈ F₂^{n×n},
det(M + diag x) = Σ_{T ⊆ [n]} x^{[n]∖T} det(M_T), where M_T is the principal
submatrix on rows and columns T, x^S = Π_{j∈S} x_j, and det(M_∅) = 1.

*Proof.* Expand det by multilinearity in the rows, writing row j of M + diag x
as (row j of M) + x_j e_j. For a choice S ⊆ [n] of rows where the x_j e_j part
is taken, Laplace expansion of those unit rows deletes row and column j for
each j ∈ S, leaving x^S det(M_{[n]∖S}). Sum over S and set T = [n]∖S. ∎

Since the multilinear monomials x^S are a basis of the space of functions
F₂ⁿ → F₂, the defining condition is equivalent to the system

    (C_T)  Σ_{i=1}^N det((M_i)_T) = [T = [n]]   for every T ⊆ [n].

**Lemma 2.2 (matchings formula).** For symmetric M ∈ F₂^{n×n} with diagonal
d and off-diagonal entries m_{ab},

    det(M_T) = Σ_μ (Π_{j ∈ T∖V(μ)} d_j) (Π_{{a,b} ∈ μ} m_{ab}),

the sum over all partial matchings μ of T (including the empty matching);
V(μ) is the set of matched vertices.

*Proof.* det(M_T) = Σ_σ Π_{j∈T} M_{j,σ(j)} over permutations σ of T (signs
vanish mod 2). If σ ≠ σ⁻¹, the terms for σ and σ⁻¹ are equal by symmetry of M
and cancel mod 2. The surviving permutations are involutions, i.e. partial
matchings; fixed points contribute d_j and 2-cycles contribute m_{ab}² = m_{ab}. ∎

**Consequences.**
  * (C_∅): N ≡ 0 (mod 2).
  * (C_{j}): Σ_i d_i = 0, where d_i = diag(M_i) ∈ F₂ⁿ.
  * (C_{jk}): Σ_i d_{i,j} d_{i,k} + (Σ_i M_i)_{jk} = 0.
  * (C_{jkl}): Σ_i [d_{i,j}d_{i,k}d_{i,l} + d_{i,j}m_{i,kl}
      + d_{i,k}m_{i,jl} + d_{i,l}m_{i,jk}] = 0.
  * (C_T, |T| = 4): Σ_i [d^4-term + Σ_{pairs} d d m + m_{ab}m_{cd}
      + m_{ac}m_{bd} + m_{ad}m_{bc}] = 0.
  * (C_{[5]}): as in Lemma 2.2 with |T| = 5, total equal to 1.

**Lemma 2.3 (symmetries).** The system is preserved by: (a) common diagonal
shift M_i ↦ M_i + diag(c) (substitute x ↦ x + c); (b) simultaneous
permutation congruence M_i ↦ P M_i Pᵀ; (c) reordering the family. ∎

**Lemma 2.4 (product bound).** r(n₁ + n₂) ≤ r(n₁) r(n₂), via the family
(M_i ⊕ M'_j): det((M_i ⊕ M'_j) + diag(x,y)) = det(M_i + diag x)det(M'_j + diag y),
and the double sum factors as 1·1. ∎

**Lemma 2.5 (base values).** r(1) = 2 (matrices (1) and (0); N = 1 fails by
C_∅) and r(2) = 2 (M₁ = [[0,1],[1,0]], M₂ = 0: det(M₁ + diag x) = x₁x₂ + 1,
det(M₂ + diag x) = x₁x₂). ∎

## §3. N = 2 dies at odd n; the window for r(5) [PROVED-HERE]

**Lemma 3.1.** For odd n there is no 2-element family. Hence r(n) ≥ 4 for
odd n ≥ 3.

*Proof.* C_{j} forces d₁ = d₂; normalize d₁ = d₂ = 0 by Lemma 2.3(a). By
Lemma 2.2 every principal minor of odd size is a sum over perfect matchings
of an odd set, which do not exist, so det((M_i)_{[n]}) = 0 for both i and
C_{[n]} reads 0 = 1. ∎

**Corollary 3.2.** r(5) ∈ {4, 6, 8}: lower bound 4 by Lemma 3.1 and C_∅
(N even); upper bound 8 = r(2)r(3) by Lemma 2.4, using r(3) ≤ r(1)r(2) = 4.

The remaining question: does a 4-family exist at n = 5? If not, r(5) ∈ {6, 8},
the first strict growth past r(3) = r(4) = 4.

## §4. Case split for 4-families [PROVED-HERE]

Let N = 4 with diagonals d₁ + d₂ + d₃ + d₄ = 0 (C_{j}). Up to reordering and
common shift, exactly three diagonal patterns exist:

  (i)   all equal: normalize d₁ = d₂ = d₃ = d₄ = 0.
  (ii)  two pairs: normalize d₁ = d₂ = 0, d₃ = d₄ = g ≠ 0.
        (The pattern (d,d,d,e) with e ≠ d is impossible: the sum is d + e ≠ 0.
        Three distinct values (d,d,e,f) force e = f, impossible.)
  (iii) four distinct: the zero-sum condition makes {d₁,d₂,d₃,d₄} an affine
        2-flat; normalize to {0, u, v, u+v} with u, v linearly independent.

**Lemma 4.1 (case (i) is impossible).** With all diagonals zero, every odd
principal minor vanishes (Lemma 2.2, no perfect matchings), so C_{[5]} reads
0 = 1. ∎

## §5. Case (ii) is impossible [PROVED-HERE]

Setup: d₁ = d₂ = 0, d₃ = d₄ = g ≠ 0; normalize g = 1_{[s]}, s = |g| ∈ {1,…,5}.
Write A = M₃, B = M₄ (common diagonal g), D = A + B (zero diagonal),
d_e = D entry on the pair e.

**Step 0 (reductions).** M₁, M₂ are alternating, so by Lemma 2.2 they
contribute 0 to every odd-size constraint (a matching cannot cover an odd
set). Hence for all odd-size T:

    (O_T)  det(A_T) + det(B_T) = [T = [5]].

|T| = 1 is automatic. If D = 0 then A = B and O_{[5]} reads 0 = 1; so D ≠ 0.

**Step 1 (|T| = 3 determines D).** By Lemma 2.2,
det₃(A_T) = g_j g_k g_l + g_j a_{kl} + g_k a_{jl} + g_l a_{jk} for
T = {j,k,l}, so O_T becomes

    (★)  g_j d_{kl} + g_k d_{jl} + g_l d_{jk} = 0  for all triples.

Solving (★) by cases on |T ∩ supp(g)|:
  * j, k, l ∈ supp(g): d_{kl} + d_{jl} + d_{jk} = 0 on all triples of
    supp(g). Fixing a base point and setting f(a) = d_{base,a} gives
    d_{ab} = f(a) + f(b) on supp(g) (the "cut" form; direct check of
    consistency on base-free triples). Requires s ≥ 3 to bite.
  * j, k ∈ supp(g), l ∉: d_{kl} + d_{jl} = 0, so d_{jl} =: h(l) is
    independent of j ∈ supp(g) (requires s ≥ 2).
  * j ∈ supp(g), k, l ∉: d_{kl} = 0.
So D is: a cut matrix f(a) + f(b) on supp × supp, constant columns h(l) on
supp × outside, zero on outside × outside.

**Step 2 (O_{[5]} is identically 0).** We show that for every s and every
choice of f, h and of A, the top constraint evaluates to 0, contradicting
O_{[5]} = 1. Throughout, B^μ = Π_{e∈μ}(a_e + d_e), so
det₅(A) + det₅(B) = Σ_μ Σ_{∅ ≠ E ⊆ μ} A^{μ∖E} D^E over matchings μ with
unmatched set inside supp(g) (Lemma 2.2).

*Case s = 5.* D is the cut matrix of a partition (P,Q) of [5], nontrivial
since D ≠ 0.
 - (p,q) = (1,4), P = {1}: the sum collapses to Σ_{j≥2} det₃(A_{[5]∖{1,j}})
   (each matching hitting the cut does so in the unique edge at vertex 1,
   and removing it leaves an arbitrary matching of the complementary
   3-set). Each det₃ = 1 + (sum of its three off-diagonal entries); the
   constants contribute 4·1 = 0 and each entry a_{kl} (k,l ≥ 2) appears in
   exactly the two terms j ∉ {k,l}, so the total is 0.
 - (p,q) = (2,3), P = {1,2}: group by the set E of cut edges used:
   Σ_E det(A_{[5]∖V(E)}) over nonempty sets of disjoint cut edges. Single
   cut edges (6 of them) give Σ_e det₃(A_{[5]∖e}) = 6·1 + Σ_e s₂(A_{[5]∖e});
   for every pair {k,l}, the number of cut edges disjoint from it is even
   (0 or 2 by direct count), so this layer is 0. Pairs of disjoint cut
   edges (6 of them) each leave det₁ = 1, contributing 6·1 = 0. Total 0.

*Case s = 4* (outside vertex 5). Matchings with odd unmatched ⊆ supp: either
one pair {a,5} (unmatched [4]∖{a}) or two pairs {b,5}, {c,d} (unmatched
j ∈ [4]). The single-pair layer contributes Σ_a d_{a5} = 4h = 0. The
two-pair layer contributes, after expanding B and cancelling doubled terms,
Σ_{b∈[4]} a_{b5} (# cut pairs of D inside [4]∖{b}). For every partition
(P,Q) of [4] and every b, |P∖b||Q∖b| is even (check (4,0), (3,1), (2,2)),
and the h-terms appear an even number of times. Total 0.

*Case s = 3* (outside {4,5}; d_{45} = 0, d_{j4} = h₄, d_{j5} = h₅ on supp).
Admissible matchings: {4,5} plus one pair of supp (unmatched one supp
vertex), or {x,4}, {y,5} with x, y ∈ supp. The m₄₅ layer contributes
d₄₅ = 0. The m₄₅ m_{cd} layer contributes a₄₅ (# cut pairs of supp), even
for partitions of a 3-set ((3,0): 0, (2,1): 2). The split layer contributes
Σ h₄ h₅ (6 terms, 0) plus Σ a_{x4} h₅ and Σ h₄ a_{y5}, in each of which
every entry appears twice. Total 0.

*Case s = 2* (supp = {1,2}). (★) forces d_{kl} = 0 for k,l ≥ 3 and
d_{1l} = d_{2l} =: h_l (l ≥ 3); d₁₂ is free. Admissible matchings leave one
of 1, 2 unmatched: for unmatched 1, μ = {2,l} ∪ {c,d} with {c,d} =
{3,4,5}∖{l}; B differs by h_l on the first edge and agrees on {c,d}, so the
layer is Σ_l h_l a_{cd(l)}; the unmatched-2 layer gives the same sum again
(with a_{1l}-edges), and the two copies of each h_l a_{cd(l)} pattern cancel
in total: unmatched-1 gives Σ_l h_l a_{cd(l)} and unmatched-2 gives
Σ_l h_l a_{cd(l)} where both a_{cd(l)} are the same entry (edges {c,d}
avoid 1 and 2). Total 0.

*Case s = 1* (supp = {1}). (★) forces d_{kl} = 0 for all k,l ≥ 2; the only
admissible matchings leave 1 unmatched and use edges inside {2,3,4,5},
where D vanishes, so A and B agree termwise. Total 0.

In every case O_{[5]} evaluates to 0 ≠ 1. **Case (ii) admits no 4-family.** ∎

Remark: only |T| ∈ {1, 2, 3} and T = [5] were used, matching the campaign's
recorded footprint for the repeated-diagonal kills; the |T| = 4 constraints
and the freedom in M₁ were never needed.

## §6. Case (iii): the ten orbits [OPEN — setup]

Diagonals {0, u, v, u+v}, u, v independent. Encode the flat by the 2×5 matrix
W with columns w_j = (u_j, v_j) ∈ F₂². The symmetry group available after
fixing the normalization is S₅ on coordinates together with GL₂(F₂) acting on
(u, v) (which permutes the three nonzero diagonals and re-labels the family),
so orbits correspond to multisets of column types {00, 01, 10, 11} of size 5
with at least two independent nonzero columns, i.e. to pairs
(z, λ) where z = #{j : w_j = 0} and λ is a partition of 5 − z into at least
two and at most three parts (the multiplicities of the three nonzero types).

Orbit list (z; λ):
  O1 (0; 4+1)   O2 (0; 3+2)   O3 (0; 3+1+1)   O4 (0; 2+2+1)
  O5 (1; 3+1)   O6 (1; 2+2)   O7 (1; 2+1+1)
  O8 (2; 2+1)   O9 (2; 1+1+1)
  O10 (3; 1+1)

Structure equation from (C_{jk}) [PROVED-HERE]: Σ_i d_{i,j}d_{i,k}
= u_j u_k + v_j v_k + (u+v)_j (u+v)_k = u_j v_k + u_k v_j = ⟨w_j, w_k⟩, so

    (S := Σ_i M_i) has zero diagonal and S_{jk} = ⟨w_j, w_k⟩,

the symplectic Gram of the columns; rank(S) ≤ 2, and S_{jk} = 1 exactly when
w_j, w_k are independent (distinct nonzero types).

### 6.1 Machinery [PROVED-HERE]

Vertex types: t_j ∈ {0, α, β, γ} according to w_j = (u_j, v_j) ∈
{00, 01, 10, 11}; write φ_j = (u_j, v_j, u_j + v_j) ∈ F₂³, so φ = 0 for
type 0 and φ ∈ {(0,1,1), (1,0,1), (1,1,0)} for α, β, γ. For an edge
e = {a,b} let m_e = (m_{2,e}, m_{3,e}, m_{4,e}) ∈ F₂³; the entry of M₁ is
determined by (C_{ab}): m_{1,e} = p_e + m_{2,e} + m_{3,e} + m_{4,e} with
p_e = ⟨w_a, w_b⟩ = [t_a, t_b distinct nonzero].

**Triple layer (T3).** (C_{jkl}) reads

    ⟨φ_j, m_{kl}⟩ + ⟨φ_k, m_{jl}⟩ + ⟨φ_l, m_{jk}⟩ = c_{jkl},

where the cubic diagonal term c_{jkl} = Σ_i d_i^{{j,k,l}} satisfies:
c = 1 iff the three types are (x, x, y) with x ≠ y both nonzero; c = 0
otherwise (direct check over the type table).

**Top layer (T5).** det₅(M₁) = 0 (alternating, odd size). For i ≥ 2,

    det₅(M_i) = Σ_{U odd, U ⊆ supp(d_i)} Pf'((M_i)_{[5]∖U}),

where Pf'(K) is the parity-free Pfaffian (sum over perfect matchings of
products of entries; Pf' of a 2-set is the entry, of the empty set is 1).
We write Pf(M^{∖j}) := Pf'(M_{[5]∖{j}}) (a 3-term sum on 4 vertices).

The |T| = 4 layer is recorded for completeness but has not been needed:
every kill below uses only |T| ≤ 3 and C_{[5]}.

**Working pattern.** For each orbit: (a) write (T3); (b) the C_{[5]} layer
multiplying common interior entries collapses via (T3) combinations (in
O8, the c = 1 value of the unique mixed triple cancels exactly against the
deep-unmatched term of M₄); (c) the remaining quadratic layer, after
eliminating per-vertex boundary variables by (T3), cancels monomial by
monomial. Observed so far: C_{[5]} ≡ 0 identically on the (T3) solution
space. Each orbit is checked independently below.

### 6.2 Orbit O10 (z = 3; types β, α on vertices 1, 2) [PROVED-HERE]

u = e₁, v = e₂. All c = 0. (T3) gives: interior edges {kl} ⊆ {3,4,5} have
m_{2,kl} = m_{3,kl} = m_{4,kl} =: n_{kl} (from triples {1,k,l} and
{2,k,l}); triples {1,2,k} give (E1_k): m_{2,2k} + m_{4,2k} + m_{3,1k}
+ m_{4,1k} = 0. The top layer is

  C_{[5]} = Pf(M₂^{∖1}) + Pf(M₃^{∖2}) + Pf(M₄^{∖1}) + Pf(M₄^{∖2})
          = Σ_{k∈{3,4,5}} n_{{3,4,5}∖k} · [m_{2,2k} + m_{3,1k} + m_{4,2k} + m_{4,1k}]
          = Σ_k n · (E1_k) = 0 ≠ 1. ∎

### 6.3 Orbit O9 (z = 2; types β, α, γ on 1, 2, 3) [PROVED-HERE]

u = (1,0,1,0,0), v = (0,1,1,0,0). All types distinct, so all c = 0.
(T3): (F1) m_{2,23} + m_{4,23} + m_{3,13} + m_{4,13} + m_{2,12} + m_{3,12} = 0;
for k ∈ {4,5}: (F2_k) (m_{2,2k}+m_{4,2k}) + (m_{3,1k}+m_{4,1k}) = 0,
(F3_k) (m_{2,3k}+m_{4,3k}) + (m_{2,1k}+m_{3,1k}) = 0,
(F4_k) (m_{3,3k}+m_{4,3k}) + (m_{2,2k}+m_{3,2k}) = 0;
{a,4,5}-triples force m_{2,45} = m_{3,45} = m_{4,45} =: q.

C_{[5]} = Σ of six Pfaffians (M₂ misses 1 or 3; M₃ misses 2 or 3; M₄
misses 1 or 2). The q-layer collects exactly the (F1) combination and
vanishes. Parametrizing the k-boundary variables by
(a,…) = (m_{2,1k}, m_{3,1k}, m_{4,1k}, m_{2,2k}, m_{3,2k}, m_{4,2k},
m_{2,3k}, m_{3,3k}, m_{4,3k}) and eliminating with (F2–F4):
f = b+c+d, i = a+b+g, h = a+b+g+d+e, the residual quadratic layer

  d(g'+a') + d'(g+a) + b(h'+e') + b'(h+e) + i'(f+c) + i(f'+c')

expands and cancels monomial by monomial (h+e = a+b+g+d, f+c = b+d,
i = a+b+g and primes for k = 5; all sixteen resulting monomials occur in
pairs). C_{[5]} = 0 ≠ 1. ∎

### 6.4 Orbit O8 (z = 2; types β, β, α on 1, 2, 3) [PROVED-HERE]

u = (1,1,0,0,0), v = (0,0,1,0,0), supp d₄ = {1,2,3}. The unique
nonvanishing cubic is c_{123} = 1 (types (β,β,α)):
(G1) (m_{2,23}+m_{4,23}) + (m_{2,13}+m_{4,13}) + (m_{3,12}+m_{4,12}) = 1;
(G2_k) (m_{2,2k}+m_{4,2k}) + (m_{2,1k}+m_{4,1k}) = 0,
(G3_k) (m_{2,3k}+m_{4,3k}) + (m_{3,1k}+m_{4,1k}) = 0,
(G4_k) (m_{2,3k}+m_{4,3k}) + (m_{3,2k}+m_{4,2k}) = 0, k ∈ {4,5};
{a,4,5}-triples force m_{2,45} = m_{3,45} = m_{4,45} =: q.

Top layer: det₅(M₄) has the extra deep term with unmatched {1,2,3}
(all of supp d₄), equal to q. Hence the q-layer of C_{[5]} is
q·[(G1)-combination] + q = q(1 + 1) = 0: the inhomogeneity c₁₂₃ = 1 is
cancelled precisely by the deep-unmatched term. The residual quadratic
layer, after eliminating (f = a+c+d, i = b+c+g, e = a+b+d per k, with
h = m_{3,3k} free), again cancels monomial by monomial. C_{[5]} = 0 ≠ 1. ∎

### 6.5 Boundary-functional criterion for z ≥ 1 orbits [PROVED-HERE]

Let vertex 5 have type 0. Every matching relevant to det₅(M_i) matches
vertex 5 to some a ∈ [4], so with s_a := (m_{2,a5}, m_{3,a5}, m_{4,a5}) the
top constraint takes the bilinear form

    C_{[5]} = Σ_{a∈[4]} ⟨s_a, κ̃_a⟩,

where κ̃_a ∈ F₂³ collects, for each i, the sum of the core entries m_{i,ē}
over the pairs ē complementary to {j, a} for j ranging over the Pf-list
J_i = {j ∈ supp(d_i)} ∪ (deep-U corrections: for |U| = 3 layers whose
complementary pair contains 5, a unit vector is added to κ̃_a).

The (T3) constraints involving vertex 5 are exactly the harmonicity
relations ⟨φ_a, s_b⟩ + ⟨φ_b, s_a⟩ = 0 for core pairs {a,b}. Therefore
C_{[5]} vanishes identically on the boundary space iff the covector
(κ̃_a)_a is a symmetric combination of the constraint covectors:

    (SYM)  ∃ λ_{ab} = λ_{ba} ∈ F₂ with κ̃_a = Σ_{b≠a} λ_{ab} φ_b  for all a.

Since α + β + γ = 0, span{φ_b} = W := {x ∈ F₂³ : x₁+x₂+x₃ = 0}, and (SYM)
first requires κ̃_a ∈ W (a parity condition), then a finite symmetric
linear system for λ. If (SYM) holds identically on the core-constraint
space, the orbit dies; if it fails on part of that space, boundary values
achieving C_{[5]} = 1 exist and the |T| = 4 layer becomes load-bearing.

For orbits O9, O10 this reproduces the §6.2–6.3 kills. For O8 the deep-U
corrections implement the c = 1 cancellation of §6.4.

Convention for §6.5–6.9: s_a components are indexed by the matrix,
(s_a)_1 ↔ M₂, (s_a)_2 ↔ M₃, (s_a)_3 ↔ M₄; a deep-U term d_i^U m_{i,b5}
adds the M_i-indicator to κ̃_b. In the basis (α, β) of W, a vector
(p, q, r) with p+q+r = 0 equals qα + pβ, so c^β = first component,
c^α = second component.

*Cautionary note (2026-08-04):* a first pass derived the O7
representability conditions with two slips (a dropped c₃^α term in the
consistency relations, and a deep-U correction attached to the wrong
component), leading to a spurious "stratum m_{3,12} = 1 survives"
conclusion. Testing against the explicit core
(m₂ = m₄ = 0, m₃ only on edges 12 and 34) exposed the error: there
C_{[5]} = ⟨s₃,γ⟩ + ⟨s₄,α⟩ vanishes by the (3,4) harmonicity relation.
The corrected derivations below were re-checked against that example.

### 6.6 Orbit O7 (z = 1; types β, β, α, γ on 1, 2, 3, 4) [PROVED-HERE]

u = (1,1,0,1,0), v = (0,0,1,1,0), w = (1,1,1,0,0);
supp d₂ = {1,2,4}, supp d₃ = {3,4}, supp d₄ = {1,2,3}.
Nonzero cubics: c₁₂₃ = c₁₂₄ = 1. Core (T3):
  (H1) (m₂,23+m₄,23)+(m₂,13+m₄,13)+(m₃,12+m₄,12) = 1
  (H2) (m₂,24+m₄,24)+(m₂,14+m₄,14)+(m₂,12+m₃,12) = 1
  (H3) (m₂,34+m₄,34)+(m₃,14+m₄,14)+(m₂,13+m₃,13) = 0
  (H4) (m₂,34+m₄,34)+(m₃,24+m₄,24)+(m₂,23+m₃,23) = 0.
Deep-U corrections: U = {1,2,4} of M₂ adds (1,0,0) to κ̃₃; U = {1,2,3}
of M₄ adds (0,0,1) to κ̃₄.

For the type multiset (β, β, α, γ) the symmetric system for λ has the
consistency conditions
  (i)   c₃^α = c₄^α,
  (ii)  c₁^α + c₂^α + c₃^β + c₃^α + c₄^β = 0,
  (iii) c₁^β + c₂^β + c₄^β = 0,
which are also sufficient (explicit back-substitution). Evaluating:
(i) both sides are m₃,12. (iii) is K₂,₁ + K₂,₂ + K₂,₄ =
(m₂,34+m₂,23)+(m₂,34+m₂,13)+(m₂,23+m₂,13) = 0 identically. For (ii),
K₃,₁+K₃,₂+K₂,₃+K₂,₄+1 = m₃,12 modulo H2 and H3+H4 (substitute
m₃-sums via H3+H4, then apply H2), so (ii) = m₃,12 + c₃^α = m₃,12 +
m₃,12 = 0 identically. The parity conditions κ̃_a ∈ W are H4, H3, H2,
H1 respectively (the two c = 1 inhomogeneities matching the two
corrections). Hence (SYM) holds identically, C_{[5]} ≡ 0 ≠ 1. ∎

### 6.7 Orbit O6 (z = 1; types β, β, α, α) [PROVED-HERE]

u = (1,1,0,0,0), v = (0,0,1,1,0), w = (1,1,1,1,0); all four core cubics
equal 1; supp d₄ ⊇ [4] gives deep-U corrections (0,0,1) to every κ̃_a.
Core (T3): (I1)–(I4) with c = 1 each (same shape as (H1)–(H4) with the
type pattern (β,β,α,α)). Symmetric-representability conditions for types
(β,β,α,α): (a) c₁^β = c₂^β, (b) c₃^α = c₄^α,
(c) c₁^α + c₂^α + c₃^β + c₄^β = 0 (and these suffice). Evaluation:
(a): both sides m₂,34. (b): both sides m₃,12. (c): equals
(m₃,24+m₃,23)+(m₃,14+m₃,13)+(m₂,24+m₂,14)+(m₂,23+m₂,13), which
vanishes modulo I1+I2 and I3+I4. Parity: κ̃_a ∈ W is I4, I3, I2, I1
respectively (each cubic 1 cancelling a correction). C_{[5]} ≡ 0 ≠ 1. ∎

### 6.8 Orbit O5 (z = 1; types β, β, β, α) [PROVED-HERE]

u = (1,1,1,0,0), v = (0,0,0,1,0), w = (1,1,1,1,0); cubics c₁₂₄ = c₁₃₄
= c₂₃₄ = 1, c₁₂₃ = 0. Deep-U corrections: (0,0,1) to every κ̃_a (from
M₄, supp = [4]) and additionally (1,0,0) to κ̃₄ (from U = {1,2,3} of
M₂). Core (T3): (J1) Σ (m₂+m₄) over edges of {1,2,3} = 0;
(J2)–(J4) with c = 1 on the triples through vertex 4.
Conditions for types (β,β,β,α): (a) c₄^α = 0,
(b) c₄^β = c₁^α + c₂^α + c₃^α, (c) c₁^β + c₂^β + c₃^β = 0 (sufficient).
Evaluation: (a): c₄^α = κ_{3,4} = 0 identically. (b): c₄^β =
m₂,23+m₂,13+m₂,12+1 (the (1,0,0) correction), and c₁^α+c₂^α+c₃^α =
m₃,23+m₃,13+m₃,12; equality holds identically since J1 converts the
left side to m₄-entries and J2+J3+J4 reads
m₃,12+m₄,12+m₃,13+m₄,13+m₃,23+m₄,23 = 1. (c): the three c^β sums cancel
pairwise. Parity: κ̃_a ∈ W is J4, J3, J2, J1 respectively. C_{[5]} ≡ 0. ∎

### 6.9 Compact form of the top constraint [PROVED-HERE]

For any type assignment, grouping det₅ by the pair of disjoint edges of a
matching (which always misses exactly one vertex j) gives

  C_{[5]} = Σ_{{e,f} disjoint} Q_{φ_j(e,f)}(m_e, m_f)
          + Σ_e Σ_i [σ(i)-vertices ⊆ e] m_{i,e}
          + Σ_i [no σ(i)-vertex],

where Q_φ(x, y) = Σ_i φ_i x_i y_i, j(e,f) is the missed vertex, and
σ(2), σ(3), σ(4) = α, β, γ are the type classes missing from
supp d₂, supp d₃, supp d₄. This reproduces the boundary-bilinear form of
§6.5 when a type-0 vertex exists and organizes the z = 0 computations.

### 6.10 Orbit O1 (z = 0; types β,β,β,β,α) [PROVED-HERE]

Vertex 5 has type α; supp d₂ = [4], supp d₃ = {5}, supp d₄ = [5];
constant layer 1 (from M₄), linear layer Σ_a m_{2,a5} + Σ_e m_{4,e}.
(T3): core triples T ⊆ [4] give Σ_{e ⊆ T}(m_{2,e} + m_{4,e}) = 0, so
n_e := m_{2,e}+m_{4,e} is a cut form on K₄ (in particular Σ_core n_e = 0
over any triangle and Σ over all six edges of the three quantities
X_a-type sums used below behave as for cuts, with all triangle counts
even); spoke triples {j,k,5} give m_{3,jk} = 1 + q_j + q_k + m_{4,jk}
with q_a := m_{2,a5} + m_{4,a5}. Substituting into the compact form:
the constant 1 from M₄ cancels against the constant of the
missed-5 layer; all linear layers cancel against Q_tot = Σq_a; the
spoke-core bilinear sums Σ_a q_a X_a occur twice; and the remaining
Σ_{pm of K₄} Q_e Q_f (Q_e = q_j + q_k) has every product q_aq_b
appearing exactly twice over the three pairings. C_{[5]} ≡ 0 ≠ 1. ∎
(The cut-correction sums C_a = |P∖a||Q∖a| vanish mod 2 for every
partition of [4], as in §5.)

### 6.11 Orbit O2 (z = 0; types β,β,β,α,α) [PROVED-HERE]

Vertices 1–3 type β, 4–5 type α; supp d₂ = {1,2,3}, supp d₃ = {4,5},
supp d₄ = [5]; constant layer 1 (M₄), linear layer m_{2,45} + Σ_e m_{4,e}.
(T3): the single core triangle gives Σ_core (m₂+m₄) = 0; the six
mixed triples give m_{3,jk} = 1 + m_{4,jk} + ρ_{j4} + ρ_{k4} together
with the consistency ρ_{j4} + ρ_{j5} = δ independent of j
(ρ_{jb} := m_{2,jb} + m_{4,jb}); the three {j,4,5} triples give
m_{3,j4} + m_{3,j5} = 1 + τ + m_{4,j4} + m_{4,j5} with
τ := m_{2,45} + m_{4,45}. Substituting into the compact form and
cancelling (constants, τ-, Xc-, φ_l- and cross-bilinear layers each
appear twice; the residual Σ_{a≠b} ρ_{a4}ρ_{b4} is a doubled sum):
C_{[5]} ≡ 0 ≠ 1. ∎  (m_{3,45} never occurs in C_{[5]}.)

### 6.12 Orbit O4 (z = 0; types β,β,α,α,γ) [PROVED-HERE]

Vertices 1,2 = β; 3,4 = α; 5 = γ; supp d₂ = {1,2,5}, supp d₃ = {3,4,5},
supp d₄ = {1,2,3,4}; linear layer m₂,34 + m₃,12 + Σ_{a≤4} m₄,a5; c = 1
exactly on the six triples with a repeated type. (T3) yields, with
x_k = (m₂+m₄)(m_{k5}), y_j = (m₃+m₄)(m_{j5}) (j ∈ {1,2}, k ∈ {3,4}):
(m₂+m₃)(m_{jk}) = x_k + y_j on the four cross edges; m₃,12 =
m₄,12 + 1 + P and m₂,34 = m₄,34 + 1 + R with P = (m₂+m₄)(m₁₃+m₂₃)
(= same with k = 4, the consistency CA), R = (m₂+m₄)(m₁₃+m₁₄) + x₃+x₄
(row-2 version equal by CA); and the two remaining relations
(B″) (r₁+t₁)+(r₂+t₂) = p₂+p₄+P, (D″) (s₃+t₃)+(s₄+t₄) = q₃+q₄+R in the
spoke entries r = m₂,·₅, s = m₃,·₅, t = m₄,·₅. Substituting into the
compact form of §6.9: the constant and all linear layers cancel via
(B″), (D″); the product layers reduce to R(t₁+t₂) + P(t₃+t₄) + CS + M5,
and after replacing r+t = x, s+t = y and using both CA-equal versions of
P, R appropriately, every remaining bilinear monomial occurs exactly
twice. C_{[5]} ≡ 0 ≠ 1. ∎

### 6.13 Orbit O3 (z = 0; types β,β,β,α,γ) [PROVED-HERE]

Vertices 1,2,3 = β; 4 = α; 5 = γ; supp d₂ = {1,2,3,5}, supp d₃ = {4,5},
supp d₄ = {1,2,3,4}; linear layer Σ_j m₂,j4 + m₂,45 + Σ_j m₄,j5 + m₄,45.
(T3): with u_j = (m₂+m₄)(m_{j4}), w_j = (m₂+m₄)(m_{j5}),
y_j = (m₃+m₄)(m_{j5}), τ = (m₂+m₄)(m₄₅):
core edges satisfy m₃,jk = m₄,jk + 1 + u_j + u_k and
m₂,jk = m₄,jk + u_j+u_k+w_j+w_k (the {1,2,3}-triangle relation is then
automatic, rank 9); the mixed triples give (m₂+m₃)(m_{j4}) = τ + y_j.
Substitution into §6.9 collapses everything except

  Σ_{j≠k} c_j e_k + Σ_{j≠k} d_j g_k + Σ_{j≠k}(c_j+d_j)g_k
  + Σ_{j≠k}(e_j+g_j)c_k

(c, d = m₂, m₄ on 4-spokes; e, g = m₂, m₄ on 5-spokes), which vanishes
as transpose pairs. C_{[5]} ≡ 0 ≠ 1. ∎

## §6.14 Conclusion of the elimination [PROVED-HERE, pending one
independent pass]

**Theorem R5.** Let M₁, …, M₄ ∈ F₂^{5×5} be symmetric and satisfy
Σ_i det((M_i)_T) = 0 for every T with |T| ≤ 3. Then
Σ_i det₅(M_i) = 0. Consequently there is no 4-family at n = 5, and

    r(5) ∈ {6, 8}:  r(4) = 4 < 6 ≤ r(5) — the first strict growth.

*Proof.* C_{j} forces the diagonals to sum to zero; §4 splits into the
three diagonal patterns; §4.1, §5, and §6.2–6.13 (all ten S₅ × GL₂(F₂)
orbits of 2-flats) each derive C_{[5]} = 0 from |T| ≤ 3 alone. The
|T| = 4 constraints and the entries of M₁ beyond the pair constraints
were never needed. With Corollary 3.2, r(5) ∈ {6, 8}. ∎

Remarks. (1) The refuter's conjecture r(n) = 2^{⌈n/2⌉} predicts
r(5) = 8; deciding 6 vs 8 needs a 6-family exclusion or construction and
is not attempted here. (2) The uniformity of the mechanism (every case
died at C_{[5]} ≡ 0 mod the ≤3 layer) suggests a structural theorem
behind Theorem R5; the compact form of §6.9 is the natural starting
point for a case-free proof and for attacking general odd n. (3) Per
the campaign's Final state A, strict growth feeds the STAIRCASE
program: with the depth-cap (F2) and degree-taming (F3) conjectures it
is the first step of the 2^{Ω(√n)} route; unconditionally it sharpens
the finite side of N ≥ min{r_der(n), Ω(n/log n)}. (4) A machine sanity
check of Theorem R5 (per-orbit SAT over ≤ 30 F₂ variables) would be a
natural sanctioned verification under the no-scripts directive, if
authorized.

## §7. The decision: r(5) = 6 [MACHINE-DECIDED, certificate below]

Machine campaign of 2026-08-04, explicitly sanctioned by the project
owner ("what are the next computational steps for you to run to prove
this bound"). Scripts in `machine/`. Two kinds of results: verifications
of Theorem R5, and a witness that settles 6 vs 8.

### 7.1 Two independent machine verifications of Theorem R5

(a) Affine-space check (`machine/r5_verify.c`). For every diagonal
assignment d₁ = 0, d₂, d₃ ∈ F₂⁵, d₄ = d₂+d₃ (all 1024 zero-sum
quadruples, using only the proven common-shift normalization of §2),
the |T| = 3 constraints form an affine system in the 30 off-diagonal
unknowns of M₂, M₃, M₄ (M₁ is eliminated by the pair constraints; its
3×3 minors vanish identically, which the run confirms numerically).
The top constraint C_{[5]} restricted to the solution space has degree
≤ 2 (spot-verified by cubic-difference tests), so C_{[5]} ≡ 0 on the
space iff it vanishes at a particular solution, at all single
null-basis steps, and at all pairs. Determinants are computed by F₂
Gaussian elimination and constraint rows extracted by evaluation, so
nothing from §2's matchings formula is reused. Result: all 1024
configurations pass; C_{[5]} ≡ 0 on the |T| ≤ 3 space everywhere.

(b) SAT exhaustion (`machine/family_sat.py`), which unlike (a) also
imposes the |T| = 4 constraints. The constraint polynomials are
obtained by ANF interpolation of actual determinant evaluations, CNF
via Tseitin gates, solver CaDiCaL 1.9.5. All 1024 diagonal
configurations are UNSAT for N = 4 at n = 5. The same encoder
reproduces the known values as controls: no 2-family at n = 3, 4, 5;
4-families exist at n = 3 and n = 4 (models re-verified against the
original definition Σ_i det(M_i + diag x) = 1 for all x before being
accepted).

### 7.2 A 6-family at n = 5 exists

Diagonal orbits at n = 5, N = 6: the 2²⁰ zero-sum diagonal 6-tuples
with d₁ = 0 reduce to 86 canonical orbits under S₅ × shift × reorder
(`machine/canon.c`). SAT search over the orbits found a model at orbit
17, diagonals (0, 0, e₁, e₁, e₂, e₂). Witness (symmetric, entries in
F₂; rows of each matrix):

    M₁ = 01111 10010 10011 11101 10110
    M₂ = 00000 00100 01011 00101 00110
    M₃ = 10010 00001 00010 10101 01010
    M₄ = 10100 00000 10010 00101 00010
    M₅ = 00000 01010 00000 01001 00010
    M₆ = 01001 11101 01000 00001 11010

(row a, position b is the entry M[a][b]; e.g. M₁ has zero diagonal and
edge set {12, 13, 14, 15, 24, 34, 35, 45}). Verification is finite and
independent of every derivation in this file: for each of the 32
vectors x ∈ F₂⁵, Σ_{i=1}^{6} det(M_i + diag x) = 1 over F₂. Checked
twice with independent implementations (bit-level Gaussian elimination
inside the search; exact integer determinants reduced mod 2 in sympy,
`machine/verify_6family.py`). The matrices are pairwise distinct, as
Theorem R5 forces (an equal pair would cancel and leave a 4-family).

**Theorem R6 (machine-assisted).** r(5) = 6. The lower bound is
Theorem R5 with Corollary 3.2 (no 2-family at odd n, no 4-family by
R5); the upper bound is the explicit witness above.

### 7.3 Consequences and the new growth picture

The refuted conjecture r(n) = 2^{⌈n/2⌉} predicted r(5) = 8. The known
values are now

    r(1) = 2, r(2) = 2, r(3) = 4, r(4) = 4, r(5) = 6,

(r(2) = 2 via the witness M₁ = antidiagonal(1,1), M₂ = 0, checked by
the same encoder). Every data point fits the linear formula

    r(n) = 2⌈n/2⌉,

which the product bound is consistent with (r(6) ≤ r(4)r(2) = 8;
linear predicts 6). This reorients the program: if r(n) is linear, the
staircase system in its present symmetric-determinant form cannot by
itself give superlinear lower bounds, and the conditional 2^{Ω(√n)}
route through r_der must either find growth elsewhere in the hierarchy
(derived/depth-capped variants) or fail. Deciding r(6) is therefore
the next pivot: r(6) = 6 (linear continues) versus r(6) = 8 (the
product bound is tight and growth is stepwise-but-faster).

Next computational rungs: r(6) via N = 6 orbit search at n = 6 (2²⁴
raw configurations, canonical orbits pending); r(7) ∈ 2ℤ with linear
prediction 8 (needs N = 6 exclusion plus an 8-family, or a 6-family
for a refutation in the other direction; the orbit enumeration at
n = 7 needs a smarter canonicalizer or the remote box).
