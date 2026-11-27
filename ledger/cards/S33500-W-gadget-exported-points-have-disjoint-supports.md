---
id: S33500
aliases: [S33500]
kind: lemma
title: exported points of a W-gadget have pairwise disjoint supports, so b <= s; restricting a coordinate of an exported point gives a gadget with the same number of terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S33001]
assumes: []
concludes: []
related: [S33004, S33504, S0373]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [W-state, structure, gadget]
lean:
statement_sha: 45a32eecf5cd6999
---

## Statement

Let $(P,\lambda,S)$ be an $(a,b,D)$-gadget in the sense of [[S33001]], with $s=\frac{a-b}2$ terms. Then (i) every coordinate $i\in[a]$ satisfies $p_i=1$ for at most one $p\in P$; (ii) every $p\in P$ has odd weight at least $3$, so $b\le s$ and $a\le3s$; (iii) no term of $S$ has support inside $\{x_i=1\}$; (iv) if $p_i=1$ for some $p\in P$, the restrictions of the terms of $S$ to $\{x_i=0\}$ form an $(a-1,b-1,D')$-gadget with exported set $P\setminus\{p\}$, $s$ terms and $D'\ge D-1$.

## Description

Proof of (i): restrict the gadget identity to $x_i=0$ and pair the surviving exported points (with one extra coordinate carrying $\delta_{e_{a+1}}$ when $a$ is odd); [[S0030]] forces at least $b-1$ exported points to survive. (ii) is [[S0316]] applied to the optimal decomposition of $W_a$ or $W_{a+1}$ made of the gadget terms and a pairing. (iii), (iv): the same count holds with equality when at most one exported point is lost, so no restricted term may vanish. Consequence: the slice of the gadget target at $x_i=1$ is always a point $\delta_{e_i}$ or a line $\delta_{e_i}+\lambda_p\delta_p$, the input of [[S33504]]. Example of (iv): the $5$-gadget of [[S33000]] restricted to $x_1=0$ is the $W_4$-block.

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 1.1 (Lemmas 1, 2).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
