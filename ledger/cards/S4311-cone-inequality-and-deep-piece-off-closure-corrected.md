---
id: S4311
aliases: [S4311]
kind: proposition
title: cone inequality at a layer point for any decomposition, and a high piece of negative valuation in the cone of a point off cl_5(U)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S0001, S0041, S4170]
assumes: []
concludes: []
related: [S0158, S0057, S0209, S0156, S4234]
proofs: [attacks/round25-exchange/06-projections.md, attacks/round25-exchange/03-compression.md, attacks/round37-referee/referee-R22.md]
referees: [attacks/round37-referee/referee-R36.md]
superseded_by:
tags: [exact, 2-adic, exchange, successor, round37]
lean:
statement_sha: 7ac4a2760d231566
---

## Statement

Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ be a decomposition as in [[S0041]] with $b_l\in\mathbb Q(i)$, let $y\in\Lambda_5$, let $C_y=\{x:x_i=1\ \forall i\in\mathrm{supp}\,y\}$ be its upper cone and $W_y=\{l:A_l\cap C_y\ne\emptyset\}$.

1. $\min_{l\in W_y}\big(v(b_l)+\dim(A_l\cap C_y)\big)\le0$.
2. If $T$ is an integer and no piece of dimension $\le T$ meets $C_y$, then every minimiser in clause 1 has $v(b_l)\le4-T$.
3. If $T\ge10$ is an integer, $U$ contains every $A_l$ with $\dim A_l\le T$, and $y\notin\mathrm{cl}_5(U)$, then some $l\in W_y$ with $\dim A_l>T$ has $v(b_l)\le2-\lceil2(T-4)/5\rceil<0$.

## Description

Successor of [[S0158]], refuted by referee R22 (`attacks/round37-referee/referee-R22.md`).

What was wrong. S0158 sealed "so the deep web $\{l:v(b_l)<0\}$ meets $C_y$". Counterexample: $n=6$, $A_1=\{1^6+e_1,1^6+e_2\}$, $A_2=\{1^6+e_3,1^6+e_4\}$, $A_3=\{1^6+e_5,1^6+e_6\}$, $\tau_l\equiv1$, $b_l=1$. This is rank-attaining since $\chi(W_6)=3$, and exchange-stable since every depth is $0$. At $T=0$ all pieces are high, $\mathrm{thr}_0=-3.8$, every layer point is deep, and the deep web is empty. The failure lives where $\mathrm{thr}_T<0$; at $\mathrm{thr}_T\ge0$ the step is a Gap, because a low integral piece may meet $C_y$. The "However" part of S0158 is dropped: no construction is given, and under open [[S0156]] "no hypothesis bounds the depth" would be false, so a remark cannot prove it.

What changed. Clauses 1 and 2 are the inequality and parenthetical of S0158, for every decomposition and every layer point: deepness and exchange-stability are not used. Clause 3 replaces the false clause. By [[S4234]](3), $\Lambda_5\setminus\mathrm{cl}_5(U)\subseteq\mathrm{Deep}_T$, so it applies to almost every layer point of a cheap decomposition. S0142, S0150, S0440, S0151, S4221 and S4234 are not invoked by these three clauses and leave `uses`; [[S4170]] enters.

Proof. (1) Sum over $C_y$: $1=\sum_{l\in W_y}b_l\sum_{x\in A_l\cap C_y}\tau_l(x)$, and each inner sum has $v\ge\dim(A_l\cap C_y)$ by [[S4170]](1). (2) A minimiser has $\dim A_l\ge T+1$, so $\dim(A_l\cap C_y)\ge T-4$. (3) Take $p_1$ of degree $\le5$ vanishing on $U$ with $p_1(y)=1$. Since $\Lambda_5\cap C_y=\{y\}$, $1=\sum_xp_1(x)\mathbf 1_{C_y}(x)\mathbf 1_{\Lambda_5}(x)=\sum_{h}b_h\sum_{x\in A_h\cap C_y}\tau_h(x)p_1(x)$ over $h\in W_y$ with $\dim A_h>T$. With $p_1=\frac12(1-(-1)^{p_1})$ and [[S4170]](1), each inner sum has valuation $\ge\lceil2(T-4)/5\rceil-2\ge1$. So some $h$ has $v(b_h)+\lceil2(T-4)/5\rceil-2\le0$.

## Evidence

- `attacks/round25-exchange/06-projections.md`, Prop 4.1; `attacks/round25-exchange/03-compression.md`, Prop 4.2.
- `attacks/round37-referee/referee-R22.md`, clauses that stand and notes on S0158.

## History

- 2026-10-31 created in round 37 by agent Y15 as the successor of S0158.
- 2026-10-31 Created as successor of S0158: cone inequality for any decomposition, plus a high deep piece for points off $\mathrm{cl}_5(U)$ at $T\ge10$; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R36.md`): Correct. Clauses 1, 2: sum over $C_y$ with S4170(1), $\dim(A_l\cap C_y)\ge\dim A_l-5$. Clause 3: $p_1$ kills low pieces; inner sums have $v\ge\lceil2(T-4)/5\rceil-2\ge1$ at $T\ge10$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
