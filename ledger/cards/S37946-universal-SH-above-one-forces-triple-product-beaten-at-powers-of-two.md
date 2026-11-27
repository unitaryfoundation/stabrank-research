---
id: S37946
aliases: [S37946]
kind: theorem
title: universal sharing above m/2 at layer 3 is incompatible with the exact triple product law at powers of two - SH(theta) of S37746 with theta > 1 forces chi(W_(2^r)^(x)3) <= 8^(r-1) - 1 for all large r
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37940]
assumes: []
concludes: []
related: [S37746, S37747, S37784, S37783, S37942, S0351]
proofs: [attacks/round57-layer-three/09-referee-04.md]
referees: []
superseded_by:
tags: [W-state, third-layer, barrier, sharing, product, route-kill]
lean:
statement_sha: e2d71e4f7a3a2705
---

## Statement

Let $\theta>1$, $c_0>0$, $m_0\ge1$, and suppose that for every $m\ge m_0$ every decomposition $T$ of $W_m\otimes W_m\otimes W_m$ with $|T|=\chi(W_m^{\otimes3})$ admits a Hermitian Pauli operator whose $X$-part has at least two ones in one of the three blocks and which fixes at least $c_0m^\theta$ elements of $T$ (this is implied by SH$(\theta)$ of [[S37746]] at $a=b=c=m$). Then $\chi(W_{2^r}^{\otimes3})\le8^{r-1}-1$ for every $r\ge3$ with $2^r\ge m_0$ and $c_0\,2^{r\theta}>2^{r-1}$.

## Description

Proof: the product of pair decompositions gives $\chi(W_{2^r}^{\otimes3})\le8^{r-1}$. If equality held, the spread decomposition of [[S37940]](b) ($8^{r-1}$ terms) would be optimal, and by [[S37940]](c) every Pauli with two $X$-ones in one block fixes at most $2^{r-1}<c_0 2^{r\theta}$ of its terms, contradicting the hypothesis. This is [[S37784]](b) with fixed counts (fixed counts are at most drops), stated for line 03's law.

Meaning. Line 03's SH$(\theta)$ is a universal law ("every optimal decomposition"); for $\theta>1$ it can hold only if the cubic product decomposition is beaten at every large power-of-two size, the negation of the layer-3 analogue of [[S0339]] ($\chi(W_a\otimes W_b\otimes W_c)\ge abc/8$) at all large powers of two (it is compatible with cubic rank, [[S0351]]). Its card's evidence ("product decompositions satisfy SH(2)") is not evidence for a universal law: spread decompositions of the same size share at most $m/2$. SH$(\theta)$ with $\theta\le1$ is consistent with the spread decompositions but yields only $\Theta(m^2)$ through the R5 move. The sharing hypothesis worth pursuing at layer 3 is existence-form: ESM ([[S37942]]).

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4, item (3).

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
