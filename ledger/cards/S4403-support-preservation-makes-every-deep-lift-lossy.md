---
id: S4403
aliases: [S4403]
kind: theorem
title: under support preservation every deep two-strand lift in V is lossy - chi(c) < 4L+2 for every gamma
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0921, S1320, S1541, S1542, S3720, S4291, S4292, S4294]
assumes: []
concludes: []
related: [S2283, S3733, S4295, S1546, S1322]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q17.md]
superseded_by:
tags: [lossless-lifts, two-strand-chain, vertical-fiber, round38]
lean:
statement_sha: 59237afe6dea8d02
---

## Statement

In the setting of [[S4292]], assume (S), and let $d$ be the integer of [[S4294]]. If $d=0$ or $d+\delta\ge3$, then $c(x)\in\{0\}\cup\mu_4\varpi^d$ for all $x$ and $\chi(c)\le2L+3$. If $d=\delta=1$, then $\chi(c)\le2L+5$ for $L\ge2$ and $\chi(c)\le5$ for $L=1$. In particular $\chi(c)<4L+2$ in every case, whatever the value of $\gamma$.

## Description

Strengthens [[S4295]], which needs $\gamma\in\mu_4$. On a point of level $j$ the fibre of $\tilde t$ is a combination of at most two lifted pieces, with coefficients of depth $e=\delta+2(L-j-1)+d$ (at the leaf, $\delta+d$). When $e\ge3$, [[S3720]] on the common fibre makes the two phases proportional, so the fibre is $0$ or all of $F(x)$, and $c(x)$ has modulus $2^{d/2}$. The case $d=0$ is [[S1542]]. Only $d=\delta=1$ leaves points with $e=2$, handled by a direct argument, and the block count still stays below $M$.

Consequence: a lift in $V$ of a deep $c$ with $\chi(c)=M$ must violate (S). So the sealed clauses (1), (2) of [[S2283]] hold under (S) without their hypotheses on $\gamma$, and all that is missing is the exclusion of non-preserving lifts.

## Evidence

`attacks/round38-prove/P09-note.md`, section S4403.

## History

- 2026-10-31 created in round 38 by agent P09.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q17.md`): Correct. Local forms, equal valuations, rule (R), the $e=2$ dichotomy and both block counts rechecked, with $L=1$, $L=2$, $\gamma=0$. Cases $d=0$, $d+\delta\ge3$, $d=\delta=1$ are exhaustive. |
- 2026-10-31 Partial result on S2283, S3733: under (S) every deep lift is lossy. attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
