# ERRATUM: the frank_3 dictionary I used was incomplete

2026-08-08, found by self-check before any of this was circulated.

## The error

All my frank_3 computations (2026-08-07) used the dictionary

    t(z) = i^{d.z} (-1)^{q(z)},  d in F_2^n,
    q = sum_{a<b} q_ab z_a z_b      <-- CROSS TERMS ONLY

Over F_2 one has z^2 = z, so a general quadratic polynomial also has
LINEAR terms, and (-1)^{l(z)} is a legitimate full-support stabilizer
amplitude function (e.g. (-1)^{z_1}, the state |0> - |1> on qubit 1).
Machine check (machine/gap.py): (-1)^{z_1} is NOT in the dictionary I
used. The true dictionary is 2^n times larger:

    n = 3:   64 used   vs  512 true
    n = 4: 1024 used   vs 16384 true

(The carry identity i^s = i^{s mod 2}(-1)^{e_2(z)}, verified in the
same script, shows the two parametrizations agree once linear terms
are allowed; my omission was the linear terms, not the Z_4 range.)

## What is invalidated

Lower bounds only. Every exclusion I proved ruled out decompositions
drawn from the SMALL dictionary and says nothing about the missing
terms. Specifically RETRACTED as stated:

- h4-theorem.md: "frank_3(F_4) >= 5"
- frank34-theorem.md: "frank_3(F_4) = 6"
- the 266-classification of 5-term decompositions of F_3, the
  46,058-element 6-term census, and the F_4 stage-2 census (stopped
  mid-run) are all classifications WITHIN the small dictionary.

They remain valid as statements about the small dictionary, i.e. for
the quantity frank_3^{cross}(F_n). That is not the quantity the
program cares about.

## What survives untouched

- All UPPER bounds: a witness in the small dictionary is a witness in
  the true one. frank_3(F_4) <= 6 stands.
- frank_3(F_1..F_3) = 2, 3, 4: these come from the registry's own
  proofs, not from my dictionary. Independently re-confirmed here
  against the TRUE dictionary: no 2-term decomposition of F_2 among
  all 32 true terms, and no 3-term decomposition of F_3 among all 512
  true terms (machine/dictcheck.py, machine/dictcheck3.py).
- The lift experiment's negative results (n = 4, 5 skeletons do not
  lift) are unaffected in direction: they tested specific fixed
  supports, and enlarging the dictionary cannot make a fixed
  inconsistent system consistent.
- Everything in the r(n) staircase program: that is a mod-2
  determinantal system with its own definition, independent of this
  dictionary.

## Redo plan (feasible)

The correct computation is within reach because the anchor census is
small:
1. 4-term census of F_3 over the true 512-term dictionary:
   C(512,4) = 2.79e9 numeric solves, ~22 core-hours, ~2 h on the box.
2. Restriction argument for frank_3(F_4) >= 5: each true n = 4 term
   restricts to a true n = 3 term with 16384/512 = 32 lifts per term,
   so 32^5 = 3.4e7 lifts per anchor: feasible if the census is small.
3. Then the >= 6 rung by the same route with the 5-term census.

Lesson recorded: I reconstructed the dictionary from a one-line
summary ("quadratic phases i^{d.z}(-1)^{q(z)}") without checking that
my parametrization of q was complete. The check that caught it -- ask
whether a specific obviously-legitimate object is in my search space
-- should have run before the first sweep, not after two theorems.

## How material the error was (measured 2026-08-08)

Partial results of the corrected census (121 of the eventual count):

- 120 of 121 four-term decompositions of F_3 USE a linear term, i.e.
  exactly the terms my dictionary omitted. The restricted dictionary
  found precisely the one decomposition that avoids them, and I read
  that artifact as a uniqueness theorem.
- Those 121 fall into 52 distinct S_3 orbits with 16 distinct
  d-multisets, versus a single orbit before.

Consequence for the retracted proof: its engine was the UNIQUENESS of
the 4-term decomposition of F_3, which forced every restriction of a
hypothetical 5-term F_4 decomposition into the symmetric
sub-dictionary. With ~50+ orbits the forcing step has no content, so
the argument is not merely unproved but structurally dead in that
form.

## Revised outlook

frank_3(F_4) >= 5 (true dictionary) is DECIDABLE with the same
machinery and modest compute: anchors = the corrected 4-term census
(a few hundred), lifts per term = 16384/512 = 32, so 32^4 = 1.05e6
per anchor, ~1e9 filtered lifts total. That runs in hours and settles
the rung honestly.

frank_3(F_4) >= 6 is much harder now: it needs the 5-term census of
F_3 over the true dictionary, C(512,5) = 2.9e11 supports ~ 2200
core-hours ~ 6 days on the box, and the anchor count will be large
enough that the lift stage may not close. Treat >= 6 as open and
unscheduled rather than pending.

Neither result should be quoted anywhere until the corrected sweep
returns. frank_3(F_4) <= 6 remains the only F_4 statement in hand.

## Corrected census complete (2026-08-08)

The 4-term census of F_3 over the TRUE 512-term dictionary:
**1368 decompositions** (machine/true4census.py; exhaustive over all
C(512,4) = 2.79e9 supports). The restricted dictionary found 1. That
ratio is the size of the error.

The corrected frank_3(F_4) >= 5 rung is now running with a valid
argument: restricting a 4-term decomposition of F_4 at any coordinate
gives a decomposition of F_3 with at most 4 terms; a merger would
give at most 3, impossible since frank_3(F_3) = 4; so the four
restrictions are distinct and form one of the 1368 census members.
Anchor on coordinate 0 (1368 anchors x 32^4 = 1.4e9 lifts), filter by
coordinates 1, 2, 3, exact-solve survivors (machine/h4redo.py).
Outcome is genuinely open: it decides frank_3(F_4) = 4 versus >= 5.

## Second bug, caught by validation before it became a claim (2026-08-09)

The first run of the 5-term exclusion (machine/excl5.c) reported
32,640 compatibility survivors and zero exact decompositions, which
would have read as frank_3(F_4) = 6. That run is VOID.

Cause: three different index encodings for the n = 3 dictionary were
in play. The Python census generators index terms as
d*64 + l*8 + c (diagonal in the high field); excl5.c used
d | (l<<3) | (c<<6) (cross-terms in the high field). Those are not
related by any symmetry, so the restriction filter was comparing
incompatible indices and the "zero survivors" conclusion carried no
information. (Two of the encodings, big- versus little-endian bit
order within each field, ARE related by the coordinate swap
z_0 <-> z_2 and are therefore harmless, since F_3 is symmetric; only
the field-order swap is fatal. This is why a naive spot check of
census members passed and a sharper one was needed.)

Detection: evaluating a census member with the consumer's own
decoder gave residual 1.54 instead of 0. excl5.c now performs that
check itself at startup over 50 census entries and aborts on any
failure; the corrected run reports "50 checked, 0 FAILED" before
sweeping.

Standing rule added: any program that consumes an index file
produced by another program must, at startup, re-derive a known
property of a sample of those indices (here: that a census member
actually decomposes the target) and abort on mismatch. Cross-program
index conventions are the second failure of this campaign; both were
found by asking what the data should satisfy, not by reading code.
