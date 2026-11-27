---
id: S1428
aliases: [S1428]
kind: theorem
title: (L_a) of S1427 together with the 0/1 log-depth law S0925 implies chi(T^m) >= 2^(c m^(1/(2a+2)))
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1420]
assumes: [S1427, S0925]
concludes: [S0023]
related: [S1346, S1424, S1000]
proofs: [attacks/round29-depth/41-mod3-target.md, "literature: Smolensky STOC 1987 - there are eps0 < 1/2, c0 > 0 with every F2 polynomial of degree < c0 sqrt(n) disagreeing with MOD_3 on more than an eps0 fraction (the fixed pair of S1423)"]
referees: [attacks/round29-depth/43-referee-41.md, attacks/round37-referee/referee-R15.md]
superseded_by:
tags: [reduction, approximate-degree, exchange, MOD3, round29]
lean:
statement_sha: 853f4851a9f44e76
---

## Statement

If $(\mathrm L_a)$ of [[S1427]] holds for some $a\ge0$ and the law [[S0925]] holds, then there is $c>0$ with $\chi(T^{\otimes m})\ge2^{c\,m^{1/(2a+2)}}$ for all large $m$; in particular [[S0023]].

## Description

The hypothesis "S1427" means its positive answer: $(\mathrm L_a)$ holds for some $a\ge0$. Take a rank-attaining span of $t^{(n)}_{3,0}$ ($M=\chi(t_{3,0})$, spanned by an optimal decomposition) and by S0925 a stabilizer basis of it with depth $D=e(B,t)\le C\log_2M$ ([[S0100]]; all $M$ coefficients are nonzero since $\chi=M$); $(\mathrm L_a)$ and Smolensky (quoted) give $c_0\sqrt n\le C'(\log_2M)^{a+1}$, so $M\ge2^{c\,n^{1/(2a+2)}}$; transfer by [[S1420]]. Note S0925 alone already implies the goal by [[S1000]] and S0628; the point of this card is the superpolynomial strength of the conjunction, which is why it is no contradiction that both are open.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Proposition 3.1 (i).

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Reductions): the depth of S0925 ($e(B,t)$ of S0100) is the depth of $(\mathrm L_a)$; exponent $1/(2a+2)$ re-derived; only the upper inequality of S1420 is used. Description: reading of the hypothesis S1427 made explicit. Literature-dependent on Smolensky, so status stays `proved` with the `literature:` entry.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R15.md`): Minor. Chain checks. Description skips $M\ge2$ (S0925 requires it) and the descent of the span to $\mathbb Q(i)$; both repaired in one line each. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
