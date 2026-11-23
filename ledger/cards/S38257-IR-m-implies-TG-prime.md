---
id: S38257
aliases: [S38257]
kind: theorem
title: IR_m (S38256) implies TG' (S38190), hence the goal S0023 through S38191
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38255]
assumes: [S38256]
concludes: [S38190]
related: [S38191, S0023, S38254, S38251, S37700]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: []
superseded_by: S38410
tags: [W-state, tower, reduction, re-signing, incoherence]
lean:
statement_sha: a4834bf3d2be96a7
---

## Statement

If Conjecture S38256 holds with constants $\delta,\epsilon,m_0$, then Conjecture S38190 holds with the same $\delta,\epsilon,m_0$: for $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. Suppose the inequality fails at $(m,j)$ and put $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$. Then $\chi(W_m\otimes\Psi)<\min\{(1+\delta)g,m^{2+\epsilon}\}$, so $g\le\chi(W_m\otimes\Psi)<m^{2+\epsilon}$ (contracting the new block with $\langle e_1|$), and S38255 gives a $\mathcal G$-reduced, $5\delta g$-incoherent re-signing family of width $m$ with fewer than $(1+\delta)g$ members, contradicting S38256. $\square$

With S38191 (TG$'$ implies S0023, via S38018 and S0629) this places the goal behind a statement about decompositions of the tower alone. The window $\chi(W_m^{\otimes j})\le m^{4/3-o(1)}$ is already covered by S37700, so S38256 is needed only for $\chi(\Psi)\in[m^{4/3-o(1)},m^{2+\epsilon})$. Restatement checks for S38256 are in its card.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §2.1 (Corollary).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); deprecated in favour of S38410 (referee).
