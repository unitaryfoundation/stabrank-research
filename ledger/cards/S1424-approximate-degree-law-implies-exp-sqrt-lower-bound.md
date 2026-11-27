---
id: S1424
aliases: [S1424]
kind: theorem
title: the approximate-degree law S1423 implies chi(T^m) >= 2^(c sqrt m), hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1420]
assumes: [S1423]
concludes: [S0023]
related: [S1421, S1346, S1427]
proofs: [attacks/round29-depth/41-mod3-target.md, "literature: Smolensky STOC 1987 - there are eps0 < 1/2, c0 > 0 with every F2 polynomial of degree < c0 sqrt(n) disagreeing with MOD_3 on more than an eps0 fraction (the fixed pair of S1423)"]
referees: [attacks/round29-depth/43-referee-41.md, attacks/round37-referee/referee-R15.md]
superseded_by:
tags: [reduction, approximate-degree, MOD3, round29]
lean:
statement_sha: 5d43627b8639fd2d
---

## Statement

If there is $c>0$ with $\log_2(4\chi(f))\ge c\deg_{\epsilon_0}(f)$ for every $0/1$ vector $f$ ([[S1423]]), then there is $c'>0$ with $\chi(T^{\otimes m})\ge2^{c'\sqrt m}$ for all large $m$; in particular $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$ ([[S0023]]).

## Description

Smolensky's theorem (quoted) gives $\deg_{\epsilon_0}(t^{(n)}_{3,0})\ge c_0\sqrt n$, so the hypothesis gives $\chi(t^{(n)}_{3,0})\ge\frac142^{cc_0\sqrt n}$; [[S1420]] gives $\chi(T^{\otimes8(n+2)})\ge\chi(t^{(n)}_{3,0})$, and $\chi(T^{\otimes m})$ is nondecreasing in $m$. Smolensky's theorem is a published result (STOC 1987) whose constants are not re-derived here; the reduction uses only its form.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Proposition 3.1 (iii).

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Reductions): arithmetic re-derived; only the upper inequality of S1420 (resting on S0302) is used, not S0307. Literature-dependent on Smolensky (existence of $\epsilon_0,c_0$ only), so status stays `proved` with the `literature:` entry in `proofs`.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R15.md`): Correct. Hypothesis at $t^{(n)}_{3,0}$, Smolensky (reproved in Notes), $\chi(t^{(n)}_{3,0})\le\chi(T^{\otimes8n})$, monotonicity. Only bookkeeping: monotonicity's source is not in `uses`. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
