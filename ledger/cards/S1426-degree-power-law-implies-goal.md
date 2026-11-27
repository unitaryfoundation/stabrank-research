---
id: S1426
aliases: [S1426]
kind: theorem
title: S1425 with exponent beta < 1/4 implies chi(T^m) >= m^(1/(2 beta) - o(1)), superquadratic
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1420]
assumes: [S1425]
concludes: [S0023]
related: [S1421, S1424]
proofs: [attacks/round29-depth/41-mod3-target.md, "literature: Smolensky STOC 1987 - there are eps0 < 1/2, c0 > 0 with every F2 polynomial of degree < c0 sqrt(n) disagreeing with MOD_3 on more than an eps0 fraction (the fixed pair of S1423)"]
referees: [attacks/round29-depth/43-referee-41.md, attacks/round37-referee/referee-R15.md]
superseded_by:
tags: [reduction, approximate-degree, MOD3, round29]
lean:
statement_sha: 50db3e7d2f7e5cda
---

## Statement

If $\deg_{\epsilon_0}(f)\le C\chi(f)^\beta$ for every $0/1$ vector $f$, with $\beta<1/4$ ([[S1425]]), then there is $c>0$ with $\chi(T^{\otimes m})\ge c\,m^{1/(2\beta)}$ for all large $m$, so for every $0<\epsilon<\frac1{2\beta}-2$, $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$ ([[S0023]]).

## Description

Smolensky (quoted): $c_0\sqrt n\le\deg_{\epsilon_0}(t^{(n)}_{3,0})\le C\chi(t^{(n)}_{3,0})^\beta$, so $\chi(t^{(n)}_{3,0})\ge(c_0\sqrt n/C)^{1/\beta}$; then $\chi(T^{\otimes8(n+2)})\ge\chi(t^{(n)}_{3,0})$ ([[S1420]]) and monotonicity in $m$ give the claim with the same exponent $1/(2\beta)$.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Question 3.2.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct after fix by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Reductions): exponent arithmetic re-derived ($1/(2\beta)>2$ iff $\beta<1/4$); only the upper inequality of S1420 is used (S0302), not S0307. Statement (unbuilt) amended: old "then $\chi(T^{\otimes m})\ge c\,m^{1/(2\beta)}$ for all large $m$, so $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ with $\epsilon=\frac1{2\beta}-2>0$ ([[S0023]]).", new "then there is $c>0$ with ... for all large $m$, so for every $0<\epsilon<\frac1{2\beta}-2$, $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$" (the constant $c$ may be below $1$). Literature-dependent on Smolensky, so status stays `proved` with the `literature:` entry.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R15.md`): Minor. Proof divides by $\beta$, but the sealed text allows $\beta\le0$. Repair: then the hypothesis contradicts Smolensky, so the implication is vacuous. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
