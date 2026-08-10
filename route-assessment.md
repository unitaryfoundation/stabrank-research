# Where the two programme lines can and cannot go (2026-08-10)

Written after the r(n) ceiling result. Both active lines are now known NOT to
reach a superlinear, let alone quasi-polynomial, lower bound on the stabilizer
rank chi(|T>^{tensor n}). Recording this so neither is re-opened for that
purpose.

## Line 1: r(n), the F_2 staircase system

CAPPED AT LINEAR, proved (method-ceiling.md, paper Prop 7.7). Even in the best
case where every diagonal orbit yields to the low-degree parity argument, the
conclusion is r(n) >= n/3 + 2, the same order as the upper bound 2*ceil(n/2).
Independently, all evidence says r(n) = 2*ceil(n/2) exactly, so the quantity
itself is linear and no proof technique can extract more from it.

## Line 2: frank_3, quadratic-phase decompositions of omega_8^{|z|}

LOWER BOUNDS ARE ON THE WRONG SIDE. frank_3 minimises over FULL-SUPPORT
stabilizer states only. Every frank_3 decomposition is a stabilizer
decomposition, so

    chi(|T>^{tensor n})  <=  frank_3(F_n),

and the inequality is STRICT already at n = 2. Exact computation
(machine/chi_vs_frank.py, enumerating all stabilizer states):

    n = 1:  6 stabilizer states,  chi = 2,  frank_3 = 2
    n = 2: 60 stabilizer states,  chi = 2,  frank_3 = 3

So a lower bound on frank_3 says nothing about chi. The frank_3 lower-bound
work (frank_3(F_4) = 6, and the >= direction in particular) is a statement
about how good the full-support ansatz can be, not about stabilizer rank.

What frank_3 IS good for: UPPER bounds transfer. A k-term decomposition of F_m
gives chi <= k^{n/m}. That is why frank_3(F_4) = 6 is worth having (it says
the 6^{n/4} construction cannot be improved at its base case) and why
frank_3(F_5) <= 9 would matter. The direction of value is opposite to what the
goal needs.

## Consequence

The stated goal, a quasi-polynomial lower bound on chi, is a frontier open
problem; the best known unconditional lower bounds are linear. Neither line in
this repo is a path to it. The results produced here (Pfaffian additivity for
all even orders, the normal form, no 4-family for n >= 5, frank_3(F_4) = 6)
stand on their own as combinatorics and as ansatz-quality statements, and the
r(n) paper is the deliverable.

Any future attempt at the goal needs a mechanism that survives outside the
low-degree layers and that bounds chi from below rather than a restricted
ansatz from below. Nothing in the current toolkit does either.
