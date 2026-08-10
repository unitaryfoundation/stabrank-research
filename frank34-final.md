# Theorem: frank_3(F_4) = 6

2026-08-09. Supersedes the retracted h4-theorem.md / frank34-theorem.md
(dictionary erratum) and extends frank34-corrected.md (>= 5).

**Statement.** Over the full dictionary of full-support quadratic-phase
functions c i^{d.z}(-1)^{Q(z)} with Q ANY quadratic polynomial over F_2
(linear terms included, 16384 terms at n = 4), the function
F_4(z) = omega_8^{|z|} admits no exact decomposition into 5 terms with
all coefficients nonzero. Hence frank_3(F_4) >= 6.

**Proof.**
1. frank_3(F_3) = 4 (registry, two independent proofs; lower bound
   re-confirmed here over the full 512-term dictionary).
2. CENSUS (machine, exhaustive): all C(512,5) = 2.86e11 five-term
   supports at n = 3 were swept; 282,767 have F_3 in their span
   (machine/census5.c, DFS with incremental Gram-Schmidt). All
   C(512,4) = 2.79e9 four-term supports give 1368 (machine/
   true4census.py). The 5-term list is a numeric SUPERSET of the
   all-nonzero census, which is the safe direction for an exclusion.
3. RESTRICTION: suppose F_4 = sum_{i=1}^5 c_i t_i, all c_i /= 0. Fix a
   coordinate j, set z_j = 0. Each t_i restricts to an n = 3
   dictionary term and the identity becomes a decomposition of F_3
   into at most 5 terms. At most one coincidence can occur: two
   mergers (or a vanishing merged coefficient) would leave at most 3
   terms, contradicting (1). So the restricted multiset is either a
   member of the 5-term census, or a 4-term census member with one
   element doubled. Both cases are in the valid set (288,239
   multisets).
4. SWEEP (machine): anchoring on coordinate 0, 282,767 anchors x 32^5
   lifts, pruned by presence and pair co-occurrence over the valid
   set, and required to satisfy the same condition at coordinates
   1, 2, 3. 85,174 supports survive (machine/excl5.c, 14 shards).
5. EXACT (machine): none of the 85,174 admits a solution with all
   coefficients nonzero. Numeric residual first, exact
   Q(omega_8) linear algebra on anything that passes; nothing passed
   (machine/confirm5.py, 8 shards, 0 numeric-pass, 0 exact).
   Contradiction. QED.

**Controls run before believing the result** (this campaign has already
produced two wrong answers from unchecked assumptions):
- excl5 verifies at startup that sample census entries actually
  decompose F_3 under its own indexing, and aborts otherwise: this
  caught a fatal encoding mismatch that had produced a plausible but
  meaningless earlier run.
- confirm5 verifies that survivor restrictions are census members
  under its own decoder (0 failures in 800 checks).
- POSITIVE CONTROL: given a target constructed to lie in a survivor's
  span, the checker returns residual 0 with all coefficients nonzero,
  so it is capable of saying yes. Against F_4 the same support gives
  residual 1.165, and the minimum residual over 20,000 survivors is
  0.433, far from any tolerance boundary. There are no near-misses.
- Lift/restrict maps unit-tested: 32 distinct lifts per term, each
  restricting back to its source, and the 512 x 32 lifts partition
  the 16384-term dictionary exactly.

**Upper bound (now self-contained).** An explicit 6-term
decomposition of F_4 was found by local search over 6-subsets
(machine/ls6.py) and verified exactly (machine/verify6b.py). Terms as
(d, linear, cross) bit-masks, where bit v of d and of linear is the
coefficient of z_v, and the cross bits index the edges
(0,1),(0,2),(0,3),(1,2),(1,3),(2,3):

    t_1 = (8, 0, 0)        t_2 = (13, 15, 0)
    t_3 = (12, 3, 21)      t_4 = (12, 6, 21)
    t_5 = (8, 5, 38)       t_6 = (13, 15, 38)

with coefficients in Q(sqrt2, i) = Q(omega_8):

    c_1 = (1 + sqrt2)/4 (1 + i)
    c_2 = (1 - sqrt2)/4 + i(sqrt2 - 1)/4
    c_3 = c_4 = -i sqrt2/4
    c_5 = (1 - i)/4        c_6 = (1 + i)/4

Verification is finite and independent of everything above: expand
sum_j c_j t_j(z) in Q(sqrt2, i) and compare with omega_8^{|z|} at each
of the 16 points z. All six coefficients are nonzero, so this is a
genuine 6-term decomposition. (A first verification pass reported two
mismatches; that was sympy failing to reconcile exp(i pi/4) against
radical forms, and re-running entirely in Q(sqrt2, i) gives exact
agreement at all 16 points with 50-digit deviation 0. Recorded because
the failure mode looks alarming and is not.)

Combining with the lower bound proved above:

    frank_3(F_4) = 6,  self-contained, no inherited claims.

This also confirms independently the registry's frank_3(F_n) <= 6^{n/4}
at n = 4, and shows that bound is TIGHT there.

**Ledger.** frank_3(F_1..F_4) = 2, 3, 4, 6, all four now
self-contained here or doubly proved in the registry. The jump from 4 to 6 occurs exactly where the
symmetric-subspace mechanism that pins the earlier values exhausts.

## Addendum (2026-08-09): why the growth starts at n = 4

The permutation-invariant elements of D_n are exactly the eight functions
i^{a|z|} (-1)^{b|z| + c e_2(|z|)}, a,b,c in F_2, since invariance forces d and
the linear part of Q to be constant vectors and the quadratic part to be a
multiple of sum_{a<b} z_a z_b = e_2(|z|). Every one of them depends on |z|
only through |z| mod 4: i^{aw} has period 4, (-1)^{bw} has period 2, and
e_2(w+4) - e_2(w) = 4w + 6 = 0 mod 2. Conversely the four functions i^{mw},
m = 0..3, span all functions of w mod 4 (Vandermonde in the nodes i^w). So the
invariant span is exactly the space of functions of |z| mod 4, of dimension
min(4, n+1) on the weights that occur.

F_n(z) = omega_8^{|z|} has period 8, not 4. For n >= 4 the weights 0 and 4 both
occur and omega_8^0 = 1 != -1 = omega_8^4, so F_n admits NO invariant
decomposition at all. For n <= 3 fewer than one full period occurs, F_n lies in
the invariant span, and an invariant (n+1)-term decomposition exists; it is
minimal because frank_3(F_n) = n+1 there over the full dictionary.

Consequence: frank_3(F_1..F_3) = 2,3,4 is entirely explained by symmetric
linear algebra, and n = 4 is the first bit count where that explanation is
unavailable. The value 6 is the first output of a different mechanism, not a
continuation of n+1. Numerics confirming the ranks: machine/sym.py (invariant
span rank 2,3,4,4,4,4,4,4 for n = 1..8; least invariant decomposition n+1 for
n <= 3, none for n >= 4). Written up as Proposition 4.1 of paper/frank3-note.tex.
