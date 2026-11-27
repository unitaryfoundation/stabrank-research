---
id: S38192
aliases: [S38192]
kind: theorem
title: calibration of TG - if chi(W_m^(x)3) >= m^(2+eps) for all large m, then TG (S38019) holds with min(eps,1) and every delta > 0; TG sits between the layer-3 W target and the goal
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S37385]
assumes: []
concludes: []
related: [S38019, S38190, S38191, S38020, S0622, S37942]
proofs: [attacks/round57-layer-three/16-referee-11.md]
referees: []
superseded_by:
tags: [W-state, tower, third-layer, reduction, layer-induction]
lean:
statement_sha: 398fb0d581ffc363
---

## Statement

Suppose there is $\epsilon>0$ with $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ for all large $m$. Then for every $\delta>0$ the statement of [[S38019]] holds with this $\delta$ and with $\min(\epsilon,1)$ in place of $\epsilon$ (for a suitable $m_0$).

## Description

Proof. Put $\epsilon'=\min(\epsilon,1)$ and $\gamma_j=\chi(W_m^{\otimes j})$; $\gamma_j$ is nondecreasing in $j$ ($\langle e_1|$ on one block). For large $m$ the height bound $\frac{3\log_2m}{\log_2(1+\delta)}$ is $\ge2$. Height $j=1$: $\gamma_1=\lceil m/2\rceil$ ([[S0030]]) and $\gamma_2\ge m^{6/5}2^{-O(\sqrt{\log m})}\ge(1+\delta)\lceil m/2\rceil$ for large $m$ ([[S37385]]). Height $j=2$: $\gamma_2\le\lceil m/2\rceil^2<m^{2+\epsilon'}$, so TG applies, and $\gamma_3\ge m^{2+\epsilon}\ge m^{2+\epsilon'}>(1+\delta)\lceil m/2\rceil^2\ge(1+\delta)\gamma_2$ for large $m$. Heights $j\ge3$: $\gamma_j\ge\gamma_3\ge m^{2+\epsilon'}$, so the case hypothesis of TG fails and nothing is required.

Meaning. With [[S38020]] the chain is: $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ ⇒ TG ⇒ TG$'$ ([[S38190]]) ⇒ [[S0023]]. So TG is not circular and not stronger than the brief's natural layer-3 target; it is a weakening of it that still reaches the goal (not [[S0622]]). Converse directions are unknown. The hypothesis has no card of its own that I know of; if one exists, this card can be rewired as a reduction (`assumes` that card, `concludes` [[S38019]]).

## Evidence

`attacks/round57-layer-three/16-referee-11.md`, §1.3 (restatement check (ii)).

## History

- 2026-11-23 created in round 57 by the referee of line 11 (file 16).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
