---
id: S0663
aliases: [S0663]
kind: theorem
title: a non-degenerate two-strand chain with L+1 levels has exactly 6L rays and a_max = 2(L+1) = (M+2)/2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0562, S0661, S0662]
assumes: []
concludes: []
related: [S0240, S0660, S0561, S0426, S0388, S0392]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md, attacks/round36-referee/referee-N54.md]
superseded_by:
tags: [chain, a-max, lattice, exact, counterexample, round29]
statement_sha: b01b4f819182730b
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with levels $0,\dots,L$, $L\ge1$ ($M=4L+2$). Then $\Sigma(V)$ consists, up to $\mu_4$, of the $M$ pieces and the $2(L-1)$ vectors $u'^k_a-B^k_a$ ($1\le k\le L-1$, $a=1,2$; [[S0661]]), so $|\Sigma(V)|=6L$; the target $t_L=\epsilon_L\mathbf 1_{Z_L\times L}$ has $e^{\min}(V,t_L)=2(L+1)$; and $a_{\max}(V)=2(L+1)=(M+2)/2$.

## Description

Refutes the round-28 reading that the stabilizer lattice "catches up" with sign chains beyond three levels: with room ($m\ge L+3$) and a non-matching level-$0$ quadric every level keeps its $2$. Proof (dual certificate in the sense of [[S0240]]): atoms are $F^0_1,F^0_2,N_0$ and $H^k_a,N^k_a$, one more than $M$, and $V$ is cut out by one relation $\alpha_1-X_1=\alpha_2-X_2$ with $X_a=\sum_k(-1)^{k-1}2^{-k}e^k_a(h^k_a+n^k_a)$. A ray's level slices are parallel cosets of equal size and unions of atoms; non-degeneracy and the halving sizes leave only single levels or two consecutive levels of one strand, and the relation plus the Clifford condition force the pieces and the $u'-B$ rays. The $u^0$-coordinate $\tfrac12(\alpha_1-X_1+\gamma)$ is integral on all of them and equals $\pm2^{-L-1}$ on $t_L$, so $\varpi^{2L+1}t_L\notin L_S(V)$; conversely $2^{L+1}L_V\subseteq L_B$ from the triangular coordinate formulas. At $L=0$ (excluded) the span is $\mathrm{span}(u^0,u'^0)$ with atoms $Z_0,N_0$ only: $|\Sigma|=2\ne6L$, while $a_{\max}=2=2(L+1)$ still holds.

## Evidence

- Proof: `attacks/round29-depth/03-catch-up.md` Section 3.1 (Theorem 3.2).
- Exact checks (S0668): $L=2,3,4$ give $|\Sigma|=12,18,24$ and $a_{\max}=6,8,10$, as predicted.
- Exact computer checks (deprecated into this card on 2026-10-12): [[S0641]] ($2\le L\le8$, $|\Sigma(V)|=6L$, $e^{\min}(V,t_k)=2(k+1)$) and [[S0668]] (random chains at $L=2,3,4$).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): Statement restricted to $L\ge1$; independent exact checks $L=1,\dots,5$ ($a_{\max}=4,6,8,10,12$, $|\Sigma|=6L$), referee file Sections 2 and 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N54.md`): Correct. Atoms, one relation, flat classification, phases and the dual functional $f=x_{u^0}$ all re-derived; every clause proved, $L\ge1$ guard correct, (ND) used exactly where needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
