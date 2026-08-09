# Theorem: frank_3(F_4) >= 6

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

**The exact value.** The registry records an upper bound
frank_3(F_4) <= 6 (source of frank_3(F_n) <= 6^{n/4}), which combined
with the above gives frank_3(F_4) = 6. I have NOT re-derived that
upper bound and do not have its witness in hand; it is inherited.
Independently verifiable here is only frank_3(F_4) <= 8, from
F_4(z) = F_3(z')omega_8^{z_4}, decomposing omega_8^{z_4} into 2 terms
(frank_3(F_1) = 2) and F_3 into 4. So:

    proved here:            frank_3(F_4) >= 6
    with inherited bound:   frank_3(F_4) = 6
    fully self-contained:   frank_3(F_4) in {6, 7, 8}

Anyone quoting the exact value should also verify the 6-term witness.

**Ledger.** frank_3(F_1..F_4) = 2, 3, 4, 6 (last entry modulo the
inherited upper bound). The jump from 4 to 6 occurs exactly where the
symmetric-subspace mechanism that pins the earlier values exhausts.
