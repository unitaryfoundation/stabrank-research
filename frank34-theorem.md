**RETRACTED AS STATED (2026-08-08): the dictionary used omitted
linear terms in q and was 2^n times too small. See
ERRATUM-dictionary.md. The statement holds for the small
dictionary only; the lower bound must be redone.**

# Theorem: frank_3(F_4) = 6  (2026-08-07)

**Statement.** The exact full-support quadratic-phase rank of
F_4(z) = omega_8^{|z|} is 6. Combined ledger:

    frank_3(F_1..F_4) = 2, 3, 4, 6.

**Proof.** Lower bound >= 6 (the new content; >= 5 was h4-theorem.md):
suppose F_4 = sum_{i=1}^5 c_i t_i with all c_i != 0. For each
coordinate j, restricting z_j = 0 yields an exact decomposition of
F_3 whose terms are the restrictions. Case analysis: if all five
restrictions are distinct, the support admits an all-nonzero solution
and hence lies in the complete 266-element classification of 5-term
supports of F_3 (n3class5s: 326 consistent supports, exactly 266
with all-nonzero solutions); if two restrictions coincide, their
combined coefficient is nonzero (else a 3-term decomposition of F_3
remains, contradicting frank_3(F_3) = 4), so the four distinct terms
form the unique 4-term support; three-or-more-fold coincidences and
double mergers are impossible for the same reason. The
restriction-compatibility sweep (machine/h4next.py) enumerates ALL
5-term supports at n = 4 whose coordinate-3 restriction matches one
of these cases (266 x 16^5 lifts plus merged patterns) and filters by
the same condition on coordinates 0, 1, 2: exactly 3208 supports
survive. Exact linear algebra over Q(omega_8) shows none of the 3208
admits a solution with all coefficients nonzero. Contradiction.
Upper bound: the explicit 6-term decomposition of F_4 from the
earlier campaign (registry; source of frank_3(F_n) <= 6^{n/4}). QED.

**Significance.**
- Resolves the registry's "most information-dense finite question"
  (previously frank_3(F_4) in [4, 8]).
- The value JUMPS by 2 exactly where the symmetric-subspace mechanism
  exhausts: growth is strictly faster than the n+1 dimension count.
- 6 = 6^{4/4}: the known upper bound frank_3(F_n) <= 6^{n/4} is TIGHT
  at n = 4. The exponential curve 2^{0.6462 n} now has a nontrivial
  exact anchor. If frank_3(F_{4k}) = 6^k held generally, frank_3 is
  exponential; the growth engine's conjectured (4/3)-rate is beaten
  at this step (4 -> 6 is x3/2).
- The proof template (complete classification at n-1, restriction
  case analysis, lift-and-filter sweep, exact confirmation) has now
  closed two consecutive rungs and is the candidate induction for the
  exponential route. Its cost grows with the classification size
  (266 at 5 terms); the binding constraint for the next rung
  (6-term census at n = 3: C(64,6) = 74M supports; then
  frank_3(F_5)) is compute, not ideas.

**Dependency profile.** Hand: restriction case analysis (this file
and h4-theorem.md). Registry: frank_3(F_3) = 4 (two independent
proofs); the 6-term upper witness. Machine (exact, code released):
the 266-classification with all-nonzero soundness, the compatibility
sweep, the 3208 exact solves.

**Independent verification (2026-08-07).** A second implementation
(machine/h4verify.py) with no shared code paths: the 5-term census of
F_3 regenerated from scratch (266 again), anchor on coordinate 0
instead of 3, restrictions computed by polynomial re-expansion, exact
decisions via rank comparison. Verdict: 3208 candidates, zero exact
all-nonzero solutions, frank_3(F_4) = 6. The candidate count matching
across independent anchors is itself a consistency check (the
survivor set is anchor-invariant, as it must be for the set of
genuine restriction-compatible supports).
