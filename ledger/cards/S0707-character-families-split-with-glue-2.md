---
id: S0707
aliases: [S0707]
kind: proposition
title: full-image character families split into two halves of the same type with glue <= 2, so a_max <= 2 log2 M
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0700, S0701]
assumes: []
concludes: []
related: [S0424, S0423, S0125, S0546, S0170, S0717]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [a-max, splitting, glue, single-flat, fourier, log-bound]
lean:
statement_sha: 67e93a51c49c9578
---

## Statement

Let $A$ be a flat, $\rho$ a Clifford phase on $A$, $\Phi=(Q_1,\dots,Q_d):A\to\mathbb F_2^d$ surjective, and suppose every $\tau_\sigma=\rho(-1)^{\sigma\cdot\Phi}$ ($\sigma\in\mathbb F_2^d$) is a Clifford phase. Let $V=\mathrm{span}\{\tau_\sigma\mathbf 1_A\}$ (so $M=\dim V=2^d$), $W'=\mathrm{span}\{\tau_\sigma\mathbf 1_A:\sigma_d=0\}$, $W''=\mathrm{span}\{\tau_\sigma\mathbf 1_A:\sigma_d=1\}$. Then $V=W'\oplus W''$ is a splitting with $\gamma(W',W'')\le2$, $W'$ and $W''$ are families of the same kind for $(\rho,Q_{<d})$ and $(\rho(-1)^{Q_d},Q_{<d})$, and hence $a_{\max}(V)\le2d=2\log_2M$. In particular $V$ satisfies $\mathrm{Split}_{1/2}(2)$ hereditarily ([[S0705]]).

## Description

$W'=\rho\,\{f\circ Q_{<d}\}\mathbf 1_A$ and $W''=\rho(-1)^{Q_d}\{f\circ Q_{<d}\}\mathbf 1_A$ with $f$ arbitrary on $\mathbb F_2^{d-1}$; integral elements are those with $f$ valued in $R$. Since $\Phi$ is onto, each $p\in\mathbb F_2^{d-1}$ occurs with $Q_d=0$ and with $Q_d=1$, so $y'+y''\equiv0\pmod{\varpi^k}$ gives $f'(p)\pm f''(p)\equiv0$, hence $2f'\equiv0$, and $k\le2$ for primitive $y'$. Induct on $d$ with [[S0701]]. This re-proves the case $S=\mathbb F_2^r$ of [[S0424]] without the separating configurations of [[S0423]]: two units of depth per binary digit of the image, paid as glue. It covers the sieve tower $V_2^{\otimes m}$ ($A=\mathrm{odd}^m$, $\Phi=(e_2(x^1),\dots,e_2(x^m))$, [[S0125]]), $V_4$ ([[S0546]]) and the quadric Hadamard towers ([[S0170]]); the bound is sharp at the first two.

Referee notes (route 13). (a) "Satisfies $\mathrm{Split}_{1/2}(2)$ hereditarily" is meant for this one span: a balanced splitting with glue $\le2$ exists at $V$ and, recursively, at each half; [[S0705]] defines $\mathrm{Split}_{1/2}$ as a property of all spans. (b) The induction runs through the presented bases (base case a line, $L=Rs=L_B$), so it gives $\varpi^{2d}L_V\subseteq L_B$ for the presented basis $B$, i.e. also the first inequality of [[S0424]] at $S=\mathbb F_2^r$.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Proposition 3.2 (2).

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 4): dimension $2^d$, direct sum, integral elements, glue $\le2$ from both fibres over each $p$, halves of the same type, and sharpness at $V_2^{\otimes m}$ and $V_4$ re-derived; the re-proof of S0424 at $S=\mathbb F_2^r$ confirmed (both inequalities). Fix: Description notes (a), (b). Status set to refereed.
- 2026-10-12 archived by the coordinator (ledger review): correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\max}$, both closed by [[S0664]] and [[S0667]]; no open card depends on it.
