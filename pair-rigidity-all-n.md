# Pair rigidity extended to all n >= 5 (2026-08-09)

Was: no 4-family with diagonals (0,0,d,d) for ODD n, by a two-page case
analysis over difference graphs. Now: all n >= 5, both parities, in half a page,
using the normal form and the Pfaffian additivity theorem. Paper Theorem 7.5.
The old proof and its figure are removed as superseded.

## Proof

Normalise M_1 = 0 and take d = e_1 by GL_n, so diagonals are 0,0,e_1,e_1. The
family condition is

    1 + Omega_2 + (Omega_3 + Omega_4) ^ (1 + y_1) = y_[n].

P := Omega_3 + Omega_4 has zero constant term and even degree, so P ^ y_1 is
odd degree. Split by parity of degree.

n ODD: even part 1 + Omega_2 + P = 0, odd part P ^ y_1 = y_[n]. Substituting,
sum_{k>=1} omega_2^{[k]} ^ y_1 = y_[n]. The k=1 term has degree 3 < n so it
vanishes alone, forcing (A_2)_{ab} = 0 for a,b != 1, i.e. A_2 is a STAR at
vertex 1. Then no two edges of A_2 are disjoint, so omega_2^{[k]} = 0 for
k >= 2 and the left side is 0, not y_[n].

n EVEN: even part 1 + Omega_2 + P = y_[n], odd part P ^ y_1 = 0. Since
y_[n] ^ y_1 = 0 the same sum is 0, so A_2 is again a star and
Omega_2 = 1 + omega_2, giving P = omega_2 + y_[n]. Comparing degrees:
  deg 2:        A_3 + A_4 = A_2 (a star)
  deg 2k, 4 <= 2k <= n-2:  Pf(A_3[T]) = Pf(A_4[T])
  deg n:        Pf(A_3) + Pf(A_4) = 1
For n >= 6 the middle range includes |T| = 4. A star has no two disjoint edges
so Pf((A_3+A_4)[T]) = 0, hence beta_T(A_3,A_4) = 0 for every 4-subset.
Pfaffian additivity then gives Pf(A_3) + Pf(A_4) = Pf(A_3+A_4) = 0 (a star has
no perfect matching), contradicting the degree-n condition.

## n = 4 is a genuine exception, not a gap

At n=4 the middle range 4 <= 2k <= 2 is EMPTY, so the additivity hypothesis is
never established. And indeed families exist there. machine/pairs.c:

    n=3 FULL sweep,        512 configs:  32 pair-pattern 4-families
    n=4 FULL sweep,     262144 configs: 224
    n=5 FULL sweep, 1073741824 configs:   0
    n=4 structured,        512 configs: 224   (same 224: confirms the derived
                                               structure is necessary at n=4)
    n=5 structured,      16384 configs:   0
    n=6 structured,    1048576 configs:   0
    n=7 structured,  134217728 configs:   0

The n=4 structured sweep recovering exactly the 224 found by the full sweep is
the useful control: it says the derivation (A_2 a star, A_4 = A_3 + A_2) really
is forced, independently of the contradiction that follows from it.

## Where this leaves the no-4-family question

Of the three diagonal orbits (normal-form.md):
  span 0 (zero diagonal): excluded for all n >= 5
  span 1 (pair pattern):  excluded for all n >= 5   <- NEW, was odd n only
  span 2:                 OPEN, and now the ONLY remaining case
So "no 4-family for any n >= 5" is down to a single orbit.
