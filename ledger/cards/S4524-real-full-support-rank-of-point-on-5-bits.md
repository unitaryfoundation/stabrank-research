---
id: S4524
aliases: [S4524]
kind: proposition
title: the real full-support rank of the point indicator on F_2^5 is at least 6
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S1481, S4522]
assumes: []
concludes: []
related: [S0425, S2162, S4523]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T15.md]
superseded_by:
tags: [exact, small-n, real-phases, round39]
lean:
statement_sha: 9a3632d0e326cd13
---

## Statement

$\delta_0$ on $\mathbb F_2^5$ is not a linear combination of at most $5$ real quadratic phases $(-1)^{q(x)}$.

## Description

A real decomposition with $s\le5$ independent terms has coefficients $c=M^{-1}e_0$ for a $\pm1$ matrix $M$. Since $2^{m-1}$ divides an $m\times m$ $\pm1$ determinant, and Hadamard's bound gives $|\det M|\le48$ at $s=5$ and $\le16$ at $s=4$, we get $v_2(c_j)\ge-2$. So the depth is at most 4, while S1481 needs depth at least $5$. The case $s\le3$ is S4522. The upper bound is $8$; the values $6,7$ are open.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Lemma 2.2(b), Corollary 2.3.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T15.md`): Correct. Minimal real decomposition: $\pm1$ determinants and cofactors give $v_2(c_j)\ge-2$ at $s=4,5$, so $D\le4<5$ against S1481. $s\le3$ is excluded by S4522. |
- 2026-10-31 With S4532, restriction gives $E(5)\le7$ with real phases, so the real rank at $n=5$ lies in $\{6,7\}$.
- 2026-10-31 Closed by S4575: the real rank of $\delta_0$ is exactly 7 at $h=5$ and $h=6$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
