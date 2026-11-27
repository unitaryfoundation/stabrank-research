---
id: S37913
aliases: [S37913]
kind: theorem
title: the relative sharing law SH(theta) (S37665) implies the absolute sharing law SH-abs (S37911) with every eps < theta - 4/5, via the second layer n^(6/5)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37385, S0004]
assumes: [S37665]
concludes: [S37911]
related: [S37666, S37912, S37910]
proofs: [attacks/round57-layer-three/08-referee-01.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, product, sharing, reduction]
lean:
statement_sha: 7c14c3195a17141d
---

## Statement

If [[S37665]] holds with $\theta\in(\frac45,1]$ and $c_0>0$, then for every $\epsilon\in(0,\theta-\frac45)$ there is $b_0$ such that [[S37911]] holds with $\epsilon$, constant $1$ and this $b_0$.

## Description

Reduction card. For $b\ge8$ and $\lceil b/2\rceil\le a\le b$ we have $4\le a\le b$, so S37665 gives an optimal decomposition and a pair map on the $W$-block killing $\ge c_0a^{\theta-1}\chi(D^b_2)$ terms. As $a\le b$ and $\theta\le1$, $a^{\theta-1}\ge b^{\theta-1}$; [[S37385]] gives $\chi(D^b_2)\ge b^{6/5}2^{-C\sqrt{\log b}}$. So the kill count is $\ge c_0b^{\theta+1/5}2^{-C\sqrt{\log b}}\ge b^{1+\epsilon}$ once $b$ is large, since $\theta+\frac15>1+\epsilon$. The converse is not known and is not expected to be cheap: if $\chi(D^b_2)$ is near $b^2$ (S0338), S37665 asks for about $b^{1+\theta}$ kills per pair map while S37911 asks for $b^{1+\epsilon}$. So S37911 is the weaker open target with the same consequence ([[S37912]]: S0622 at $k=3$); S37665 also reaches S0622 through [[S37666]], [[S37910]] and [[S37660]].

## Evidence

`attacks/round57-layer-three/08-referee-01.md`, Section 1.3.

## History

- 2026-11-23 created in round 57 by the referee of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
