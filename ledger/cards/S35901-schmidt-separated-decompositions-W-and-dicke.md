---
id: S35901
aliases: [S35901]
kind: theorem
title: NORM-BASED - Schmidt-separated decompositions - if every term has Schmidt exponent at least r across a cut then B_*(N) >= 2^r / sr, so W_m (x) W_m needs r^2/(288 log2 r + 144) such terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S35900]
assumes: []
concludes: []
related: [S0339, S0338, S32940, S32831, S35902]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [W-state, Dicke, second-layer, operator-picture, NORM-BASED, lower-bound, round54]
lean:
statement_sha: 2ff868f773616a4b
---

## Statement

Let $v\ne0$ be a vector on a bipartition $S|S^c$ of a qubit register, $\sigma$ the stable rank $\|\cdot\|_F^2/\|\cdot\|_{\mathrm{op}}^2$ of its matrix of amplitudes across $S|S^c$, and $v=\sum_{s\in T}c_ss$ a stabilizer decomposition in which every $s$ has Schmidt rank at least $2^r$ across $S|S^c$. With $\mathcal B_*$ as in [[S35900]], $\mathcal B_*(|T|)\ge2^r/\sigma$, so $12\sqrt{N\log_2(2N)}\ge r-\log_2\sigma$ and $N>(r-\log_2\sigma)/2$ for $N=|T|$. In particular: (1) for $W_m\otimes W_m$ across $A|B$ ($\sigma=1$) and $r\ge2$, $N\ge r^2/(288\log_2r+144)$; (2) for $D^n_2$ across any $S$ with $2\le|S|\le n-2$, $\sigma\le3$, and $\sigma<2$ when $|S|=n/2$; (3) let $\mathcal O_a$ be the odd-weight sector of $a$ qubits; if isometries $J_1,\dots,J_N:\mathcal O_a\to(\mathbb C^2)^{\otimes b}$, $b\ge a-1$, are such that each $\sum_{o}|o\rangle\otimes J_\nu|o\rangle$ ($o$ over the odd-weight basis strings) is a multiple of a stabilizer state, and they satisfy $\sum_\nu c_\nu J_\nu=\kappa|W_b\rangle\langle W_a|$ on that sector with $\kappa\ne0$, then $\mathcal B_*(N)\ge2^{a-1}$.

## Description

Consequence of [[S35900]] after padding the smaller side with $|0\rangle$ ancillas. Decompositions of $\psi_{m,m}=W_m\otimes W_m$ whose terms all have Schmidt exponent $\ge\delta m$ across $A|B$ need $\Omega(\delta^2m^2/\log m)$ terms. That is quadratic up to the logarithm, against the conjectured $m^2/4$ of [[S0339]]. Item (3) is the growing-$a$ form of the pure case [[S32940]]: it gives $\Omega(a^2/\log a)$ independently of $b$, and nothing at $a=3$, where the uncertainty principle lives on two logical qubits. The hypothesis that every term is highly entangled is what fails in general; [[S35902]] shows that one lower-rank term undoes it.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.1, Corollary 2.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
