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

## CORRECTION 2026-08-12 (deep literature sweep, adversarially verified)

Two things above were wrong or overstated. Fixing them here rather than editing
in place, so the error is visible.

1. "Best known unconditional lower bounds on chi are linear" is WRONG, and was
   a generation out of date. The best known bound is Omega(n^2/polylog n), for
   the EXACT rank as well as the approximate one: Mehraban-Tahmasbi (STOC 2024,
   arXiv:2305.10277) Theorem 3.1 gives chi_delta(|T>^{tensor m}) =
   Omega((1-delta^2)^2 m^2/polylog m) for every 0 < delta < 1, and since
   chi = chi_0 >= chi_delta the exact rank inherits it. The linear bounds
   (Peleg-Shpilka-Volk, Labib, Lovitz-Steffan, all 2022) are the previous
   generation. Upper bounds: 2^{0.3963 n} exact (Qassim-Pashayan-Gosset,
   log_2(3)/4, unbeaten as of 2026) and 2^{0.23 n} for constant-delta
   approximate. The live gap is QUADRATIC vs EXPONENTIAL, not linear vs
   exponential.

2. "Barrier" was too strong. There is NO natural-proofs-style or
   algebrization-style barrier theorem for stabilizer rank. What exists is
   author-declared, technique-specific ceilings: Labib says his method cannot
   pass linear because of the PSV pigeonhole lemma; Lovitz-Steffan's subset-sum
   route is capped by an O(n) bound on exponentially increasing coordinate
   sequences; PSV's extends to arbitrary functions of r stabilizer functions
   and hits the mod-8 rank problem; Mehraban-Tahmasbi say their own pipeline
   tops out at quadratic. Our method-ceiling.md result is the SAME GENRE as
   these, which makes it a citable contribution rather than a private dead end.
   It is now a remark in the note alongside those citations.

## The frank_3 verdict above needs softening too

Still literally true: chi <= frank_3, strict already at n = 2, so frank_3 lower
bounds do not transfer to chi. But calling it "the wrong side" understated its
standing. Labib's Problem 6.1 asks whether frank_d(e(P)) >= omega(rank_d(P)); a
positive answer would give super-linear lower bounds for decompositions into
stabilizer states supported on the FULL space F_p^n, which is exactly the
restricted class frank_3 measures. So the restricted-class bound is a named open
problem, not a detour. Williams' frank'_3(e(AND)) >= n/2 (via Chevalley-Warning)
is still the best known there, so the same linear wall sits on the classical
side. Our frank_3(F_4) = 6, exact in both directions, is a data point in that
line.

## Routes experts name (for whenever this is picked up again)

  1. Kalra-Sinha Problem 58: a product state |psi> with
     chi_{delta(n)}(|psi>) = 2^{Omega(n)} for some delta(n) = 2^{-O(n)} would
     force chi(|H>^{tensor n}) superpolynomial.
  2. Labib Problem 6.1 (above), which is the frank_d question.
  3. Mehraban-Tahmasbi multiplicativity: beating
     chi_delta(psi tensor phi) > (chi_delta(psi) chi_delta(phi))^{1/2+c} at
     delta = 2^{-poly(n)} would push past quadratic.
  Kalra-Sinha also prove Fidelity Amplification, reducing superpolynomial
  approximate-rank bounds to proving them only for polynomially small error.
