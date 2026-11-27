---
id: S34464
aliases: [S34464]
kind: theorem
title: pencil blocks - a robust family for W_a containing a point mass in the span of the rest gives lambda^(2) <= (|M| - 1/2)/a; triple blocks with a top family cost at least 2l + ceil((l+k)/2)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0030, S33862, S34460]
related: [S0319, S34462, S34463]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [W-state, robust-rank, upper-bound, barrier]
lean:
statement_sha: ce53e189dd7d764c
---

## Statement

- (a) Let $S$ be stabilizer states on $a$ qubits and $J$ a vector with $\mathbf 1_{E_a},J\in\operatorname{span}S$, such that for each $s\in S$ some $\gamma_s$ has $\mathbf 1_{E_a}+\gamma_sJ\in\operatorname{span}(S\setminus s)$. Then $\chi^{(2)}(W_{la})\le l|S|+\chi(J^{(l)})$, where $J^{(l)}$ is the sum of copies of $J$ on $l$ disjoint blocks. In particular, if $M$ is $2$-admissible for $W_a$ and contains $\delta_x$ with $\delta_x\in\operatorname{span}(M\setminus\delta_x)$, then $\chi^{(2)}(W_{la})\le l(|M|-1)+\lceil l/2\rceil$ and $\lambda^{(2)}\le(|M|-\frac12)/a$.
- (b) For odd $a$, $(S,\delta_p)$ as in (a) with $|S|=\frac{a+1}2$ exists iff $W_a$ has a $2$-admissible family of size $\chi(W_a)+1$ containing $\delta_p$; by [[S34462]] this happens for no odd $a\ge5$.
- (c) Split $[b]$ into $l$ triples (with the states $u_g,w_g$ of [[S34463]] exporting the points $p_g$) and $k$ anchors $F_0$. If a family $N$ satisfies (i) for each $n\in N$ some $\mathbf 1_{F_0}+\sum_gc_g\delta_{p_g}\in\operatorname{span}(N\setminus n)$, and (ii) for each $g$ and $\sigma=\pm1$ some such vector with $c_g=\sigma$ lies in $\operatorname{span}N$, then $\{u_g,w_g\}_g\cup N$ is $2$-admissible for $W_b$. Every such $N$ has $|N|\ge\lceil(l+k)/2\rceil$.

## Description

Line 59, Theorem 6, Proposition 7, Lemma 9. With $a=3$, $S=\{u,w\}$, $J=\delta_{111}$, (a) gives slope $\frac56$, the $R$-side of [[S0319]]. By (c), triple blocks without anchors cannot beat $\frac56$. Anchors help at small $b$ ([[S34463]]: $W_7$). A point pencil with $|M|=\chi(W_a)+2$ at odd $a\ge7$ would give $\lambda^{(2)}\le\frac{a+4}{2a}<\frac56$; none is known.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Sections 1.3, 1.5.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
