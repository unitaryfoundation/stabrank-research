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
