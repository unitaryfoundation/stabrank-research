# Calibration function F: upper bound frank_3(F) ≤ r² — proof and numerical verification

Setup. z = (x,y), x ∈ F_2^t, y = (y^{(0)},…,y^{(r−1)}), r = 2^t, disjoint blocks
y^{(i)} ∈ F_2^{2k}; q_i(y) = y^{(i)}_1 y^{(i)}_2 + … + y^{(i)}_{2k−1} y^{(i)}_{2k};
F(x,y) = (−1)^{q_x(y)}, x read as an index in [r] via binary. n = t + 2k·2^t.
frank_3(f) = minimal N with f = Σ_{i≤N} c_i e(Q_i), Q_i possibly nonclassical of
degree ≤ 2 (values in (1/4)Z/Z), c_i ∈ C. Classical (±1-valued) quadratic phases
are a subclass of this dictionary.

Status labels used throughout: **[PROVED]** (complete proof below), **[NUM-EXACT]**
(exhaustively verified by computer in exact/effectively-exact arithmetic),
**[HEURISTIC]** (incomplete search or heuristic evidence).

---

## Task 1. The upper bound [PROVED]

**Lemma 1 (upper bound).** For all t, k ≥ 1, frank_3(F) ≤ r² = 4^t, witnessed by a
decomposition into classical quadratic phases:

  F(x,y) = Σ_{α ∈ F_2^t} Σ_{x' ∈ F_2^t} ε_{α,x'} 2^{−t} · (−1)^{⟨α,x⟩ + q_{x'}(y)},
  ε_{α,x'} := (−1)^{⟨α,x'⟩} ∈ {±1}.

The decomposition has exactly r·2^t = 4^t = r² terms; the phase polynomials
⟨α,x⟩ + q_{x'}(y) of distinct terms (α,x') are pairwise distinct, so no two terms
merge, and the phase vectors are in fact linearly independent in C^{2^n}
(Lemma 2), so within this particular set of phases no term is removable.

**Proof.** Write F(x,y) = Σ_{x' ∈ F_2^t} 1[x = x'] (−1)^{q_{x'}(y)}, valid since
exactly one indicator fires. Expand the indicator in characters of F_2^t:
1[x = x'] = 2^{−t} Σ_{α ∈ F_2^t} (−1)^{⟨α, x + x'⟩} = 2^{−t} Σ_α (−1)^{⟨α,x'⟩}(−1)^{⟨α,x⟩}.
Substituting,

  F(x,y) = Σ_{x'} Σ_α 2^{−t}(−1)^{⟨α,x'⟩} · (−1)^{⟨α,x⟩ + q_{x'}(y)}.

Each polynomial Q_{α,x'}(z) := ⟨α,x⟩ + q_{x'}(y) is a classical polynomial of
degree ≤ 2 in z = (x,y) (degree exactly 2 since k ≥ 1: q_{x'} contains the
monomial y^{(x')}_1 y^{(x')}_2), so (−1)^{Q_{α,x'}} is a classical quadratic phase
and each term is a complex scalar (±2^{−t}) times such a phase. The number of
terms is #{(α,x')} = 2^t · 2^t = 4^t = r². ∎

**No automatic merging; exact term count.** The map (α,x') ↦ Q_{α,x'} is injective
as a map into polynomials (hence into functions, by uniqueness of the multilinear
representation of Boolean functions): if x' ≠ x'', then Q_{α,x'} − Q_{β,x''}
contains the quadratic monomial y^{(x')}_1 y^{(x')}_2 (the blocks are disjoint, so
quadratic parts of different blocks cannot cancel); if x' = x'' and α ≠ β the
difference is the nonzero linear form ⟨α+β, x⟩. Even allowing sign flips (constant
terms) merges nothing, since signs were already absorbed into the coefficients
ε_{α,x'}2^{−t}, all of which are nonzero. So the construction yields exactly r²
distinct dictionary elements with nonzero coefficients, and the bound is stated as
frank_3(F) ≤ r².

**Lemma 2 (independence of the r² phases used).** The r² vectors
v_{α,x'} = ((−1)^{⟨α,x⟩+q_{x'}(y)})_{(x,y)} are linearly independent in C^{2^n}.

**Proof.** v_{α,x'}(x,y) = χ_α(x) g_{x'}(y) with χ_α(x) = (−1)^{⟨α,x⟩},
g_{x'} = (−1)^{q_{x'}}. Suppose Σ d_{α,x'} χ_α g_{x'} = 0. Distinct characters
χ_α of F_2^t are linearly independent, so for each α: Σ_{x'} d_{α,x'} g_{x'} ≡ 0
on y. The g_{x'} are independent because g_{x'} depends only on block x': evaluate
at y = 0 (all g's equal 1) to get Σ_{x'} d_{α,x'} = 0; then, for each j, evaluate
at the point y^{(j)} = (1,1,0,…,0), other blocks 0 (so g_j = −1, g_{x'} = 1 for
x' ≠ j) to get Σ_{x'} d_{α,x'} − 2d_{α,j} = 0; subtracting, d_{α,j} = 0 for all j. ∎

Consequence: F does not lie in the span of any proper subset of these r² phases
(all coefficients are nonzero and the vectors are independent). This proves
minimality **within this chosen r²-element phase set only**; it says nothing about
other subsets of the full dictionary — see Tasks 4–5.

---

## Task 2.1–2.3. Exact numerical verification [NUM-EXACT]

Script: `verify_decomposition.py` (same scratchpad directory). All identity checks
are done in integer arithmetic: the claim Σ c_j v_j = F is verified as
Σ_j sign_j · v_j(z) = 2^t F(z) over Z at every one of the 2^n points (no floating
error at all). Ranks are computed from the exact integer Gram matrix; drop-one
residuals via the standard formula r_j = |c_j| / sqrt((G^{−1})_{jj}) (valid since
F = Σ c_j v_j exactly), cross-checked against direct `lstsq` for the three smaller
cases.

Output (complete):

```
=== case (t,k)=(1,1):  r=2, n=5, 2^n=32, r^2=4 terms ===
exact identity  sum_j c_j v_j == F  at all 32 points:  True
phase vectors pairwise distinct: True;  any pair equal up to sign: False
rank of the 4 x 32 phase matrix = 4  (full rank: True)
drop-one residuals ||F - proj_span(rest)||_2:  min = 2.738613, max = 2.738613
direct lstsq drop-one residuals: min = 2.738613; max |formula - direct| = 0.00e+00
recovered coefficients match +-2^-t construction: True

=== case (t,k)=(2,1):  r=4, n=10, 2^n=1024, r^2=16 terms ===
exact identity ... at all 1024 points:  True
distinct: True; up-to-sign coincidence: False; rank = 16 (full)
drop-one residuals: min = max = 7.483315;  lstsq agrees to 1.6e-14
recovered coefficients match: True

=== case (t,k)=(2,2):  r=4, n=18, 2^n=262144, r^2=16 terms ===
exact identity ... at all 262144 points:  True
distinct: True; up-to-sign coincidence: False; rank = 16 (full)
drop-one residuals: min = max = 127.331588;  lstsq agrees to 2.4e-11
recovered coefficients match: True

=== case (t,k)=(3,1):  r=8, n=19, 2^n=524288, r^2=64 terms ===
exact identity ... at all 524288 points:  True
distinct: True; up-to-sign coincidence: False; rank = 64 (full)
drop-one residuals: min = max = 82.209489   (formula only at this size)
recovered coefficients match: True

ALL CASES PASS: True
```

Summary: for (t,k) ∈ {(1,1),(2,1),(2,2),(3,1)} the r²-term decomposition of
Lemma 1 reproduces F **exactly at every point** (integer arithmetic — stronger
than the requested 1e−12 tolerance); the r² phase vectors are pairwise distinct,
never equal up to sign, and linearly independent (full rank r², confirming
Lemma 2 numerically); every drop-one residual is strictly positive (≈ 2.74, 7.48,
127.33, 82.21 respectively), i.e. the decomposition is not compressible **within
this dictionary subset**. As required, we note explicitly: this does NOT bound
frank_3 from below over the full dictionary.

---

## Task 2.4. Exploratory minimality search for (t,k) = (1,1)  (n = 5, 32 points)

Here F = (−1)^{P}, P(x,y) = y₁y₂ + x·(y₁y₂ + y₃y₄), and deg P = 3 (genuinely
cubic: the monomials x y₁y₂ and x y₃y₄ survive). The r² = 4-term decomposition is
F = ½[(−1)^{y₁y₂} + (−1)^{x+y₁y₂} + (−1)^{y₃y₄} − (−1)^{x+y₃y₄}].

The exploratory search turned out to be conclusive for the classical dictionary,
because the following lemma (found while structuring the search) settles 2- and
3-term impossibility rigorously; the numerics then independently corroborate it.

### A rigorous lower bound over CLASSICAL quadratic phases [PROVED]

**Lemma 3.** Let f : F_2^n → {±1} with f = (−1)^P, deg_{F_2} P ≥ 3. Then f is not
a C-linear combination of 3 or fewer classical quadratic phases. In particular,
for (t,k) = (1,1) the minimal number of classical quadratic phase terms for F is
exactly 4 = r² (upper bound by Lemma 1).

**Proof.** Classical quadratic phases with signs form a group under pointwise
multiplication: (−1)^{Q}(−1)^{Q'} = (−1)^{Q+Q'} with deg(Q+Q') ≤ 2. Note first
that for every quadratic Q, f·(−1)^Q = (−1)^{P+Q} has phase polynomial of degree
≥ 3 (deg(P+Q) = deg P ≥ 3), so f·(−1)^Q is never constant and never equal to
± a classical quadratic phase. This kills 1 term (take Q = 0).

Suppose f = c₁v₁ + c₂v₂ + c₃v₃ with v_i classical quadratic phases and c_i ∈ C.
WLOG all c_i ≠ 0 and no v_i = ±v_j for i ≠ j (else merge terms and use the case
of fewer terms; the 0- and 1-term cases are already excluded). Multiply by v₁
(v₁² = 1) and set G := f v₁, w₂ := v₂v₁, w₃ := v₃v₁. Then

  G = c₁ + c₂w₂ + c₃w₃,   G : F_2^n → {±1},

with w₂, w₃ nonconstant quadratic phases, w₂ ≠ ±w₃, and w₂w₃ = v₂v₃ nonconstant;
moreover G is nonconstant and, crucially, G·(quadratic phase) is never ±1 constant
or a quadratic phase (degree ≥ 3, as above).

Two-term case (c₃ = 0): G − c₁ = c₂w₂ takes the two values c₁ ± c₂, both attained
(w₂ nonconstant), and both must lie in {±1}: c₁ + c₂, c₁ − c₂ ∈ {1,−1} with
c₁+c₂ ≠ c₁−c₂ forces {c₁+c₂, c₁−c₂} = {1,−1}, hence c₁ = 0 — contradiction.

Three-term case. Consider the sign pattern map z ↦ (w₂(z), w₃(z)) ∈ {±1}². At
least 3 of the 4 patterns are attained: if only patterns with fixed first
coordinate occurred, w₂ would be constant; fixed second coordinate: w₃ constant;
only a pattern and its antipode: w₂w₃ constant — all excluded. The value
c₁ + c₂s₂ + c₃s₃ must lie in {±1} for every attained pattern (s₂,s₃), i.e. the
attained patterns map into a 2-element set, so among any 3 attained patterns two
share their value. The four pattern-values are A = c₁+c₂+c₃ [(+,+)],
B = c₁+c₂−c₃ [(+,−)], C = c₁−c₂+c₃ [(−,+)], D = c₁−c₂−c₃ [(−,−)]. Coincidences:
A=B or C=D ⇔ c₃=0; A=C or B=D ⇔ c₂=0; both excluded. The only possible
coincidences are A=D (c₃ = −c₂) or B=C (c₃ = c₂).

Case c₃ = c₂ =: c ≠ 0. Then B = C = c₁ and A = c₁+2c, D = c₁−2c, three distinct
values. Since ≥3 patterns are attained and values lie in a 2-set, exactly 3
patterns are attained and the missing one is (+,+) or (−,−) (missing (+,−) or
(−,+) leaves {A, c₁, D} — 3 distinct values, impossible).
 • Missing (−,−): 1 − w₂ − w₃ + w₂w₃ = (1−w₂)(1−w₃) vanishes on the attained
   patterns except (−,−), where it equals 4; so (1−w₂)(1−w₃) ≡ 0, i.e.
   w₂w₃ = w₂ + w₃ − 1 = (G − c₁)/c − 1. G ∈ {±1} and w₂w₃ ∈ {±1} and G ↦ affine
   image: since G takes both values, w₂w₃ is a nonconstant affine function of G
   with values in {±1}, forcing w₂w₃ = ±G. But w₂w₃ is a quadratic phase and ±G
   is not — contradiction.
 • Missing (+,+): (1+w₂)(1+w₃) ≡ 0 gives w₂w₃ = −1 − (w₂+w₃) = −1 − (G−c₁)/c,
   again w₂w₃ = ±G — contradiction.

Case c₃ = −c₂: symmetric (replace w₃ by −w₃, i.e. flip the constant term of its
phase polynomial), same contradiction w₂w₃ = ±G.

If neither coincidence holds, A,B,C,D are pairwise distinct and ≥3 attained
patterns give ≥3 distinct values in a 2-set — impossible. ∎

Remark (honesty): Lemma 3 uses the ±1-valuedness of classical phases in an
essential way and does **not** apply to the full frank_3 dictionary, whose
nonclassical phases take values in {±1, ±i}. It gives a lower bound of 4 for any
genuinely-cubic ±1 phase — for t = 1 this matches r² = 4, but the bound does not
grow with r, so it is evidence about t = 1 only.

### Numerical searches, classical dictionary [NUM-EXACT]

Script: `explore_classical_t1k1.py`. Dictionary: all 2^{10+5} = 32768
sign-normalized classical quadratic phase vectors on F_2^5 (constant term
absorbed into the coefficient; verified pairwise distinct, and no two are
negatives of each other since all are +1 at z = 0). Output:

```
dictionary: 32768 sign-normalized classical quadratic phase vectors in {+-1}^32
[A] 1-term: #v with |<v,F>| = 32:  0  (max |corr| = 20 of 32)  => NO exact 1-term
[B] 2-term exhaustive over all C(32768,2) = 536854528 pairs:
    min residual^2 = 12.000000   => NO exact 2-term decomposition exists
[C] n=3 analog, exhaustive over all C(64,1)/C(64,2)/C(64,3) subsets:
    min ||F3 - proj||_2 = 1.870829 / 1.414214 / 1.118034
    => no 1-, 2-, or 3-term exact decomposition of (-1)^{z0z1z2}
       over ALL classical quadratic phases on F_2^3: True
[D] OMP: residuals 4.4159 -> 3.4641 -> 2.7386 -> 0.000000
    OMP exact after 4 terms; coefficients [0.5, 0.5, 0.5, -0.5]
[E] Walsh spectrum: |supp(F^)| = 13, values in {-0.25, 0.25, 0.5}
```

Facts established:
 * No exact 1-term and no exact 2-term classical decomposition exists —
   **exhaustive** over all 32768 vectors resp. all ~5.4·10^8 pairs (closed-form
   2-column least-squares residual from exact integer Gram entries; the minimum
   residual² over all pairs is 12, far from 0). Independently implied by Lemma 3.
 * 3-term: exhaustive search at n = 5 (C(32768,3) ≈ 5.9·10^{12} triples) is
   infeasible; instead (i) Lemma 3 excludes it rigorously, and (ii) the minimal
   genuinely-cubic analog F₃ = (−1)^{z₀z₁z₂} on F_2^3 was checked **exhaustively
   over all subsets of size ≤ 3** of its full 64-element classical quadratic
   dictionary: minimum 3-term residual 1.118 > 0. This is an independent
   end-to-end validation of Lemma 3's case analysis on a complete instance.
 * Orthogonal matching pursuit, given the full 32768-atom dictionary and no hints,
   terminates in exactly 4 steps with residual 0 and recovers precisely the
   Lemma-1 decomposition ½[(−1)^{y₁y₂} + (−1)^{x+y₁y₂} + (−1)^{y₃y₄} − (−1)^{x+y₃y₄}].

**Conclusion (classical dictionary, t = 1): the minimum is exactly 4 = r².**
[PROVED by Lemmas 1 and 3; corroborated by NUM-EXACT searches.]

### Numerical searches, FULL nonclassical dictionary [NUM-EXACT for ≤ 2 terms]

Script: `explore_nonclassical_t1k1.py`. Dictionary: all phases e(Q), Q(z) =
Σ_i n_i|z_i|/4 + Σ_{i<j} m_{ij} z_i z_j /2 (mod 1), n_i ∈ Z₄, m_{ij} ∈ Z₂ — the
standard representation of degree-≤2 nonclassical polynomials with values in
(1/4)Z/Z, constants absorbed into coefficients: 4^5·2^{10} = 2^{20} = 1,048,576
distinct μ₄-valued phase vectors.

The 2-term search is **complete**, via the group structure of the dictionary:
F = c₁e(Q₁) + c₂e(Q₂) iff for v₁ = e(Q₁), w = e(Q₂−Q₁) ≠ 1 one has
G := F·conj(v₁) = c₁ + c₂w. Since u ↦ c₁ + c₂u is injective (c₂ ≠ 0), the
level-set partition of w equals that of G and their numbers of distinct values
agree; k = 1 gives a 1-term, and k = 4 forces the 4 distinct points c₁ + c₂μ₄,
a square, to lie inside μ₄, whence c₁ = 0 (centroid), again a 1-term. So given
that no 1-term exists, scanning all 2^{20} candidates v₁ with k(G) ∈ {2,3} and
hash-matching their level-set partitions (canonical 64-bit keys) against all
dictionary rows, then solving the affine system on class representatives, is an
exhaustive 2-term search. Output:

```
nonclassical dictionary: 1048576 = 2^20 phase vectors in mu_4^32 (v(0)=1)
[1-term] #Q with F*conj(e(Q)) constant: 0  => NO exact 1-term
[2-term] dictionary rows w with k(w) in {2,3}: 34689;
         candidates v1 with k(G) in {2,3}: 32832
[2-term] candidates whose level-set partition occurs in the dictionary: 0
[2-term] partition matches examined: 0; exact 2-term decompositions found: 0
   => NO exact 2-term decomposition over the FULL nonclassical dictionary
      (complete search)  =>  frank_3(F) >= 3
[OMP-nc] over all 2^20 nonclassical atoms: exact after 4 terms,
         again the Lemma-1 decomposition (coefficients 0.5, 0.5, 0.5, -0.5)
```

So **frank_3(F) ≥ 3 for (t,k) = (1,1)** — this is a numerically-exhaustive fact
(finite complete search; the only inexact step is complex float arithmetic on
Gaussian integers of size ≤ 4, which is exact in IEEE doubles, and in any case
zero partition matches even occurred). Combined with Lemma 1:
**3 ≤ frank_3(F) ≤ 4 for (t,k) = (1,1)**, with the value 4 attained (and provably
minimal) if one restricts to classical phases.

**3-term nonclassical status.** An exhaustive 3-term search over the 2^{20}-atom
nonclassical dictionary at n = 5 is out of reach (the analogous reduction still
leaves ~2^{40} (v₁,w₂) planes). What we have:
 * [HEURISTIC] OMP over the full nonclassical dictionary needs 4 terms at n = 5;
   no 3-term was found by any heuristic search.
 * [NUM-EXACT] The minimal genuinely-cubic analog F₃ = (−1)^{z₀z₁z₂} on F_2^3
   was searched **completely** over its full 4³·2³ = 512-atom nonclassical
   quadratic dictionary (`explore_nonclassical_n3.py`): no 1-term (max
   |correlation| 6 of 8); no 2-term (direct least squares over all C(512,2) =
   130816 pairs, minimum residual = √2 ≈ 1.4142; an initial closed-form pass had
   a conjugation bug producing a spurious negative residual² — it was discarded
   and replaced by the direct computation); no 3-term (reduction: F₃ = c₁v₁ +
   c₂v₂ + c₃v₃ ⟺ ∃v₁, w₂ with bar(w₃) ∈ span{bar(G), bar(w₂)} in the quotient
   modulo constants; all 512·511 = 261,632 planes tested against all w₃, every
   distance-0 candidate re-verified by least squares: 0 representations with all
   coefficients nonzero; the distance-0 candidates that did occur were exactly
   the degenerate bar(w₃) ∥ bar(w₂) cases, which would be 2-term forms and are
   excluded by the pair search). Since F₃ = ½[1 + (−1)^{z₀} + (−1)^{z₁z₂} −
   (−1)^{z₀+z₁z₂}] gives 4 terms, the nonclassical quadratic-phase rank of F₃
   is **exactly 4**.
For the actual n = 5 function F we therefore do **not** claim frank_3(F) = 4;
the honest statement is frank_3(F) ∈ {3,4}, no smaller-than-r² decomposition was
found by any search, and the closest complete proxy (F₃) sits at exactly 4 even
with nonclassical phases allowed.

---

## Task 2.5. Does the evidence support frank_3(F) = Θ(r²)?

Honest assessment, separated by epistemic status.

Proved:
 * frank_3(F) ≤ r² for all t,k (Lemma 1), by classical phases only.
 * For t = 1: the classical-dictionary rank of F is exactly 4 = r² (Lemma 3).
   More generally any ±1 function with genuinely cubic phase polynomial needs
   ≥ 4 classical quadratic phases — note this constant does not grow with r.

Numerically exact:
 * The construction is exact and incompressible within its own r² phases for
   (1,1), (2,1), (2,2), (3,1).
 * For (1,1): frank_3(F) ≥ 3 over the FULL (nonclassical) dictionary, by
   complete 1- and 2-term searches. No 3-term is known; heuristics found none.
 * The n = 3 cubic analog F₃ has nonclassical quadratic-phase rank exactly 4
   (complete search over its full 512-atom dictionary): nonclassical phases do
   not beat the classical count on the smallest genuinely-cubic instance.

What this does and does not say about Θ(r²):
 * At t = 1 the numbers 4 = r² = 2r = r + 2 coincide, so even the exact classical
   result cannot distinguish growth rates in r; it is consistent with Θ(r²) but
   also with Θ(r). Evidence FOR tightness: every search (exhaustive where
   feasible, heuristic otherwise, classical and nonclassical) reproduced exactly
   the r²-term construction and nothing smaller; the drop-one analysis shows the
   construction is locally rigid. Evidence AGAINST tightness: none found — in
   particular, no 3-term decomposition for (1,1) was found, which would have been
   the important counter-signal (it would remain possible that nonclassical
   phases save a constant factor: the gap 3-vs-4 at t = 1 is open here).
 * No lower-bound method growing with r was established in this work; proving
   frank_3(F) = Ω(r²) (or even ω(1) uniformly in t) over the full nonclassical
   dictionary remains the open problem.

---

## Files

All in `/private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad/`:
 * `verify_decomposition.py` — Tasks 2.1–2.3, exact integer verification, rank,
   drop-one residuals, cases (1,1), (2,1), (2,2), (3,1). All pass.
 * `explore_classical_t1k1.py` — Task 2.4 classical: exhaustive 1-/2-term at
   n = 5, exhaustive ≤3-term at the n = 3 analog, OMP, Walsh spectrum.
 * `explore_nonclassical_t1k1.py` — Task 2.4 nonclassical: complete 1-/2-term
   search over all 2^{20} nonclassical quadratic phases, OMP.
 * `explore_nonclassical_n3.py` — complete ≤3-term search for the n = 3 cubic
   analog over its 512-atom nonclassical dictionary (see appendix).

## Appendix: n = 3 nonclassical search output

```
n=3 nonclassical dictionary: 512 phase vectors in mu_4^8
[1-term] exact matches: 0  (max |corr| = 6.0000 of 8)
[2-term] direct exhaustive over all C(512,2) = 130816 pairs (lstsq):
         min residual = 1.414213562373095  => NO exact 2-term
         (the script's closed-form pass had a conjugation bug and reported a
          spurious negative residual^2; it was superseded by this direct check)
[3-term] exhaustive over all (v1, w2) pairs (512 x 511 = 261632 planes,
         each tested against all w3):
         representations found: 0
         => NO exact 3-term decomposition of (-1)^{z0z1z2} over the full
            nonclassical quadratic dictionary on F_2^3
         (the distance-0 plane memberships that occurred were all degenerate
          bar(w3) || bar(w2) cases = 2-term forms, excluded by the pair search)
```

Conclusion of the appendix: the nonclassical quadratic-phase rank of
(−1)^{z₀z₁z₂} on F_2^3 is exactly 4.
