# Spanning sets of Sym_m beyond m = 13

Date: 2026-10-01. Laptop only (one nice-19 process at a time). Python from the
`stabrank` virtual environment (numpy 2.4.4, scipy 1.17.1, mpmath). Every
claimed set was checked by `../spanning_vetting/verify_independent.py`
(exact stabilizer test and exact rational spanning test on all 2^m
coordinates); the verdict column below is that verifier's.

## Result

A five-qubit block splits into three Clifford images of one qubit (Note 2e,
`notes/series/02e_spanning_beyond_13.tex`), giving

    S(5a + q) <= 3^a S(a + q)      for all a, q >= 0,

hence S(16) <= 135, S(17) <= 162, S(18) <= 216, S(19) <= 324, S(20) <= 405,
S(22) <= 648, S(25) <= 1458, S(30) <= 5832, and in the limit

    c_sym <= log2(3)/4 = 0.39624...,   rho >= -log2(3^(1/4) - 1) = 1.66167...

against 0.44268 and 1.47742 from S(13) <= 54. The finite ratio first drops
below log2(54)/13 at m = 16 (135, ratio 0.44230) and is 0.43083 at m = 18.

## Table: best set per m

| m | profile | r | log2(r)/m | how found | verified | verifier time |
|---|---|---|---|---|---|---|
| 13 | (5,5,3) | 54 | 0.44268 | search.py, 1.3 s (reproduction of Note 2c) | yes | 0.4 s |
| 10 | (5,5) | 27 | 0.47549 | search.py, 2 min real and 2 min complex, 65k rounds; the (5,3,2) profile gives 24 | grid filter only | |
| 15 | (5,5,5) | 108 | 0.45033 | search.py, 12 min, 5915 rounds, no set below 108 (= 27 S(3), the template value) | yes | 3.6 s |
| 16 | (5,5,5,1) | 135 | 0.44230 | lift.py from a 5-set for Sym_4 | yes | 14 s |
| 17 | (5,5,5,2) | 162 | 0.43176 | lift.py from a 6-set for Sym_5 | yes | 40 s |
| 18 | (5,5,5,3) | 216 | 0.43083 | lift.py from an 8-set for Sym_6 | yes | 101 s |
| 19 | (5,5,5,4) | 324 | 0.43894 | lift.py from a 12-set for Sym_7 (profile (1,1,1,4)) | yes | 352 s |
| 20 | (5,5,5,5) | 405 | 0.43309 | lift.py from the 5-set for Sym_4 with a = 4 | yes | 844 s |

Targets from the brief: m = 15 needed r <= 99 (not reached: 108 is the exact
template value, see below), m = 16 needed 135 (reached exactly), m = 17
needed 184 (162), m = 18 needed 250 (216), m = 19 needed 340 (324), m = 20
needed 463 (405).

Files: `candidates/candidate_m{m}_r{r}_lift.json` (m = 16..20) and
`candidates/candidate_m15_r108_real.json`, `candidates/candidate_m13_r54_real.json`,
in the certificate JSON format of `../spanning_certificates/` (fields `n`,
`profile`, `terms`), so `verify_independent.py` reads them directly.
The verifier transcripts are `logs/chain2.out` (m = 8, 12, 16, 17 lifts) and `logs/chain3.out` (m = 15, 18, 19, 20).

## Why the block template gives exactly these numbers

Write a block profile as (5^a, Q) with Q the blocks of size at most 4 and
T(P) for the least number of P-block-symmetric stabilizer states spanning
Sym_m. Then

    T(5^a, Q) = 3^a T(1^a, Q),

where (1^a, Q) has a single qubits in place of the five-blocks and T(1^a, Q)
is the least number of stabilizer states on a + |Q| qubits, symmetric on the
blocks of Q, spanning Sym_{a+|Q|}. Upper bound: the lift of Note 2e. Lower
bound: Sym_5 = im(Omega_1) + im(Omega_2) + im(Omega_3) is a direct sum of three
two-dimensional spaces (even/odd parity indicators; the same with the sign
(-1)^C(w,2); the two endpoint masses), and every block-symmetric stabilizer
state lies in a single summand on each five-block (the pair is fixed by the
support type, the quadratic coefficient, and the parity of the linear
coefficient on the block, all independent of the other blocks). So a spanning
set is a disjoint union of 3^a sectors, and each sector has to span a copy of
Sym_{a+|Q|} on its own. The dictionary enumeration confirms the structure: the
(5,5,3) dictionary has 29160 = 27 x 1080 rays, 1080 being the number of
three-qubit stabilizer states; (5,5) has 540 = 9 x 60.

Every certified size of Notes 2b-2d is an instance:

| profile | formula | value |
|---|---|---|
| (5,2) | 3 S(3) | 12 |
| (5,3) | 3 S(4) | 15 |
| (5,4) | 3 S(5) | 18 |
| (5,3,2) | 3 T(1,3,2) = 3 S(6) | 24 |
| (5,5) | 9 S(2) | 27 (this note; worse than (5,3,2)) |
| (5,5,1) | 9 S(3) | 36 |
| (5,5,2) | 9 S(4) | 45 |
| (5,5,3) | 9 S(5) | 54 |
| (5,5,4) | 9 T(1,1,4) | 81 (so T(1,1,4) = 9 if 81 is optimal) |
| (5,5,5) | 27 S(3) | 108 |
| (5,5,5,1) | 27 S(4) | 135 |
| (5,5,5,2) | 27 S(5) | 162 |
| (5,5,5,3) | 27 T(1,1,1,3) = 27 S(6) | 216 |
| (5,5,5,4) | 27 T(1,1,1,4) <= 27 S(7)-type bound | 324 |
| (5,5,5,5) | 81 S(4) | 405 |

Consequences for the brief's question "why can the template not beat
0.4427": it can, but only through the factor 3 per five-block, and the
template's finite values are completely determined by the small values
S(n), n = a + q. In particular:

* m = 15. Every profile with blocks <= 5 is (5^a, Q) with a <= 3. a = 3 gives
  27 S(3) = 108; a = 2 gives 9 T(1,1,Q) with |Q| = 5, at least 9 S(7) >= 72 and
  equal to 9 x 12 = 108 with the best known S(7)-type sets ((5,5,3,2) and
  (5,5,4,1) are both 108); a = 1 gives 3 T(1,Q) with |Q| = 10, at least
  3 S(11) and realized as 3 x 36 = 108 by (5,5,5,1)'s sector structure
  again. Reaching 99 at m = 15 needs a 7-qubit spanning set of size 11 with
  a 2-block or 4-block symmetry, or an 11-qubit set of size 33, i.e. an
  improvement of S(7) <= 12 or S(11) <= 36 in a restricted template. An
  eight-minute search over the (1,1,1,4) dictionary (110160 rays, all
  stabilizer states on three qubits plus a symmetric four-block) found 12
  and not 11.
* Blocks of size >= 6 never occur in a spanning profile: a block-symmetric
  stabilizer state restricted to a block of size b is one of the eighteen
  symmetric stabilizer states of Note 4, which span a space of dimension
  min(b + 1, 6), so for b >= 6 the span of all block-symmetric states misses
  Sym_m. This is the proof that six-blocks do not help (the question in the
  brief).
* Blocks of size 4 split as Sym_4 = im Omega_1 + im Omega_2 + im Omega_3 with
  a one-dimensional overlap (P0 + P4 = (e_1 + e_2)/2), which gives
  T(4^a, Q) <= sum_n C(a,n) 2^(a-n) T(1^(a-n), Q) and a fixed-point exponent
  0.480 per qubit; blocks of size 3 and 2 are worse. The five-block is the
  only block with an exact three-way splitting, which is why all good
  profiles consist of fives plus one small residual block.

Asymptotically S(4a + n) <= 3^a S(n) gives (a log2 3 + log2 S(n)) / (4a + n)
-> log2(3)/4 from above, for every fixed n: the template's exponent is exactly
log2(3)/4 = 0.39624 and no finite m attains it. The number coincides with the
magic-state record 0.3963 quoted in Note 2 (Qassim, Pashayan, and Gosset);
whether that construction is the same mechanism was not checked here.

## Searches that are outside the lift

* Symmetric stabilizer states alone (Note 4) span only V_m of dimension 6,
  so no spanning set for m >= 6 can consist of them; the block template
  already contains them as the a = 0 sector.
* "Products with shared blocks": the mechanism by which (5,5,3) gets 54
  instead of 6 x 6 x 4 = 144 is precisely the sector decomposition above
  (each five-block costs 3, not 6), and its generalization is the lift.

## Small-profile sweep (search.py, 15 s per profile, seed 1, real dictionary)

Indicative only: 15 s per profile is enough for dictionaries of a few thousand rays and far too short for the four-block ones (tens of rounds). Every value is consistent with the sector formula where it applies.

| m | profile | dictionary (real rays) | best r | rounds |
|---|---|---|---|---|
| 8 | (5,3) | 216 | 15 | 12142 |
| 8 | (5,2,1) | 1944 | 15 | 6879 |
| 8 | (5,1,1,1) | 12960 | 15 | 1385 |
| 8 | (4,4) | 216 | 16 | 12473 |
| 8 | (4,3,1) | 2160 | 15 | 6372 |
| 8 | (4,2,2) | 5292 | 16 | 2728 |
| 8 | (4,2,1,1) | 36720 | 16 | 292 |
| 8 | (3,3,2) | 5832 | 15 | 2565 |
| 8 | (3,3,1,1) | 38880 | 15 | 244 |
| 8 | (3,2,2,1) | 104328 | 15 | 73 |
| 8 | (2,2,2,2) | 282609 | 18 | 20 |
| 9 | (5,4) | 216 | 18 | 9792 |
| 9 | (5,3,1) | 2160 | 18 | 5121 |
| 9 | (5,2,2) | 5292 | 18 | 2545 |
| 9 | (5,2,1,1) | 36720 | 18 | 260 |
| 9 | (4,4,1) | 2160 | 18 | 5029 |
| 9 | (4,3,2) | 5832 | 18 | 2209 |
| 9 | (4,3,1,1) | 38880 | 18 | 222 |
| 9 | (4,2,2,1) | 104328 | 23 | 60 |
| 9 | (3,3,3) | 6480 | 22 | 1667 |
| 9 | (3,3,2,1) | 110160 | 22 | 60 |
| 9 | (3,2,2,2) | 297108 | 26 | 23 |
| 10 | (5,5) | 216 | 27 | 5925 |
| 10 | (5,4,1) | 2160 | 27 | 3392 |
| 10 | (5,3,2) | 5832 | 24 | 1814 |
| 10 | (5,3,1,1) | 38880 | 24 | 202 |
| 10 | (5,2,2,1) | 104328 | 26 | 57 |
| 10 | (4,4,2) | 5832 | 31 | 1566 |
| 10 | (4,4,1,1) | 38880 | 31 | 203 |
| 10 | (4,3,3) | 6480 | 26 | 1363 |
| 10 | (4,3,2,1) | 110160 | 32 | 58 |
| 10 | (4,2,2,2) | 297108 | 34 | 13 |
| 10 | (3,3,3,1) | 116640 | 28 | 44 |
| 10 | (3,3,2,2) | 312984 | 31 | 19 |

## Scripts

* `block_atoms.py`: complete dictionary of block-symmetric stabilizer states
  for a profile (modes, affine parity conditions, Z_4 phases), enumerated
  through the F_2 column space of the phase features; sizes agree with the
  dictionaries of `../spanning_certificates/` (29160 complex rays for
  (5,5,3)).
* `search.py`: SOMP plus ruin-and-recreate local search with an exact
  modular rank filter (prime 10^9 + 7, with i -> sqrt(-1) for complex
  dictionaries) before any candidate is written.
* `lift.py`: the sector lift of a (1^a, Q) spanning set to (5^a, Q), with the
  Pauli bookkeeping in the certificate term format, followed by the exact
  grid filter.
* `milp_probe.py`: HiGHS MILP formulation for small dictionaries (not needed
  in the end; kept for reference).
* `sweep.py`, `verify_all.py`, `exponent_constants.py`: profile sweep,
  batch verification, and the constants of Note 2e.

Logs are in `logs/`.
