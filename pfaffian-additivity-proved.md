# Pfaffian additivity: PROVED for all even n (2026-08-09)

Was Conjecture (open, machine-true at n=6 only). Now Theorem 6.1 of
paper/rn-note.tex, for every even order.

## Statement

Let n be even, u,v symmetric zero-diagonal over F_2 of order n. If
beta_T(u,v) = 0 for every 4-subset T of vertices (beta_T = parity of mixed
perfect matchings of T), then Pf_n(u+v) = Pf_n(u) + Pf_n(v).

## Why the earlier attacks failed, and what worked

Degree <= 2 Nullstellensatz certificates were shown not to exist by exhaustive
linear algebra (23145 x 6990). The proof avoids the polynomial ring entirely.

Translate to the exterior algebra. Put omega = sum_e u_e x_e in Lambda^2 V,
V = F_2^n, x_e = y_a ^ y_b, and let omega^{[k]} be the divided power (the sum
over sets of k pairwise disjoint edges). Then:

  - coefficient of x_S in omega^{[|S|/2]} is Pf(u[S]);
  - (omega+eta)^{[k]} = sum_{i+j=k} omega^{[i]} eta^{[j]}   (Pfaffian sum rule);
  - omega^{[i]} omega^{[j]} = binom(i+j,i) omega^{[i+j]};
  - divided powers are natural in V.

All four come from an integer lift, where omega~^k = k! omega~^{[k]} and
Lambda^{2k}(Z^n) is torsion free.

KEY POINT: the 15 (in general C(n,4)) parity hypotheses are the SINGLE equation
omega ^ eta = 0 in Lambda^4 V, and the conclusion is
sum_{i=1}^{m-1} omega^{[i]} eta^{[m-i]} = 0 in Lambda^n V = F_2, n = 2m.

Both are GL(V)-invariant: Lambda^4(g) is injective and Lambda^n(g) is
multiplication by det g = 1 over F_2. So put omega in symplectic normal form
omega = x_{e_1} + ... + x_{e_k}, e_i = {2i-1,2i}. Reading omega ^ eta = 0 in
that basis gives v_f = 0 for every 2-set f outside {e_i} disjoint from some
e_i, and v_{e_i} = v_{e_j} for all i,j. Four cases:

  k = 0: omega = 0.
  k >= 3: every 2-set is disjoint from some e_i, so eta = c omega; the sum is
          c (2^m - 2) omega^{[m]} = 0. (Note omega^{[i]} eta^{[j]} is NOT
          individually zero here, e.g. omega^{[2]} ^ omega = 3 omega^{[3]};
          only the full sum vanishes.)
  k = 1: support of eta meets e_1, omega^{[i]} = 0 for i >= 2, so the sum is
         omega ^ eta^{[m-1]} and no term survives.
  k = 2: eta and omega both live in Lambda^2 W with dim W = 4, so every term
         lands in Lambda^n W = 0 for n > 4; at n = 4 the sum IS omega ^ eta.

## Verification

machine/pfadd.py samples u uniformly, solves the linear system for the full
space of admissible v, and checks the conclusion:
  n = 6:  5652 admissible pairs, 0 violations
  n = 8:   180 admissible pairs, 0 violations
  n = 10:   24 admissible pairs, 0 violations

## Consequence for the r(n) program

The paper's D_0 reduction generalizes verbatim to all even n, so the
zero-diagonal orbit of the no-4-family question is now settled by hand for
every even n (it had been enumeration at n = 6). At odd n an alternating matrix
of odd order is singular, so C_{[n]} reads 0 = 1. Hence NO zero-diagonal
4-family exists at any n >= 5, with no machine input. The remaining diagonal
patterns for a general "no 4-family for n >= 5" theorem are the
two-dimensional affine ones.
