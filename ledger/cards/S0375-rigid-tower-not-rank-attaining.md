---
id: S0375
aliases: [S0375]
kind: theorem
title: the rigid tower is not rank-attaining - chi(t_1 tensor m) < 2^m for every m >= 2
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0105, S0374]
related: [S0154, S0104, S0140, S0141, S0380, S0381]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: [attacks/round29-depth/25-referee-wave.md]
superseded_by:
tags: [exact, tensor, multiplicativity, rigid, counterexample]
statement_sha: 217dee63d012f87f
---

## Statement

Let $t_1=\varpi^{-1}(i^{x_1}(-1)^{x_2}-1)$ ([[S0105]]) and $h_1=\mathbf 1_{\{x_1+x_2=1\}}$, $h_2=\mathbf 1_{\{x_2=1\}}$, $h_3=(-1)^{x_2}\mathbf 1_{\{x_1=1\}}$ (so $h_1=h_2+h_3$ and $t_1=(i-1)h_2+ih_3$). Then
$$t_1\otimes t_1=-(1+i)\,h_1\otimes h_1+(1-i)\,h_2\otimes h_2+i\,h_3\otimes h_3,$$
hence $\chi(t_1^{\otimes m})\le3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}<2^m$ for every $m\ge2$, and the tower decomposition of $t_1^{\otimes m}$ in $V_1^{\otimes m}$ ([[S0105]]) is not rank-attaining for any $m\ge2$.

## Description

Answers [[S0154]] negatively in both clauses: $\chi(t_1^{\otimes m})\neq2^m$ for $m\ge2$, so the only known uniformly deep rigid web of depth $\log_2|W|$ is not hereditarily rigid (its $4$-piece sub-webs with all but two tensor coordinates fixed have rank $\le3$). Mechanism: $t_1$ lies in the rigid span $V_1$ but also in the $3$-ray span $\mathrm{span}(h_2,h_3)$, so the symmetric-square lemma [[S0374]] applies. The displayed decomposition has integral coefficients (depth $0$). Exact ground truth: $\chi(t_1^{\otimes2})=3$ (rank $\le2$ excluded by exhaustive 4-qubit enumeration), with a second depth-0 decomposition found by the search. Since $e^{\min}(t_1)=0$, even multiplicativity would have given $e^{\min}(t_1^{\otimes m})=0\ne m$ ([[S0104]]); after route 02's genericity theorem ([[S0380]], [[S0381]]) sharpness of a log exchange law no longer depends on this tower.

## Evidence

`attacks/round26-towers/01-tower-rank.md` Theorem 2.2 and Prop 1.3; computation `scripts/r26_01_m2.py` (witness with coefficients $(-1,1,1)$) and `scripts/r26_01_rank2spans.py` (no rank-2 decomposition of $t_1^{\otimes2}$; $t_1$ has $7$ optimal spans, $4$ of them with $3$ rays).

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0361 to S0375 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 2): values of $t_1$, $h_1=h_2+h_3$, $t_1=(i-1)h_2+ih_3$ and the three coefficients re-derived; identity checked numerically (`scripts/r29_25_r01.py`). Description data confirmed with independent code: no rank-$\le2$ decomposition of $t_1^{\otimes2}$ on 4 qubits (own 36720-ray enumeration, collision test), a 3-term one found by `scripts/r29_25_gen.py`, and $t_1$ has $7$ optimal spans with ray counts $[2,2,2,3,3,3,3]$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
