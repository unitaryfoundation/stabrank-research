---
id: S1045
aliases: [S1045]
kind: computation
title: 5-qubit 0/1 targets with a u' tensor u' hyperplane slice - chi = 4 except 40 classes, e_min <= 2, every rank-attaining span has depth <= 4
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0373, S0583, S1042, S1044]
assumes: []
concludes: []
related: [S0925, S0585, S0589, S1040, S1041]
proofs: [attacks/round29-depth/22-A01-four.md, scripts/r29_22_family.py]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, classification, round29]
lean:
statement_sha: 9f21d0cf4812d060
---

## Statement

Let $a=u'\otimes u'=\mathbf 1_{\{x_0x_1=0=x_2x_3\}}$ on 4 qubits and $t_b=|0\rangle a+|1\rangle b$ on 5 qubits for $b\in\{0,1\}^{16}$. Up to the $AGL(4,2)$-stabiliser of $\mathrm{supp}\,a$ (order 72) there are 1512 classes of $b$; $\chi(t_b)=3$ for 40 of them and $\chi(t_b)=4$ for the other 1472. For every $b$ with $\chi(t_b)=4$: $e^{\min}(t_b)\in\{0,2\}$ (0 for 1127 classes, 2 for 345), and every rank-attaining span $V$ of $t_b$ has $e^{\min}(V,t_b)\le4$ and $a_{\max}(V)\le4$, with $e^{\min}(V,t_b)=4$ occurring for 221 classes.

## Description

The case split of [[S1042]] holds for every $b$ (the slice $a$ has $\chi=3$, [[S0583]]; [[S0373]]), and its expensive part (the 4-dim spans $U\ni a$ and the 16080 decompositions of $a$ in them) does not depend on $b$; so the complete list of 4-term decompositions of every $t_b$ is obtained at once (C multi-target lifts plus vectorised cases A1, A2), and all spans are measured by `sigma_and_amax`. Evidence on [[S0925]] at $M=4$: on this 5-qubit family the bound $e^{\min}(V,t)\le C\log_2M$ holds with $C=2$ and is attained; $C<2$ is impossible already here. And $A_{01}(4)\ge4$ ([[S1041]]) has no witness in the family: exchange across spans always brings the depth down to $\le2$ on 5 qubits, while the 14-qubit sieve square has $e^{\min}=4$ ([[S1040]]). Consistency check: $t_b=u'\otimes u$ reproduces the 11208 decompositions of [[S1042]] through an independent code path.

## Evidence

- `attacks/round29-depth/22-A01-four.md` §6, Computation 6.1; box `python3 -u scripts/r29_22_family.py logs/r29_22_base_full.pkl logs/r29_22_fam 8`, log `logs/r29_22_fam.log` (2507 s).

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
