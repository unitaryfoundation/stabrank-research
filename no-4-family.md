# THEOREM: no 4-family for any n >= 5, hence r(n) >= 6 (2026-08-10)

This was the campaign's standing open target (paper Question 8.2 as of
yesterday). Previously known only at n = 5 (hand proof), n = 6, n = 7 (exhaustive
machine search). Now a theorem for all n, no machine input. Paper Theorem 7.6.

## Proof of the last orbit (span 2)

By the normal form the diagonal pattern is one of three; span 0 and span 1 were
closed earlier today. For span 2 normalise M_1 = 0, diagonals 0, e_1, e_2,
e_1+e_2. The family condition is

  1 + Omega_2 (1+y_1) + Omega_3 (1+y_2) + Omega_4 (1+y_1)(1+y_2) = y_[n].

Put U = Omega_2 + Omega_4, V = Omega_3 + Omega_4 (even, zero constant term) and
split by parity of degree:

  even:  1 + U + V + Omega_4 ^ (1 + y_1 y_2) = delta y_[n]
  odd:   U ^ y_1 + V ^ y_2 = (1+delta) y_[n]          (delta = [n even])

Degree 2 of the even equation:   A_2 + A_3 + A_4 = E_12  (the single edge {1,2}).
Degree 3 of the odd equation: reading the coefficient at T = {1} u e with
e inside [n]\{1,2} gives (A_2+A_4)_e = 0, and at T = {2} u e gives
(A_3+A_4)_e = 0; adding and using the degree-2 relation gives (A_4)_e = 0, hence
also (A_2)_e = (A_3)_e = 0. So EVERY EDGE OF EVERY A_i MEETS {1,2}.

That is the whole content. Three pairwise disjoint edges would need three
distinct vertices in a 2-element set, so no A_i has a matching of size 3 and
Pf(A_i[S]) = 0 for |S| >= 6. Reading the coefficient of y_[n]:

  n odd:  the odd equation needs Pf(A_i[[n]\{1}]) type terms, but deleting
          vertex 1 leaves a STAR at 2, no perfect matching on n-1 >= 4 vertices.
  n even: the even equation needs Pf(A_2)+Pf(A_3)+Pf(A_4) (all 0 since n >= 6)
          plus Pf(A_4[[n]\{1,2}]) (0 since A_4 has no edge there, n-2 >= 4).

Either way the top coefficient is 0 where 1 is required.

n = 4 escapes at the last step only, and correctly so: 96 such families exist.

## Verification (machine/span2.c)

  n=4 FULL   (262144 configs):  96 span-2 4-families, 0 violating the derived
                                structure  <- the control that matters: the
                                derivation is FORCED, not assumed
  n=5 FULL  (2^30 configs):      0
  n=4 structured (1024):        96   (recovers the full-sweep count exactly)
  n=5,6,7,8 structured:          0

## What it changes

- r(5) = r(6) = 6 become theorems with no machine input (with the appendix
  witnesses for the upper bounds).
- r(7) >= 6.
- Theorem R5 and the n=6, n=7 computational 4-family exclusions are subsumed.
- The first undecided value is r(7): needs 6-family exclusion at n = 7. The
  parity split does not obviously reach N = 6, where the diagonal case list has
  six entries and the double-star conclusion does not follow from the low-degree
  layers alone.
