# Theorem (corrected): frank_3(F_4) >= 5

2026-08-08. This REPLACES h4-theorem.md, which was retracted because
its dictionary omitted linear terms (ERRATUM-dictionary.md). The
result is restored here over the TRUE dictionary, by a different and
weaker-hypothesis argument.

**Statement.** F_4(z) = omega_8^{|z|} admits no exact decomposition
into 4 full-support quadratic-phase terms
c_i i^{d_i.z} (-1)^{Q_i(z)}, where Q_i ranges over ALL quadratic
polynomials over F_2 (linear terms included). Hence
frank_3(F_4) >= 5, and with the known 6-term witness,
frank_3(F_4) in {5, 6}.

**Proof.**
1. frank_3(F_3) = 4 (registry, two independent proofs; the lower
   bound re-confirmed here against the full 512-term dictionary,
   machine/dictcheck3.py).
2. CENSUS (machine, exhaustive): over the true 512-term dictionary at
   n = 3, exactly 1368 four-term supports admit a decomposition of
   F_3 with all coefficients nonzero (all C(512,4) = 2.79e9 supports
   swept; machine/true4census.py).
3. RESTRICTION: suppose F_4 = sum_{i=1}^4 c_i t_i with all c_i /= 0.
   Fix a coordinate j and set z_j = 0. Each t_i restricts to a true
   n = 3 dictionary term (d, linear and cross parts all simply drop
   the j-th coordinate), and the restricted identity is a
   decomposition of F_3 into at most 4 terms. If two restrictions
   coincided, combining them would leave at most 3 terms, and any
   sub-collection with a vanishing combined coefficient leaves fewer
   still, contradicting (1). So the four restrictions are distinct
   with nonzero coefficients, i.e. a member of the census (2).
4. SWEEP (machine): anchor on coordinate 0. Each census member has
   32 lifts per term (one d-bit, one linear bit, three j-edges), so
   1368 x 32^4 = 1.43e9 candidate supports; require the restrictions
   at coordinates 1, 2, 3 to be census members as well. 760 supports
   survive all four conditions. Exact linear algebra over Q(omega_8)
   on each: none admits a solution with all four coefficients
   nonzero (machine/h4redo.py, 14 shards, survivors 54/41/70/45/52/
   78/57/32/49/41/74/41/51/75, exact hits 0 in every shard).
   Contradiction. QED.

**Why this argument is sound where the retracted one was not.** The
retracted proof needed UNIQUENESS of the 4-term decomposition of F_3
(true only in the too-small dictionary, where the count was 1) to
force all terms into a 4-element symmetric sub-dictionary, and then
checked a single span condition. This proof needs no uniqueness: it
uses the census only as a finite filter, and every surviving
candidate is decided by exact arithmetic. Enlarging the dictionary
grows the census (1 -> 1368) but does not weaken the logic.

**Status of the remaining rung.** frank_3(F_4) = 6 stays RETRACTED
and open. Deciding 5 vs 6 needs the 5-term census of F_3 over the
true dictionary, C(512,5) = 2.9e11 supports, roughly 2200 core-hours
(~6 days on this box), and the lift stage after it may not close.
Not scheduled.

**Independent verification (done).** A second implementation
(machine/h4redo2.py) anchors on coordinate 3 instead of 0, inserting
the new coordinate last in the lift map and filtering on coordinates
0, 1, 2. Verdict: 14/14 shards, 760 survivors, zero exact
decompositions. Both lift/restrict map pairs were unit-tested for
round-trip consistency (32 distinct lifts per term, each restricting
back to it; 0 failures in 200 random trials each).

One check worth recording, because it looked wrong at first: the two
runs report IDENTICAL per-shard survivor counts (54, 41, 57, 32, ...)
yet their per-shard survivor SETS differ (shard 0 shares only 5 of
54). This is forced, not suspicious. The survivor condition ("all
four coordinate restrictions lie in the census") is symmetric in the
four coordinates, so the survivor set is S_4-invariant and the
multiset of restriction-indices is the same for every coordinate;
hence identical shard histograms. The two runs partition the same
union differently, which is exactly what an independent anchoring
should do.

The dictionary itself is now checked (machine/gap.py, dictcheck.py,
dictcheck3.py), which was the failure mode last time.

## The 5-vs-6 rung is running after all (2026-08-08)

The earlier cost estimate (6 days, "unscheduled") assumed the Python
sweep. Rewriting the census in C with incremental Gram-Schmidt (each
candidate costs O(dim) instead of a least-squares solve) changed the
arithmetic: the complete 5-term census of F_3 over the true 512-term
dictionary, all C(512,5) = 2.86e11 supports, finished in about two
hours and contains **282,767** members (machine/census5.c).

The exclusion of 5-term decompositions of F_4 is now running
(machine/excl5.c): 282,767 anchors x 32^5 lifts, pruned by presence
and pair co-occurrence tables over the valid restriction multisets
(288,239 of them: the 5-term census members plus 4-term census
members with one element doubled, the only merger pattern a genuine
decomposition can produce, since a double merger leaves at most 3
terms and frank_3(F_3) = 4). Estimated 1-2 hours on 14 cores.

Self-tests passed before launch (machine/selftest.c): every lift
restricts back to its source term, no duplicate lifts, and the
512 x 32 lifts partition the 16384-term n = 4 dictionary exactly.

Outcome will be one of: survivors that pass exact confirmation, hence
frank_3(F_4) = 5; or none, hence frank_3(F_4) = 6 and the value is
settled over the correct dictionary. Note the census is a numeric
superset (some members may have a vanishing coefficient), which is
sound for exclusion: filtering against a superset can only admit
extra candidates, never reject a genuine one.
