# A normal form for r(n) families (2026-08-09)

Follows the exterior-algebra move that proved Pfaffian additivity. Section 7
of paper/rn-note.tex. Verified by machine/congr.py and machine/normalize.py.

## The reformulation

E(M) = sum_T det(M_T) y_T in Lambda(F_2^n). Writing M = A + D_d with A
alternating and d the diagonal,

    E(M) = Omega_A ^ Delta_d,
    Omega_A = sum_k omega^{[k]}  (divided-power exponential of the 2-form),
    Delta_d = prod_{v in supp d} (1 + y_v),

and (M_1..M_N) is an N-family iff  sum_i E(M_i) = y_{[n]}.

The first identity is the involution expansion of the determinant in
characteristic 2 (permutations with a cycle of length >= 3 cancel against
their inverses), grouped by the vertex set the matching covers.

## The symmetry group

N-families are preserved by: permuting the M_i; common diagonal shift
M_i -> M_i + D_c; COMMON ALTERNATING SHIFT M_i -> M_i + A; and SIMULTANEOUS
CONGRUENCE M_i -> h M_i h^T for h in GL_n(F_2).

The alternating shift is one line in this language: Omega_{A+A'} = Omega_A ^
Omega_{A'}, the Omega's are even hence central, so sum_i E(M_i + A) =
Omega_A ^ y_{[n]} = y_{[n]}, since Omega_A has constant term 1 and everything
else in it has positive degree and dies against the top form.

Congruence follows from it: det(hMh^T + D_x) = det(M + h^{-1} D_x h^{-T}), and
over F_2 the diagonal of h^{-1}D_x h^{-T} is h^{-1}x (cross terms appear
twice), so h^{-1}D_x h^{-T} = A_x + D_{h^{-1}x} with A_x alternating.

## Consequences

1. NORMAL FORM: every N-family can be taken to have M_1 = 0. Then d_1 = 0 and
   sum_i d_i = 0, and ALL of GL_n(F_2) still acts (it fixes M_1 = 0), moving
   diagonals linearly, d_i -> h d_i.

2. For N = 4 there are EXACTLY THREE diagonal patterns up to symmetry:
   (0,0,0,0), (0,0,e_1,e_1), (0,e_1,e_2,e_1+e_2).
   Proof: d_1 = 0 and d_4 = d_2 + d_3, so the diagonals form a subspace of
   dimension <= 2, and GL_n is transitive on subspaces of each dimension.
   The ten S_n-orbits of two-dimensional patterns at n = 5 are all congruent.

3. Status of "no 4-family for any n >= 5" is now: pattern 1 closed for all
   n >= 5 (Pfaffian additivity + odd-order parity); pattern 2 closed for odd n
   (pair rigidity), OPEN for even n >= 8; pattern 3 OPEN, but a single orbit.

4. COMPUTATIONAL: a normalised N-family has (N-1) binom(n+1,2) free bits
   instead of N binom(n+1,2), with GL_n still acting. At n = 7 that is 2^28
   before any orbit reduction. This is the lever that could put r(8) in range;
   the earlier "r(8) is out of reach" estimate did not use it.

## Verification

machine/congr.py: found families at n=2,3,4 and applied 400 random congruences
each, 1200/1200 still families; also confirmed diag(hMh^T) = h diag(M).
machine/normalize.py: E(M) = Omega_A ^ Delta_d checked on 900 random symmetric
M at n=3,4,5 with zero mismatches; common alternating shift preserved families
in 400/400 trials; the M_1 -> 0 normalisation verified, and the normalised
diagonals came out as 2-dimensional subspaces exactly as predicted
(n=3: {0,3,1,2}; n=4: {0,2,8,10}).

## Addendum: the diagonal case list is finite and n-independent

Let phi: F_2^N -> F_2^n send e_i to d_i, let E be the even-weight subspace of
F_2^N, and K = ker(phi) ^ E. Then K contains the all-ones vector (N even, and
sum d_i = 0), and K is a COMPLETE invariant of the tuple under common
translation plus GL_n, provided n >= N-2:

  - translation changes phi by z -> (sum_i z_i) c, which vanishes on E, so
    phi|_E and hence K is untouched;
  - phi|_E determines every difference d_i + d_j = phi(e_i + e_j), so it
    determines the tuple up to translation;
  - two maps out of E with the same kernel differ by an isomorphism of their
    images, extendable to GL_n once n >= dim E - dim K <= N-2.

So the diagonal patterns are the subspaces of an (N-1)-dimensional space
containing a fixed nonzero vector, modulo S_N. Counts (machine/diagorbits.py),
INDEPENDENT OF n:

    N = 2:  1 admissible subspace,   1 orbit
    N = 4:  5 admissible subspaces,  3 orbits  (span dims 0, 1, 2)
    N = 6: 67 admissible subspaces,  6 orbits  (span dims 0, 1, 2, 2, 3, 4)

The two span-dimension-2 orbits at N = 6 are genuinely distinct (orbit sizes 15
and 20). Compare the old campaign figure of 86 diagonal orbits for n=5, N=6,
which was under a smaller group.

## CORRECTION to the first draft of this note

The first version said the 2^{binom(n+1,2)} saving "could put r(8) in range"
and was "the difference between the 4-family sweep as it was run and a sweep
that fits on one machine". That was not supported and is withdrawn. Honest
accounting for the case that would actually settle r(7), namely excluding
6-families at n = 7: after normalising M_1 = 0 there are still 5 x 21 = 105
edge bits, against a stabiliser of order at most |GL_7(F_2)| < 2^48, so roughly
2^57 configurations before the constraint reductions do anything. Brute force
is not close. What the normal form genuinely buys is (a) one whole matrix
removed from every search, and (b) a case list of 3 (N=4) or 6 (N=6) diagonal
patterns that does not grow with n, which is what matters for proving
statements for ALL n rather than for one n.
