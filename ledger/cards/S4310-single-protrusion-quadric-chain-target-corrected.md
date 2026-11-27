---
id: S4310
aliases: [S4310]
kind: theorem
title: single-protrusion quadric chains have lattice depth <= 2, with target half a sum of two stabilizer states of V
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S0100, S0101]
assumes: []
concludes: []
related: [S0387, S0147, S0385, S0388, S0172]
proofs: [attacks/round26-towers/02-tall-towers.md, attacks/round37-referee/referee-R08.md]
referees: [attacks/round37-referee/referee-R36.md]
superseded_by:
tags: [exact, 2-adic, exchange, quadric-chain, successor, round37]
lean:
statement_sha: 8054db6dafa17a0c
---

## Statement

Let $L\ge1$. Let $u_k=\tau_k\mathbf 1_{G_k}$, $u_k'=\tau_k(-1)^{q_k}\mathbf 1_{G_k}$ ($1\le k\le L$) and $B^k_j$ ($1\le k<L$, $1\le j\le m_k$) be stabilizer states as in [[S0100]], with $G_k$ flats, $q_k$ quadratic forms on $G_k$ and $Z_k=G_k\cap\{q_k=0\}$, such that $\sum_jB^k_j=\tau_k\mathbf 1_{Z_k}+u_{k+1}$ for $1\le k<L$. Let $V$ be a stabilizer-spanned space containing $u_1$, all $u_k'$ and all $B^k_j$, and put
$$t=2^{-L}(u_1+u_1')+\sum_{k=1}^{L-1}(-2)^k2^{-L}\Big(\sum_jB^k_j+u'_{k+1}\Big).$$
Then every $u_k$ lies in $V$, $t=(-1)^{L-1}\frac12(u_L+u_L')=(-1)^{L-1}\tau_L\mathbf 1_{Z_L}$, and $e^{\min}(V,t+w)\le2$ for every $w\in L_S(V)$.

## Description

Successor of [[S0387]], refuted by referee R08 (`attacks/round37-referee/referee-R08.md`).

What was wrong. S0387 sealed "it resolves to a stabilizer state". The route's own Example 4.3 ($L=2$) has target $-\mathbf 1_{Z_2}$ with $|Z_2|=10$, so no scalar multiple of it is a stabilizer state. In general $t$ is a stabilizer state up to scalar only when $Z_L$ is a flat. What holds is that the last protrusion $u_L$ is a stabilizer state of $V$ and $t$ is half a sum of two such states.

What changed. The false clause is replaced by the exact value of $t$. The setting of route 02 Prop 4.4 is written out, since "quadric chain", $V$ and $t$ were unsealed in S0387, and "any subspace" now reads stabilizer-spanned, as [[S0100]] needs. The depth bound is unchanged.

Proof. Induction: $u_{k+1}=\sum_jB^k_j-\frac12(u_k+u_k')\in V$. Telescoping: the partial sum through pair $k$ is $(-2)^{k-1}2^{-L}(u_k+u_k')$. At the end $t=(-2)^{L-1}2^{-L}(u_L+u_L')$. Since $\varpi^2=2i$, $\varpi^2t=\pm i(u_L+u_L')\in L_S(V)$, so $\varpi^2(t+w)\in L_S(V)$ and [[S0101]] applies.

## Evidence

- `attacks/round26-towers/02-tall-towers.md`, Prop 4.4, Example 4.3, log `attacks/round26-towers/data/r26_02_quadric_chain.log`.
- `attacks/round37-referee/referee-R08.md`, notes on S0387: the counterexample and the re-derivation.

## History

- 2026-10-31 created in round 37 by agent Y15 as the successor of S0387.
- 2026-10-31 Created as successor of S0387: exact chain target replaces 'resolves to a stabilizer state'; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R36.md`): Correct. Telescoping redone: the $\tau_k\mathbf 1_{Z_k}$ coefficient cancels exactly, hand-checked at $L=1,2,3$. $t+w\in L_V$ and $\varpi^2t=\pm i(u_L+u_L')\in L_S(V)$, so S0101 gives $e^{\min}\le2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
