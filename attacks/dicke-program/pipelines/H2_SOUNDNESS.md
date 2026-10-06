# Stage H2 of the D(7,2) rank-4 exclusion: the cancelling hidden pair

Date: 2026-09-30. Scope: the flag raised in `RANK5_DESIGN.md`, section
2.4, against the certified result chi(D(7,2)) >= 5 (`NOTES.md` 8.11, Note
05b): the hidden matcher of `hidden_match.py` treats an unborn hidden term
as absent and births it at the first processed point where the residual
is nonzero, so two hidden terms that cancel exactly at their common first
point are never born there. The question is whether the six stage H2
items (a full 2-cover of D(4,2) at 000 plus two hidden terms) could hide a
rank-4 decomposition of that form.

Answer. The gap in the written completeness argument is real: Note 05b's
sentence "a hidden term is absent until the first point at which the
residual is nonzero; there it must equal c_j times a dictionary state, or
for two hidden terms lie in the span of two dictionary states" does not
hold when the two hidden contributions cancel at that point, and neither
NOTES 6.3 nor the matcher's code covers that case. The exclusion survives
it: the six items are re-decided here by a search over every hidden pair
whose slices lie in one Pauli orbit, which contains every pair that can
cancel at a common point and makes no reference to birth order, and it
finds nothing (`results/D72_h2_recheck/item_{0..5}.json`, 2 to 4 s per
item on the laptop). For five of the six covers the configuration cannot
even start, since the two visible terms alone never satisfy a slice
equation at a point of weight 1 or 2; for the Pauli-related cover
(1285, 21746) one visible code pair does, and the full search is what
excludes it. Stage H3 is not affected, and the public exclusions do not
use this matcher. The theorem chi(D(7,2)) >= 5 stands; Note 05b needs the
amendment of section 7.

Notation is that of NOTES section 5: points of F_2^3 along the three
sliced qubits are integers with qubit 0 the most significant bit, so e_0 =
4, e_1 = 2, e_2 = 1; the processing order is 4, 2, 6, 1, 5, 3, 7; the slice
target is D(4,2) at 000, W_4 at the three points of weight 1, |0000> at
the three points of weight 2, and 0 at 7. A term's flat is the set of
points at which it is nonzero, an affine flat of F_2^3; a term is visible
when its flat contains 000 and hidden otherwise. The dictionary L_4 has
36,720 four-qubit stabilizer states up to scalar, and the 2^4 Pauli
translates of a state (up to phase) are mutually orthogonal, so they are
an orthogonal basis of C^16; the 36,720 states fall into 2,295 Pauli
orbits of 16.

## 1. The configuration

Let D(7,2) = d_1 V_1 + d_2 V_2 + c_1 s_1 + c_2 s_2 be a rank-4
decomposition with V_1, V_2 visible, their base slices (u_1, u_2) one of
the six full 2-covers of D(4,2), and s_1, s_2 hidden. Write s = c_1 s_1 +
c_2 s_2 and let x be the first point in the processing order at which s_1
or s_2 is nonzero. The matcher, run with the true options of V_1 and V_2,
sees at every point z the residual rhs(z) - d_1 V_1(z) - d_2 V_2(z) =
s(z). The gap configuration is

    x in F_1 and x in F_2,   c_1 s_1(x) + c_2 s_2(x) = 0,

so that s(x) = 0 and the matcher's k = 0 branch (no birth) is the only one
open at x (`_birth2` scans only combos with a nonzero residual, line 521;
`_birth1` canonicalizes the residual, which fails on zero). The
consequences:

1. s_1(x) and s_2(x) are parallel, so both are phased Pauli translates of
   one dictionary state u_a, and by the slice structure lemma every slice
   of s_1 and of s_2 at every point is a phased Pauli translate of u_a:
   both hidden terms live in one Pauli orbit a. Also |c_1| = |c_2|.
2. The two visible terms alone satisfy the slice equation at x: d_1
   V_1(x) + d_2 V_2(x) = rhs(x), with V_i(x) zero or a phased Pauli
   translate of u_i.
3. s is nonzero somewhere after x (s_1 and s_2 are independent, as
   otherwise the decomposition has rank 3), so there is a first point y >
   x with s(y) != 0, and at y the matcher births one or two terms with
   base y. A born term's flat is y plus the span of offsets to later
   points, and the vector the matcher builds for it is zero at every
   point before y (`Term.vector` writes only the base and the codes
   assigned at processed offsets). So from y on the matcher can
   represent the truncations s_i restricted to the points >= y, and
   nothing containing x.

Whether a decomposition of this form is found therefore depends on what
the truncations look like, not on the decomposition itself:

- If both s_1(y) and s_2(y) are nonzero, the pair kernel births both at y
  (non-parallel: coefficients pinned; parallel: the pair (a, a) with a
  free split), the continuation is the truncated pair, the final state
  passes `confirm` (the 7-qubit equation holds, since s vanishes before
  y), and a hit is recorded. The hit is counted whether or not the
  truncated terms are stabilizer states (`confirm` tests the equation,
  the rank, and the span condition, not stabilizerness; `genuine` then
  decides rank 4). So this case cannot have escaped silently: it would
  have put `hit_count >= 1` into the batch record, and the six records
  (batches 411 to 416) have `hit_count 0`.
- If exactly one of them, say s_1(y), is nonzero and s_2 is nonzero at
  some later point, the matcher births s_1's truncation at y and s_2's at
  its own first later point, and again a hit results.
- If s_2 vanishes at every point >= y, then s_2 is supported on points
  before y where it cancels s_1, so F_2 is a proper sub-flat of F_1 and
  s_2 = -(c_1 / c_2) s_1 restricted to F_2. The matcher's k = 1 branch at
  y births s_1's truncation and never births a second term; that state is
  dropped as unborn (line 685) and produces no hit. Its k = 2 branch
  births (a, a) with a free split and continues with two copies of the
  same truncation, which does produce a hit (non-genuine, rank 3 as a
  term set). Whether that branch survives depends on the dense solve on a
  one-parameter family at the later points; on planted instances of
  this shape the matcher reached a 300 s cap without any hit (section
  6). Either way nothing in the records can be read as excluding this
  sub-case by itself: a decision must come from a search that models
  the cancelling birth.

Note 05b's proof and NOTES 6.1 both state the birth rule as if the first
nonzero residual were the first point of each hidden flat. NOTES 6.3
treats the cancelling pair (b, b) at 000, which stage C enumerates as a
block with a free split, and says of the hidden-term version of that
argument only that "the argument does not close in general", about
whether the pair's sum s is nonzero at a weight-1 point. The flag of
RANK5_DESIGN 2.4 is correct, and the sub-case list above is the complete
list of what the matcher does when it fires.

## 2. Necessary condition: the visible pair alone at the first point

Consequence 2 is a condition on the visible pair only, and it can be
tabulated: for each of the three right-hand sides (W_4, |0000>, 0) and
each of the 65 x 65 option pairs (absent, or one of the 4 x 16 phased
Pauli translates of u_1 and of u_2), is rhs - d_1 w_1 - d_2 w_2 = 0? All
entries are Gaussian half-integers, so the float test is exact.

| cover | d_1, d_2 | zero-residual pairs at W_4 | at `|0000>` | at 0 |
|---|---|---|---|---|
| (167, 1285) | -1, 1 | 0 | 0 | 1 (both absent) |
| (167, 21746) | 1, -1 | 0 | 0 | 1 |
| (1285, 21746) | 1/2, -1/2 | 1 | 0 | 1 |
| (3744, 10472) | 1, 1 | 0 | 0 | 1 |
| (3745, 10503) | 1, 1 | 0 | 0 | 1 |
| (3808, 10469) | 1, 1 | 0 | 0 | 1 |

(`tables` in each record.) The first point x of F_1 u F_2 has weight 1
or 2 (a flat missing 000 has a point of weight 1 by Lemma 5.3, and the
point 7 comes last in the order; a pair whose flats are both the point
{7} is two parallel point terms, a dependent pair). So for the five covers
other than (1285, 21746) the two visible terms never satisfy a slice
equation at a point of weight 1 or 2 on their own, every such point needs
a nonzero hidden contribution, and the hidden pair cannot cancel at its
first point: the configuration does not exist, independently of the
search below. For (1285, 21746) exactly one option pair at the weight-1
points leaves a zero residual (the translates of the two even-code
states to the odd code whose signs differ exactly on the weight-1
strings), so a pair cancelling at 4, 2, or 1 is not ruled out by this
table and the full search is needed.

## 3. The re-decision: hidden pairs in one Pauli orbit

`h2_recheck.py`. The class searched is every decomposition d_1 V_1 + d_2
V_2 + c_1 s_1 + c_2 s_2 of D(7,2) with the given 2-cover at 000 and two
hidden terms whose slices all lie in one Pauli orbit a (consequence 1).
It contains every cancelling-pair configuration, and it is decided
without a birth rule.

Stage 1 (visible terms, per-point necessary condition). For each
right-hand side and each option pair (o_1, o_2) the residual R = rhs -
d_1 w_1(o_1) - d_2 w_2(o_2) is expanded in the translate basis of every
orbit: the inner products of R with all 36,720 dictionary states (16 per
orbit, orthogonal), and the number of nonzero coordinates per orbit. A
vector c_1 s_1(z) + c_2 s_2(z) with both slices in orbit a has at most two
nonzero coordinates in that basis, so an option pair is feasible for
orbit a at a point only if that count is at most 2. The visible terms are
then enumerated point by point in the processing order through the
`Term` model of `hidden_match.py` (flats through 000, a phased Pauli
translate at each new basis offset, class products with free signs
inside the span, absence outside; this is the slice structure lemma, the
same model the certified run relies on for every visible term), and
each state carries the set of orbits still feasible at every processed
point, as a 2,295-bit mask intersected at each step. A true decomposition
of the class survives with its orbit in the mask, since each test is a
necessary condition evaluated on the true options.

Stage 2 (exact decision on survivors). For every surviving visible pair
and orbit a, the 7-qubit residual R = D(7,2) - d_1 V_1 - d_2 V_2 is
formed and the pair (s_1, s_2) is enumerated exactly: flats F_1, F_2 among
the 35 affine flats missing 000, with the per-point coordinate count of
R forcing presence (one nonzero coordinate at a point of exactly one
flat, at most two at a common point, none outside); translate classes
read off the coordinates (two orders at a two-coordinate common point,
16 choices at a zero-residual common point); phases at every point a
fourth root of unity with the first fixed to 1; every candidate term
checked to be a stabilizer state by `to_witness.term_from_vector`; and
c_1, c_2 solved over the 128 entries with the residual, the rank, and
nonzero coefficients checked. Any solution is a rank-4 decomposition and
is written to the record.

Result (`results/D72_h2_recheck/item_{0..5}.json`; laptop, one process,
nice 19, 0.8 GB):

| item | cover | states after 4, 2, 6, 1, 5, 3, 7 | survivors | stage 2 | seconds |
|---|---|---|---|---|---|
| 0 | (167, 1285) | 44, 1552, 64, 1280, 248, 176, 0 | 0 | not reached | 1.8 |
| 1 | (167, 21746) | 44, 1552, 64, 1280, 248, 176, 0 | 0 | not reached | 1.7 |
| 2 | (1285, 21746) | 181, 18617, 1026, 54710, 15468, 26936, 0 | 0 | not reached | 3.4 |
| 3 | (3744, 10472) | 48, 2304, 432, 17280, 5088, 3456, 0 | 0 | not reached | 2.3 |
| 4 | (3745, 10503) | 48, 2304, 432, 17280, 5088, 3456, 0 | 0 | not reached | 2.3 |
| 5 | (3808, 10469) | 48, 2304, 432, 17280, 5088, 3456, 0 | 0 | not reached | 2.2 |

No visible pair reaches the end of the order with a feasible orbit: at
the point 7 (target 0) every surviving state has at least one visible
term forced present by its span, and the residual it leaves has more
than two coordinates in every orbit still in the mask. So no decomposition
of the class exists for any of the six covers, and in particular no
cancelling hidden pair. Stage 2 is exercised by the planted controls of
section 6, not by the real items.

Taken with the standing argument for the non-cancelling case (section 1:
distinct first points, or a common first point with nonzero residual,
are born by `_birth1` or the pair kernel and continued by the Term
model, and the six records have no hit and no undecided item), the six
H2 items are decided: no rank-4 decomposition of D(7,2) has exactly two
terms visible at 000.

## 4. Stage H3

One hidden term over a full 3-cover. With the true options of the three
visible terms the residual at the hidden term's first point is c_h s_h(x)
!= 0, so `_birth1` births it there (a one-term lookup, complete up to the
modular hashing that every candidate list in the pipeline shares). A
single hidden term cannot cancel against anything: the visible terms are
enumerated exhaustively, so "cancelling against visible terms at x"
means only that some other visible option combination leaves a zero
residual at x, a different branch that the matcher also explores. The
two-pass matcher used on the Pauli-related and equal-modulus H3 classes
(NOTES 7, 8.7, 8.9) births its hidden term at the first point of its
flat by the same one-term logic. Stage H3 is not affected by the flag.

Stages A, B, and C run the matchers with no hidden term (the hidden
matcher as the B/C fallback has `hidden = 0`), and the cancelling pair
(b, b) at 000 is a stage C block with a free split, not a birth. Not
affected.

## 5. Public pipelines

`hidden_match.py` and `HiddenMatcher` exist only on private-dicke
(`git grep` on `origin/main` finds neither). The public exclusions:

- H^6 rank 5 (`docs/notes/h6_rank5_exclusion.md`): the all-visible slice
  lemma from property P, no hidden term, no birth logic.
- H^5 rank 5 (`docs/notes/h5_rank5_exclusion.md`): stage (beta) has one
  invisible term on a known flat; two invisible terms are excluded by the
  (2, 2) argument of its section 2. One term cannot cancel at birth.
- T^5 rank 5 (`docs/notes/t5_rank5_exclusion.md`, `research/t5_rank5/
  invisible.py`): stage (gamma) has two invisible terms, and its scan2
  carries the case r = 0 explicitly ("a cancelling pair, c_5 = -c_4, v
  unknown") to the next point of the flat, with planted kinds cancel,
  cancel1, samec recovered in its controls.
- N^4 rank 6 (`docs/notes/n4_rank6_exclusion.md`, `research/n4_rank6/
  invisible3.py`): stage (gamma) likewise, scan2 with r = 0 carried to
  the line's second point; its controls found and fixed one defect in
  exactly that branch (the common slice's phase) before the record.
- T^5 rank 4, T^3 rank 7, qutrit N m4 rank 5: no slicing with invisible
  terms or no two-invisible stage.

So the public pipelines that have two hidden terms model the cancelling
birth explicitly, and the private hidden matcher is the one that does
not. Nothing public needs changing on this account.

## 6. Controls

`h2_recheck.py --control` plants decompositions of the cancelling kind on
the covers: random visible terms from the cover, a random orbit state
u_a, two hidden terms with equal slice u_a at their common first point 4
and coefficients c and -c, on the flat shapes line/point ({4, 2} and
{4}), plane/point ({4, 2, 1, 7} and {4}), line/line ({4, 2} and {4, 1}),
and plane/plane (two random terms on {4, 2, 1, 7}). The target is the
planted sum; stage 1 runs on its slices and stage 2 on the planted
visible state and orbit; then `HiddenMatcher.run(cover, 2)` is run on
the same target with a 300 s cap, to record what the matcher does on the
configuration.

| shape (F_1, F_2) | planted orbit survives stage 1 | stage 2 recovers the planted pair | `HiddenMatcher.run`, 300 s cap | seconds (recheck) |
|---|---|---|---|---|
| line/point ({4, 2}, {4}) | yes (one visible state) | yes (34,688 solutions, the planted pair among them) | cap, no hit | 220 |
| plane/point ({4, 2, 1, 7}, {4}) | yes | yes (12 solutions) | cap, no hit | 7 |
| line/line ({4, 2}, {4, 1}) | yes | yes (2,452 solutions) | cap, no hit | 19 |
| plane/plane ({4, 2, 1, 7} twice) | yes | yes (16 solutions) | cap, no hit | 6 |

(`control_planted.json`, cover (167, 1285), seed 7. The solution counts
are the alternative pairs of the same class that also sum to the planted
residual; a planted target of this kind is degenerate, since c(s_1 -
s_2) is also, for instance, c s_1 restricted to F_1 minus F_2 plus
nothing, and stage 2 lists every pair that works.) The orbit search
finds the cancelling configuration in seconds and the hidden matcher
does not: it cannot return the planted pair at all, since no term it
births after x can be nonzero at x, and on these four targets it
produced no hit of any kind before its cap. That is why the re-decision
was needed.

## 7. What to amend

Note 05b, proof of Theorem 1, the sentence on hidden terms: replace by
"A hidden term is absent until the first point at which the residual is
nonzero; there it equals c_j times a dictionary state, or for two hidden
terms lies in the span of two dictionary states, unless the two hidden
contributions cancel at their common first point. In that case both
hidden terms have all their slices in one Pauli orbit, and the six
2-covers were decided separately for every such pair (H2_SOUNDNESS.md),
with no solution." NOTES 6.1 and 8.11 should carry the same one-line
pointer. The rank-5 design's hidden same-support block (RANK5_DESIGN 2.4)
remains necessary at rank 5, where the stage-0 and 2-cover arguments
above are not available; the orbit search of `h2_recheck.py` is the
cheap form of that block when the visible cover is small.

## 8. Files

- `h2_recheck.py`: the orbit tables, stage 1, stage 2, the controls.
- `results/D72_h2_recheck/item_{0..5}.json`: one record per item (cover,
  coefficients, per-point table statistics, state counts, survivors,
  stage 2 statistics, solutions, timings, git commit). File sha256
  (first 16 hex digits): item_0 9f4fecbadd819a9a, item_1
  e990593050eab08c, item_2 4ef554eca27207c3, item_3 523b4cf82b3637ee,
  item_4 648193ad0137431b, item_5 97242ad81a71a3b3.
- `results/D72_h2_recheck/control_planted.json`: the planted controls
  (sha256 c8197b626fdebda8).

## 9. The candidate memo of the hidden matcher (2026-10-03)

A second gap of the hidden matcher, found by the planted controls of the
rank-5 flat matcher (NOTES 8.15): `HiddenMatcher.solve_point_group` keeps
the raw candidate lists of a point group in a memo keyed on the points,
the born terms' option-code lists, and their pinned coefficients mod
65521, but not on the born terms' base states. Option codes are relative
to a term's base state, so two states of one run that differ only in the
states born at an earlier point and happen to have equal pinned
coefficients (two pair births from one residual with coefficients, say,
(1, 1), or a different single birth with coefficient 1 after the same
visible history) shared one candidate list; the exact restriction then
rejected the foreign candidates, so no false hit was possible, but the
true candidates of the second state were never generated, which loses
solutions. The configuration needs two states of one run with equal
old keys and different born states. At H2 this happens within one visible
history (two pair births from one residual). At H3 it happens across
visible histories: two different visible histories give two different
single births, and the old key did not separate them whenever the visible
terms' code lists at the later point do not record the difference (a
visible term present at point 4 and absent at 2 offers only "absent" at
6, whatever its code at 4; one present at both offers a list that depends
only on the product of its two codes). So the defect is live at H3 as
well, and absent only at A, B, and C (no births); the earlier version of
this paragraph confined it to H2, which was wrong (referee report S0328,
section 4.4, who measured 5,220 colliding old keys in 24 H3 items, every
one with identical candidate lists). Fixed in stabrank-research commit
9b74b78 (the key now carries each born term's base state and base point;
`flat_match.py` has the same key). Section 10 records the re-run of the
whole of stage H3 with the fixed matcher.

The six H2 items of the rank-4 run were re-run with the fixed matcher on
Perlmutter (job 59276117, shared queue, `h2_rank4_recheck.py`, records
in `results/D72_rank4_h2_rerun/item_{0..5}.json` with the job log):

| item | cover | point solutions | hits | seconds | content sha256 | file sha256 |
|---|---|---|---|---|---|---|
| 0 | (167, 1285) | 21325, 15820, 0 | 0 | 397 | ffd79e3d508ec998 | 86b3482a3fda64a9 |
| 1 | (167, 21746) | 21325, 15820, 0 | 0 | 399 | e36619cc06b90e49 | 888701c6c6d08a1d |
| 2 | (1285, 21746) | 167833, 443002, 1752 | 0 | 5227 | 300064197074837a | e4b550258dffd002 |
| 3 | (3744, 10472) | 55539, 86928, 0 | 0 | 953 | 1a9a7d3705cb8021 | 202748a23c98adda |
| 4 | (3745, 10503) | 55539, 86928, 0 | 0 | 949 | 36ef0be05cc0876a | 9160648bc5ea540e |
| 5 | (3808, 10469) | 55539, 86928, 0 | 0 | 940 | f019e5788d5d9cde | b242c39b081e11b7 |

No hit on any item (the content hash covers the item, cover, hidden count,
rank, hits, and decomposition count). Together with the orbit search of
section 3 for the cancelling pair, the six H2 items are decided by two
searches that do not share the defect, and the theorem chi(D(7,2)) >= 5
stands.


## 10. Stage H3 under the corrected candidate memo (2026-10-04)

Referee report S0328 (attacks/dicke-program/referees/referee-S0328.md),
items F7 and F2: the 3,319 H3 items that the hidden matcher decided on the
pod were decided with the old memo key, and the 8 (a, a, b) items of its
section 4.3 rest on the two-pass matcher alone. All 3,330 H3 items (the
3,317 independent full 3-covers, the dependent one, and the twelve
(a, a, b) multisets, each with one hidden term) were re-run with the
fixed hidden matcher on Perlmutter (`h3_rank4_rerun.py`, job
sd-d72-h3rerun, one process per item, no cap, no second matcher; records
`results/D72_rank4_h3_rerun/item_K.json` with a content hash over the
item, cover, point-solution counts, hits, and decomposition count). The
pod's H3 records (batches 353 to 410 of `results/D72/`) name no items;
they carry per batch the histogram of point-solution strings over the
batch's items, so the comparison is item by item on the hits (every pod
batch has 0) and as a multiset over all 3,330 items on the point-solution
strings (`h3_rank4_rerun.py compare`).

Results (job 59321103, one node, 73 minutes, 1.2 node-hours; 51,869
CPU-seconds over the items, the longest 4,302 s). Every one of the 3,330
items was decided by the hidden matcher alone: 0 hits, 0 decompositions.
The multiset of point-solution strings over the 3,319 items that the pod
decided with the hidden matcher is identical to the union of the pod's
batch histograms (79 distinct strings, every count equal; no string on
the pod side is unmatched), so on none of these items did the corrected
memo generate a candidate list that changed the solution counts, and the
F7 question is closed by computation. The 11 items the pod decided with
the two-pass matcher alone (the 8 (a, a, b) items of referee section 4.3
and the 3 distinct-cover items it re-decided) are now decided by the
hidden matcher as well (F2):

| item | cover | point solutions | hits | seconds | peak memory |
|---|---|---|---|---|---|
| 3318 | (167, 167, 1285) | 340, 860 | 0 | 568 | 2.3 GB |
| 3319 | (167, 167, 21746) | 340, 860 | 0 | 599 | 2.3 GB |
| 3324 | (3744, 3744, 10472) | 880, 5280 | 0 | 604 | 2.3 GB |
| 3325 | (3744, 10472, 10472) | 3468, 13248 | 0 | 667 | 2.3 GB |
| 3326 | (3745, 3745, 10503) | 880, 5280 | 0 | 618 | 2.3 GB |
| 3327 | (3745, 10503, 10503) | 3468, 13248 | 0 | 638 | 2.3 GB |
| 3328 | (3808, 3808, 10469) | 880, 5280 | 0 | 607 | 2.3 GB |
| 3329 | (3808, 10469, 10469) | 3468, 13248 | 0 | 643 | 2.3 GB |
| (2035, 2040, 3808), (2035, 2042, 3913), (2035, 2060, 2069) | distinct covers | 3190, 25580, 0 and 2754, 24846, 0 (twice) | 0 | | |

The other four (a, a, b) items, which the pod decided with the hidden
matcher, reproduce their pod strings: (167, 1285, 1285) and (167, 21746,
21746) give 5424, 32020, 0 (873 and 929 s), and (1285, 1285, 21746) and
(1285, 21746, 21746) give 4841, 41500, 26 (4,302 and 4,225 s, 3.5 GB;
7,777 s on the pod). The eight items the referee could not re-decide
within 2 GiB need 2.3 GB. No item changed its verdict (0 hits everywhere)
and no item changed its solution counts. Comparison log:
`results/D72_rank4_h3_rerun/compare_2026-10-04.log`; per-item records
with content hashes in the same directory.

Artefacts the referee could not find (F1). The aggregate and certificate
logs of the rank-4 run (`dicke_cert4_D72.log`, `dicke_agg4_D72.log`,
`dicke_chain.log`) were committed to the private-dicke branch of the
public repository on 2026-09-25 (commit 85ef0d1) and not carried into
this repository; they are now in `results/D72_logs/` here. The pod's
full partition (hash 6854a665, 429 batches, 655,139 items) and the
eleven 4-cover census files of the pod run were never committed to any
repository (the partition in `data/` is the partial one of 2026-09-23)
and the pod cpu5c was returned on 2026-10-01: the stage-A item list of
the rank-4 run as it was partitioned is not recoverable. The class-A
cover list itself is reproducible: the 626,041 independent full 4-covers
are the kernel census `census5.py D72 4` (data/census5_D72_4.json, 26 MB,
content sha256 8806253e05101bfd..., regenerated on 2026-10-03 and used by
the rank-5 lists), and a re-partition from it with partition.py gives the
same item set in a new batch geometry (the partition hash includes its
generation time, so 6854a665 cannot be reproduced bit for bit).

## 11. The full re-run with exact decisions (2026-10-04)

Review issue 1 and the audit of Appendix G (writeup/dicke-proxy/paper/
AUDIT_appDG_2026-10-04.md) ask for one re-run that closes F1, F2, and F7
together and whose decisions are exact. The pod run decided items with
three non-exact steps: a floating least-squares filter at tolerance 10^-6
before the exact restriction (justified by a measured margin, not by a
bound), a parallel classification of dictionary states on three random
functionals in the two-hidden pair kernel (a non-parallel state with a
vanishing triple was offered only as a repeated pair), and a complex
affine solve inside `Family.restrict` that could reject a candidate before
the second prime was consulted. hidden_match.py now has an exact mode
(HIDDEN_MATCH_EXACT=1, the default):

- `_exact_filter`: the residual must lie in the span of the birth states
  modulo 2,013,265,921, by vectorized elimination; an exact solution
  satisfies this, so the filter can only remove modular false positives.
- `_birth2`: the reductions of the dictionary modulo the residual are
  canonicalized on all 16 coordinates; parallel classes are exact, and the
  two-functional hash that pairs them can only merge classes.
- `ExactFamily.restrict`: the equations are imposed modulo 65,521 and
  modulo 2,013,265,921 first; the complex part is then computed by least
  squares with the kernel dimension of the modular family, so it can
  neither reject a candidate nor change the dimension; a complex residual
  above the tolerance is only counted (stats "disagreements").
- `ExactFamily.has_zero_coefficient`: deadness modulo 2,013,265,921, exact
  because the family's entries and the elimination's pivots are ratios of
  minors of the slice matrix (at most 64 rows, entries in {0, +-1, +-i},
  at most five columns), of modulus at most 8^5 by Hadamard's inequality,
  so the modular rank is the exact rank and a nonzero entry stays nonzero;
  the complex test is compared and a disagreement is counted. The first
  exact mode raised on a disagreement, which left one item undecided in
  the run of 05:27 UTC: the class-C item (848, 848, 1285, 21746), where
  the modular family pins both copies of 848 to coefficient 0 (the branch
  is the two-term cover, correctly dropped) while the floating family
  carries a least-squares split (e, -e) of the copies; 3,972 branches of
  that item disagree in this way, all on the copies' coefficients, and
  the item decides with 0 hits (289, 18793, 0 point solutions, 54 s on
  the laptop).

Classes B and C run through the same matcher (no slice matcher, whose
coefficient tests are floating), classes A and H3 without the two-pass
matcher, every item under a 36,000 s cover cap. The random functionals
that remain (meet in the middle, the pencil birth, the dense family path,
the hash of canonical rows) generate supersets of the exact solutions and
cannot lose one. Validation on the laptop before the launch: planted
controls with 0 and 1 hidden terms recovered (3 of 3 each), with 2 hidden
terms 1 of 3 recovered and 2 over a 600 s cap (the class the pod also
needed thousands of seconds for); H3 items 5, 3318, and 3322 (the heaviest, 11,880,885 modular
candidates) reproduce the point-solution counts, candidate counts, and 0
hits of section 10, item 3322 in 1,786 s on the laptop against 4,302 s on
Perlmutter under the old mode.

Run: partition data/partition_D72.json (sha256 cb0d3a6a08640ac6; 429
batches, 655,139 items, the pod's counts) over the kernel census
data/census_D72_4_0_355.json (626,041 class-A covers, content hash of the
source census5_D72_4.json 8806253e05101bfd), records results/D72_rerun/,
job sd-d72-rank4rerun on Perlmutter (resubmitted 2026-10-04 19:05 UTC
after the exact mode replaced the job of 17:20 UTC, which had not
started), then aggregate.py with three seeded re-runs.

Results (jobs 59329297, 1 h 34 min, and 59366694 for batch 326 and the
aggregate, 1 h 04 min; 2.64 node-hours; 56.1 CPU-hours over the items).
429 batches, 655,139 items (A 626,041, B 14,109, C 11,653, H3 3,330, H2
6), every item decided by the hidden matcher alone in its exact mode: 0
hits, 0 undecided, 0 refused. The first pass left one item undecided
(batch 326, the deadness disagreement above); batch 326 was re-decided
with the modular test deciding, 197 items, 0 hits. `aggregate.py D72
--results-dir results/D72_rerun --recheck 3 --recheck-seed 20261004`:
AGGREGATE PASSED; the partition's hash and completeness, the census file
hash, the degenerate lists re-enumerated, every record's two hashes,
every undecided list empty; the three seeded re-runs (batches 20, 181,
186) match their stored content hashes (e15f984ad66c8e14,
3677e5af9f02a08b, 39651fc107f87ea8); digest over the 429 content hashes
579889ee22c23b78, over the 429 file hashes ceea982604f849b5. Per-stage
CPU-hours from the aggregate: B 7.1 (1.8 s per item), C 20.3 (6.3 s),
H3 15.2 (16.4 s), H2 2.7 (1,618 s), A the rest. Against the pod run:
the same item set (the pod's 655,139 items by stage), 0 hits there and
here; the pod records name no items, so the comparison is per stage and
on the certificate, not item by item. Records
`results/D72_rerun/batch_*.json` (9.9 MB, committed), logs
`results/D72_rerun_logs/` (the two job logs and both aggregate logs),
partition `data/partition_D72.json` (cb0d3a6a08640ac6), census
`data/census_D72_4_0_355.json`. Together with sections 1 to 8 (the
canceling hidden pairs, decided separately by the orbit search) this is
the certificate of chi(D(7,2)) >= 5 that Appendix G of the paper
describes; items F1, F2, and F7 of referee report S0328 are closed by
it.
