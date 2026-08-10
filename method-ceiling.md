# How far the parity-split method reaches, and its ceiling (2026-08-10)

Answers the question left open by no-4-family.md: does the method that proved
"no 4-family for n >= 5" extend to N = 6, and so decide r(7)? Partially, and
NOT at n = 7. Paper Proposition 7.7.

## The reach, exactly

Normalise M_1 = 0. Let S = support of the normalised diagonals,
s = dim span{d_i} <= N-2. Degree 3 of the family identity, read at a 3-set
{v} u {a,b} with v in S and a,b outside, gives

    sum_{i in I_v} (A_i)_{ab} = 0,     I_v = {i : (d_i)_v = 1},

and degree 2 at {a,b} gives sum_i (A_i)_{ab} = 0. So the vector
((A_2)_{ab},...,(A_N)_{ab}) is in the kernel of [rows of D ; all-ones], and it
is forced to 0 exactly when that matrix has rank N-1. Its rank is s+1
(machine/reachN6.py confirms this for every orbit at N = 4 and N = 6), so:

    edges outside S are killed  <=>  s = N-2  (the MAXIMAL span orbit only).

Then every edge meets an s-set, so no A_i has a matching of more than s edges
and Pf(A_i[T]) = 0 for |T| > 2s. The top coefficient is a sum of
Pf(A_i[[n]\S']) with S' inside S, so |[n]\S'| >= n-s, and everything vanishes
once n - s > 2s. Conclusion: no N-family in the maximal-span orbit when
n > 3(N-2).

    N = 4: the condition s = 2 is exactly the third orbit, the one that needed
           direct treatment; n > 6 here, weaker than the sharper argument used.
    N = 6: picks out ONE of the six orbits, and only for n > 12.

So r(7) is untouched: n = 7 is far below 13, and five of the six orbits are not
reached at all.

## The ceiling (this is the important part)

Suppose the best case: every orbit yields to this mechanism at every N. The
conclusion is still only "no N-family once n > 3(N-2)", i.e.

    r(n) >= n/3 + 2.

A bound of ORDER n is the ceiling, and the known upper bound is 2*ceil(n/2),
also order n. Nothing superlinear can come out of the low-degree layers of the
family identity, so no amount of pushing this method yields a quasi-polynomial
lower bound on r(n). Combined with the fact that r(n) itself appears to be
exactly 2*ceil(n/2), the r(n) route is capped at linear whichever way it is
attacked.

This does not retract anything: Theorem "no 4-family for n >= 5" stands, and
the r(n) paper is stronger for it. It does say the r(n) programme is a
self-contained combinatorics result and not a path to the stabilizer-rank goal.
