---
id: S33740
aliases: [S33740]
kind: proposition
title: the basis theorem S33593 in its main form is one-sided - each basis factor carries at least ceil(b/2) minus the outside terms it meets, by contracting with its dual functional; so it lies under the cap of S33440 (2)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33593]
related: [S33440, S33373, S33375, S33592, S33595, S33596]
proofs: [attacks/round52-first-rungs/37-referee-32.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, product-class, barrier]
lean:
statement_sha: 105ebd743480255a
---

## Statement

Let $\sum_jc_ju_j\otimes v_j=W_a\otimes W_b$ with stabilizer states $u_j$ on $a$ qubits and $v_j$ on $b$ qubits (no parity condition). Let $\Lambda$ be the set of distinct $u_j$ up to scalars, $m(\lambda)=\#\{j:u_j\propto\lambda\}$, $\Lambda'\subseteq\Lambda$ a basis of $\operatorname{span}\Lambda$, $W_a=\sum_{\mu\in\Lambda'}\alpha_\mu\mu$ and $\lambda=\sum_{\mu\in\Lambda'}G_{\lambda\mu}\mu$ for $\lambda\in\Lambda\setminus\Lambda'$. For $\mu\in\Lambda'$ with $\alpha_\mu\ne0$ let $s_\mu=\sum\{m(\lambda):\lambda\in\Lambda\setminus\Lambda',\ G_{\lambda\mu}\ne0\}$. Then $m(\mu)+s_\mu\ge\lceil b/2\rceil$, at least $\lceil a/2\rceil$ elements $\mu\in\Lambda'$ have $\alpha_\mu\neq0$, and
$$m(\Lambda')\ \ge\ \sum_{\mu\in\Lambda',\,\alpha_\mu\ne0}\bigl(\lceil b/2\rceil-s_\mu\bigr)\ \ge\ \lceil a/2\rceil\bigl(\lceil b/2\rceil-s\bigr),\qquad s=|T|-m(\Lambda').$$
Each inequality $m(\mu)+s_\mu\ge\lceil b/2\rceil$ is an instance of the constraint "for every hyperplane $H$ of the $a$-qubit space with $W_a\notin H$, at least $\lceil b/2\rceil$ of the $u_j$ lie outside $H$", namely for $H=\ker\phi_\mu$, $\phi_\mu$ the functional dual to $\mu$ in the basis $\Lambda'$.

## Description

Referee line 37 (round 52) on line 32. Proof: apply $\phi_\mu\otimes\mathbb 1$ to the identity. The left side keeps the terms with $u_j\propto\mu$ and the outside terms with $G_{\lambda\mu}\ne0$, at most $m(\mu)+s_\mu$ stabilizer states $v_j$; the right side is $\alpha_\mu W_b\ne0$, so [[S0030]] gives the count. $W_a\in\operatorname{span}\Lambda$ (contract $R$ with any functional not killing $W_b$), and $W_a=\sum_{\alpha_\mu\ne0}\alpha_\mu\mu$ is a stabilizer decomposition, so at least $\lceil a/2\rceil$ coefficients are nonzero. Summing gives the main form of [[S33593]], slightly sharpened ($s_\mu\le s$), with no peel and no parity hypothesis.

Meaning. The main form of S33593 and its Corollaries (a), (b), (c), (e) use only one-sided $L$-functional counting. The peels of [[S33592]] add something only in the batch form ([[S33741]]), and only when one peel kills several distinct outside $R$-factors (merging equal $R$-factors among the survivors of $\phi_\mu$ already gives the bound with $s^*$ = number of distinct outside $R$-factors). Since the hyperplane constraints are satisfied by the multiset of [[S33440]] (2), with fewer than $2\lceil b/2\rceil+N_{a-1}$ members, the main form combined with those constraints cannot certify slope above $1$ at fixed $a$. It cannot settle [[S33596]] on its own. This corrects the claims in S33593 (Description) and in line 32 (Status line, Section 1.3, Section 2) that the theorem "uses no bras" and "escapes S33373/S33440". The theorem itself, and its tightness checks, stand.

## Evidence

`attacks/round52-first-rungs/37-referee-32.md`, Section 1 ("The peels are not needed for the main form").

## History

- 2026-11-22 created in round 52 (wave 3) by referee line 37; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
