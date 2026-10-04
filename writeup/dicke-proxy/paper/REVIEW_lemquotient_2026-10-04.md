# Review: lem:quotient and the (3,4) completeness argument (commit f1339ee)

Read-only check of Appendix F, lem:slice, lem:quotient, and the paragraphs
"Item 4, the lower bounds" to the end of the complete-list discussion.
Independent recomputation: `uv run --with numpy --with sympy python`, nice 19,
two threads, 651 s for the full chain (script in the session scratchpad,
`recheck34.py`; dictionaries by Clifford closure, 1,080 and 36,720 states).

1. Rotation and slices: VERIFIED. 2 H_2 H_5 S_5^dagger (g_2 (x) g_3) sliced
   at 0 along qubit 5 is (sqrt2 H_2 g_2) (x) w', and its slice at 0 along
   qubit 2 is (2|0> + |1>) (x) w' with w' = (1-i)|00> + |01> + |10>, both
   exactly. The text's equalities at lines 4096 and 4102 hold only up to
   1/sqrt2 (H is normalized by convention, line 1332); write "proportional
   to" or use sqrt2 H.

2. Rank of phi_2 exactly 4: VERIFIED. All 582,660 pairs of S_3 scanned
   without symmetry: phi_2 is in no span of two states, and no third state
   has residue proportional to phi_2's modulo any pair, so ranks 1, 2, 3
   are excluded (mod p only ever rejects a nonzero minor, so this
   direction needs no bound; zero candidates arose). chi(phi_2) <= 4 by
   the product bound.

3. lem:slice item 4 and circularity: VERIFIED. The hypothesis chi(a) = r is
   met at both slices: chi(phi_1), chi(phi_0) >= 4 follow from
   chi(phi_2) >= 4 by monotonicity, and <= 4 from gamma(3,4) <= 4, the
   product bound. Only the upper bound of gamma(3,4) is used, and the list
   is not used to prove gamma(3,4), so there is no circularity; the phrase
   "= gamma(3,4) = 4" at line 4108 is correct but stronger than needed.

4. lem:quotient: VERIFIED (statement and proof). Hadamard bound
   recomputed: deciding minors are at most 5 x 5 with columns of squared
   norm <= 8 (states) and 20 (phi_2), so norm <= 8^4 x 20 = 81,920 < p;
   the crude entry bound 2 sqrt 2 gives 1.02 x 10^8 < p. The sentence is
   specific to m = 3, r <= 4; say so, since the paragraph reads as a
   general description of the enumeration.

5. Lift counts: VERIFIED. Independent enumeration gives 41,349 (every
   candidate confirmed by an exact Q(i) solve), 11,520, 11,208, and 483
   orbits under S_3 x S_4; the 11,208 term sets coincide with
   `results/chain23_record.json`. File sha256 4931962e... matches the
   README, the internal sha256 ac993d91... recomputes, every record
   decomposition re-solves exactly, and all 44,832 terms pass a
   canonical-form stabilizer test.

Notation (line numbers in main.tex at f1339ee):
- 4094, 4096, 4102: phi_0, phi_1, phi_2 collide with the global
  `\phi_z = |0> + z|1>` (phi_2 would read |0> + 2|1>).
- 3972-3978: S for a set of states, beside the gate S (S_5^dagger at 4094,
  S_5 at 4120) and lem:param's S (support union) in the same appendix.
- 4120-4122: S_5 (gate) and S_3 x S_4 (symmetric groups) in adjacent lines
  with identical typography, near the dictionary \mathcal{S}_3 (4114).
- 4074-4077: a, b are side sizes (g_{a-1} (x) g_{b-1}) and slices
  (|0> (x) a + |1> (x) b) in one paragraph.
- 4027: "visible" used before its definition at 4078.
- 4005 and 4034: two different primes both named p within one proof.
- 3989: W reuses the canonical-matrix letter of Appendix A and sits beside
  \mathcal{W}(m) in the same proof (minor).
