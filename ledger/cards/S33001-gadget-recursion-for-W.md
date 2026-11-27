---
id: S33001
aliases: [S33001]
kind: theorem
title: gadget recursion - an (a,b,D)-gadget gives optimal decompositions of W_(a^H) with o(m) terms of dimension below D
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S32865, S32869, S33000, S33003, S33004]
proofs: [attacks/round52-first-rungs/09-w-stability-proof.md]
referees: [attacks/round52-first-rungs/22-referee-09.md]
superseded_by:
tags: [W-state, structure, stability, construction]
lean:
statement_sha: 93ec45cf9192a744
---

## Statement

Let $a>b\ge0$, $a\equiv b\pmod2$, $D\ge0$, and call an $(a,b,D)$-gadget a set $P\subseteq\mathbb F_2^a\setminus E_a$ of $b$ linearly independent vectors with weights $\lambda_p\in\{\pm1,\pm i\}$ and a set $S$ of $\frac{a-b}2$ stabilizer states on $a$ qubits, each with support of dimension $\ge D$, such that $\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p\in\operatorname{span}S$. If an $(a,b,D)$-gadget exists, then for every $H\ge1$ the state $W_{a^H}$ has a decomposition into $\lceil a^H/2\rceil$ stabilizer states of which at most $\lceil b^H/2\rceil$ have support dimension $<D$; if moreover $a$ is odd, $W_{a^H+1}$ has a decomposition into $\frac{a^H+1}2$ stabilizer states of which at most $\frac{b^H+1}2$ have support dimension $<D$.

## Description

At each level the current remainder is a weighted set of linearly independent points. It is cut into groups of $a$, and each group is moved onto $E_a$ by a CNOT circuit and phase gates, which preserve support dimension. The gadget then replaces the group by $\frac{a-b}2$ terms of dimension $\ge D$ plus $b$ exported points. The exported points stay linearly independent, so the recursion continues. The term count telescopes to $\frac{a^H-b^H}2+\lceil b^H/2\rceil=\lceil a^H/2\rceil$, which is optimal by [[S0030]].

Consequence: for $w<D$, [[S32865]] (every $K$) and [[S32869]] (every $\epsilon$) fail with that $w$, also with span dimension in place of support dimension. Gadgets of unbounded $D$ would refute both conjectures outright, which is question [[S33004]]. An $(a,0,D)$-gadget is an optimal decomposition of $W_a$ with all terms of dimension $\ge D$. Known gadgets: $(4,0,3)$ (Example W4) and $(5,1,4)$, which gives [[S33000]]. Two-term gadgets have $D\le4$ ([[S33003]]).

## Evidence

`attacks/round52-first-rungs/09-w-stability-proof.md`, Section 1.1 (Theorem B, Corollary B1).

## History

- 2026-11-21 created in round 52 by line 09.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/22-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
