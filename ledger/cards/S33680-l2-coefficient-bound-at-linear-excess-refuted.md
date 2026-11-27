---
id: S33680
aliases: [S33680]
kind: theorem
title: refutation of S33538 - at linear excess, decompositions of W_m can force unbounded l2 coefficient mass while keeping linearly many dimension-1 terms
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S4532]
assumes: []
concludes: []
related: [S33538, S33536, S33537, S33531, S33122, S0039]
proofs: [attacks/round52-first-rungs/35-referee-30.md]
referees: []
superseded_by:
tags: [W-state, NORM-BASED, counterexample, stability]
lean:
statement_sha: 851a78c123af79d2
---

## Statement

For every $\epsilon>0$ and $C>0$ there is $m_1$ such that for every even $m\ge m_1$ there is a set $S$ of stabilizer states on $m$ qubits with the following properties: $|S|\le(\frac12+\epsilon)m$; $W_m\in\operatorname{span}S$ and no proper subset of $S$ has $W_m$ in its span; at least $(\frac12-\epsilon)m$ elements of $S$ have support of dimension $1$; and every family of coefficients with $W_m/\|W_m\|=\sum_{t\in S}\hat c_t\,t/\|t\|$ satisfies $\sum_t|\hat c_t|^2>C$. In particular the conjecture S33538 is false.

## Description

NORM-BASED. Counterexample to the linear-excess $\ell^2$ form (L2$_\epsilon$) of line 30. Construction: take the pairing decomposition of $W_m$ and replace $r=\lfloor\epsilon m/(7^k-1)\rfloor$ pairing states $p_i$. Each is written as $(|01\rangle+|10\rangle)_{\pi_i}\otimes\delta_0^{(Q)}\otimes|0\rangle$ on a fixed set $Q$ of $6k$ coordinates taken from the pairs that are kept. Then $\delta_0^{(Q)}$ is expanded in a minimal subfamily of the $7^k$ tensor phases of [[S4532]]. The supports of the replacement families are pairwise disjoint and disjoint from the kept pairings. So every representation restricts, on each family, to a representation of $m^{-1/2}(\delta_{e_{2i-1}}+\delta_{e_{2i}})$ by at most $7^k$ states of dimension $6k+1$. Cauchy–Schwarz then forces $\ell^2$ mass $\ge\frac2m(64/7)^k$ per family, hence $\ge\epsilon(64/49)^k$ in total once $m\ge2(7^k-1)/\epsilon$ (and $m\ge9k$, so that $Q$ fits). Choose $k$ with $\epsilon(64/49)^k>C$. One may assume $\epsilon\le1$, since larger $\epsilon$ follows from $\epsilon=1$.

The set is minimal, hence linearly independent, so the representation is unique. It satisfies WM ([[S33122]]), since linearly many pairings remain. So (L2$_\epsilon$) is strictly stronger than WM and false. The reduction S33536(b) is a true implication from a false hypothesis. The bounded-excess form [[S33537]] is not affected: at fixed excess, the same pump adds $O(1/m)$. Any linear-excess coefficient hypothesis must tolerate $\Theta(\epsilon m)$ terms that carry unbounded $\ell^2$ mass but only $O(\epsilon7^{-k})$ of the overlap with $\hat W$.

## Evidence

`attacks/round52-first-rungs/35-referee-30.md`, Section 1.5 (construction, disjointness, Cauchy–Schwarz, minimality). Input identity: [[S4532]] (refereed).

## History

- 2026-11-22 created in round 52 (wave 3) by referee line 35 (check of line 30).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
