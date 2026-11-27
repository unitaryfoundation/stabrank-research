---
id: S37977
aliases: [S37977]
kind: theorem
title: reduction - NS(eta) (S37976) gives chi(W_m^(x)3) >= m^(2+eta-o(1)) and chi(D^n_3) >= n^(2+eta') for every eta' < eta, i.e. S0622 at k = 3; in general every decomposition T of W_a (x) W_b (x) W_c has |T| >= c gamma(a,b) / (mean third-block slice multiplicity of T)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37385]
assumes: [S37976]
concludes: [S0622]
related: [S37882, S37973, S37700, S0623, S0023]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [third-layer, W-state, reduction, slice-count]
lean:
statement_sha: 8d3d596cc0371306
---

## Statement

(a) For every set $T$ of stabilizer states with $W_a\otimes W_b\otimes W_c\in\operatorname{span}T$ (blocks $A,B,C$), with $J_t=\{k\in C:\langle e_k|_Ct\ne0\}$: $\sum_{t\in T}|J_t|\ge c\,\chi(W_a\otimes W_b)$.
(b) If NS$(\eta)$ of [[S37976]] holds for some $\eta>0$, then $\chi(W_m^{\otimes3})\ge m^{2+\eta-o(1)}$, and for every $\eta'<\eta$, $\chi(D^n_3)\ge n^{2+\eta'}$ for all large $n$; this is [[S0622]] at $k=3$, hence the goal [[S0023]] by [[S0623]].

## Description

Proof. (a) For $k\in C$ the contraction $\langle e_k|_C$ maps stabilizer states to stabilizer states or $0$ and maps the target to $W_a\otimes W_b$; so at least $\chi(W_a\otimes W_b)$ terms have $k\in J_t$; sum over $k$. (b) With $a=b=c=m$ and $T$ from NS: $m^{1/5-\eta}|T|\ge\sum_t|J_t|\ge m\,\gamma(m,m)\ge m^{11/5-o(1)}$ by (a) and [[S37385]]. Transfer as in [[S37882]]: $\prod_{j=1}^3\frac12(I-Z^{\otimes A_j})$ maps $D^{3m}_3$ to $W_m^{\otimes3}$ and stabilizer states to stabilizer states or $0$, so $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$, and $\chi(D^n_3)$ is nondecreasing in $n$.

Part (a) is the slice count of the round-57 brief, recorded here with its proof; (b) is the reduction for the narrow-decomposition conjecture.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Sections 1.4 and 2.3(b).

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
