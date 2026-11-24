---
id: S39443
aliases: [S39443]
kind: theorem
title: single-block bound - every decomposition of W_m (x) Psi, any Psi, has sum over terms of the survival-weighted Q-price of the W-block marginal at least Q(m-2)/2; twists are free; exact up to 2 for pairs and complete terms
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S4483, S38850, S39440, S39442]
assumes: []
concludes: []
related: [S2303, S38253, S38333, S37853, S39264, S39441]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [full-support, W-state, uncertainty, base-uniform, twist, price, round60]
lean:
statement_sha: 548eb8b6eaf1788b
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $C$ a disjoint block of $m\ge3$ qubits, $O\subseteq\mathbb F_2^C$ the odd strings, and $W_m\otimes\Psi=\sum_{t\in T}c_tt$ with stabilizer states $t$ whose $C$-marginal support $P_t=\pi_C(\mathrm{supp}\,t)$ lies in $O$. For $u\in C$ let $\Gamma_u=\{x\in O:x_u=1\}$, let $\hat c_{t,u}$ be the codimension of $P_t\cap\Gamma_u$ in $\Gamma_u$ when nonempty, and
$$\sigma_t=\frac1m\sum_{u\in C:\,P_t\cap\Gamma_u\ne\emptyset}Q(\hat c_{t,u}),$$
with $Q$ as in S4483. Then $\sum_{t\in T}\sigma_t\ge\frac12Q(m-2)$. Moreover $\sigma_t\le Q(c_{t,C})$, $c_{t,C}$ the codimension of $P_t$ in $O$, and $\sigma_t=1$ when $P_t=O$.

## Description

Fix $u$, restrict $x_C$ to $\Gamma_u$ (target becomes $\delta_{e_u}\otimes\Psi$), apply the frame $H_RD_B$ of S39442 with $S=R$: the constraints of a restricted term that avoid $R$ are exactly those of its $\Gamma_u$-marginal, so its expected $Q$-price is at most $2Q(\hat c_{t,u})$. The rotated target vanishes off $x=e_u$; restricting to one $y_0$ where $H_RD'\Psi\ne0$ leaves a multiple of $\delta_{e_u}$ on $\Gamma_u\cong\mathbb F_2^{m-2}$, of fs $Q(m-2)$. Average over $u$. By the parity projection of S38850(a) (applied to $C$) the hypothesis $P_t\subseteq O$ costs nothing for optimal decompositions.

Readings.
- Exact up to the factor 2: the pair decomposition of $W_m$ gives $\sum\sigma=Q(m-2)$; complete terms give $|T|\ge\frac12Q(m-2)$.
- Twists and entanglement across $C\mid R$ are free, unlike stabilizer pairing (S38333(a)) or the tower slice (S39441); the $GL_m$ family of S38253(i) has $\sigma=1$.
- Base-uniform and absolute: no $\chi(\Psi)$ appears. With S2303(3) it gives $\sum\sigma\ge(m-2)^2/(576\log_2m+O(1))$, the known per-block order (S38253(ii), S37853); beyond it only through a better lower bound on $Q$.
- So the full-support problem left by one W block, after all W-specific structure is spent, is the point indicator on $m-2$ bits. W-specific input can enter only through the prices $\sigma_t$.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 4.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
