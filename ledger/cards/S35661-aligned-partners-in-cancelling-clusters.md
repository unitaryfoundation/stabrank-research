---
id: S35661
aliases: [S35661]
kind: lemma
title: aligned partners (NORM-BASED) - in a vanishing combination of m full-support stabilizer phases the dominant term has a partner of overlap at least 1/(m-1)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35660, S34552, S34551]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: [attacks/round53-pg/16-referee-13.md]
superseded_by:
tags: [cancellation, quadratic-phases, NORM-BASED, alignment]
lean:
statement_sha: be783a41e43b26a7
---

## Statement

Let $W$ be a flat, $\psi_1,\dots,\psi_m$ unimodular full-support stabilizer phases on $W$ (constant multiples of $i^{a_j(x)}$, $a_j=m_j\cdot x+2q_j(x)$), and $\sum_j\alpha_j\psi_j\equiv0$ on $W$ with $\alpha_1\ne0$. Then $|\alpha_1|\le\sum_{j\ge2}|\alpha_j|\,|\mathbb E_{x\in W}\psi_j(x)\overline{\psi_1(x)}|$, and each $|\mathbb E_W\psi_j\overline{\psi_1}|$ equals $0$ or $2^{-h_j/2}$ for an integer $0\le h_j\le\dim W$, with $h_j=0$ iff $\psi_j\propto\psi_1$. In particular, if $|\alpha_j|\le R|\alpha_1|$ for all $j$, some $j\ge2$ has $h_j\le2\log_2(R(m-1))$; for $m=2$ the two phases are proportional on $W$. If $\psi_j\overline{\psi_1}$ is real, $h_j$ is the rank of the bilinear form of its quadratic part and $\psi_j\propto\psi_1$ on a subflat of $W$ of codimension $\le h_j+1$.

## Description

NORM-BASED. Multiply by $\overline{\psi_1}$ and average; $|\mathbb E_Wi^a|$ is the overlap of two stabilizer states, which is $0$ or a power of $2^{-1/2}$. The real-ratio clause uses the normal form $q=\sum_{k\le r}y_{2k-1}y_{2k}+\lambda(y)$; for $\mathbb Z_4$ ratios the analogous codimension statement is only sketched in the route file.

It describes the cancelling alternative of the flat dichotomy [[S35660]]: exact cancellation of high-dimensional terms on a flat is, weighted by coefficients, an alignment of the dominant term with a partner on a subflat of codimension $O(\log K)$. Multi-term analogue of [[S34552]](b). It bounds no dimension (padding and staircases are aligned clusters of every dimension).

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.5 (Lemma 1.10).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/16-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
