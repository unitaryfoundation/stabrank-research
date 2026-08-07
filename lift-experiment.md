# Lift experiment: first results and an (H4) decision procedure

2026-08-06. Owner-approved experiment executed (machine/lift.py).

## Result: NO LIFT at n = 4 and n = 5

Fixing the dictionary terms i^{d_i.z}(-1)^{q_i(z)} from the minimal
r(n) witnesses (the n = 4 flat and the n = 5 telescope) and solving
A c = b exactly over Q(omega_8) on all 2^n points: both systems are
INCONSISTENT. The minimal mod-2 skeletons do not extend to exact
decompositions of omega_8^{|z|}. The hardness of frank_3 is invisible
mod 2 and lives at the phase level, as the program conjectured.

Caveat: this checks one skeleton per size. Other r(n) families might
lift; the result is evidence plus localization, not a bound.

## The observation that upgrades this to a decision procedure

Every N-term full-support quadratic-phase decomposition of F_n
projects (per the staircase reduction) onto an N-family of the r(n)
system, and its (q, d) data is exactly a family member. The set of
4-families at n = 4 is FINITE and fully enumerable with existing
tooling (kill4 counts them per orbit; ~10^5-10^6 total). Each
candidate lift is a 16 x 4 exact linear solve (~ms). Therefore:

  exhaustively lift-check all 4-families at n = 4
  ==> if none lifts, frank_3(F_4) >= 5, closing (H4).

This would decide the gate of the RELFAC growth engine by machine,
using the staircase enumeration machinery that already exists. TODO
before running: re-derive and verify the projection/necessity
direction of the staircase reduction (that every exact decomposition's
(q, d) data must satisfy the full mod-2 constraint system), then
enumerate and check. The necessity argument is the load-bearing step
and must be written out, not assumed.

## CORRECTION (same day, before any sweep was run)

The necessity claim above is FALSE as stated. Counterexample from
known values: frank3(F_2) = 3, an odd term count, while the r(n)
system forbids odd families outright (the T = empty-set constraint
forces N even). So exact decompositions do NOT project onto raw r(n)
families, and the proposed (H4) sweep over 4-families at n = 4 is NOT
a valid decision procedure in this form.

What survives: (i) the negative lift results at n = 4, 5 stand (they
are direct linear-algebra facts about those fixed dictionaries, and
need no projection lemma); (ii) the registry's unconditional bound
goes through r_der(n), the DERIVED system, which is where the true
projection must land. Reconstructing the r_der reduction from the
registry is now the prerequisite for any lift-based (H4) attack, and
the odd-N counterexample is a sharp constraint on what that reduction
can say. Recorded here so no one (including future sessions) runs the
invalid sweep.
