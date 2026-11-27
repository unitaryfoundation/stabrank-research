---
id: S33866
aliases: [S33866]
kind: proposition
title: P_0(4,b) >= ceil(b/2) + 2 for b >= 5, so P_0(4,5), P_0(4,6) >= 5 by hand; a five-term product decomposition at b in {5,6} has five L-factors in general position in a 3-dim subspace through W_4
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33590, S33594, S33865]
related: [S0339, S0317, S33090, S32941, S33867, S33869, S33870]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, product-class, exact-values, lower-bound]
lean:
statement_sha: 97c92b11d3deafa2
---

## Statement

Let $P_0(a,b)$ be the least number of products of stabilizer states whose span contains $W_a\otimes W_b$ ([[S33590]]). For $b\ge5$:
- (a) $P_0(4,b)\ge\lceil b/2\rceil+2$.
- (b) If $b\in\{5,6\}$ and $\sum_{j=1}^5c_ju_j\otimes v_j=W_4\otimes W_b$ with stabilizer states $u_j$ in the odd sector of $4$ qubits, then the $u_j$ are pairwise non-proportional, any three are linearly independent, and they span a $3$-dimensional subspace containing $W_4$. The $v_j$ span a $3$-dimensional space.
- (c) $P_0(4,5)\le6$ and $P_0(4,6)\le6$.

## Description

Line 41, Proposition 6.

(a) is hyperplane counting on the $W_4$ side. Any $|T|-\lceil b/2\rceil+1$ terms have $L$-factors spanning a space containing $W_4$, and [[S33865]] (at most two states per plane through $W_4$) excludes $|T|\le\lceil b/2\rceil+1$. It improves the additive bound [[S0317]] by one at $b=5,6$, by hand; the computation cards give $\gamma(4,5)\ge5$ for all terms. Only $b\in\{5,6\}$ is new. From $b=7$ on, the bound $P_0(4,b)\ge\frac{14}{11}\lceil b/2\rceil$ matches or beats it; that bound follows from [[S32941]] by monotonicity in $a$.

(b) adds Sylvester's inequality $\operatorname{rank}\Lambda+\operatorname{rank}M\le|T|+1$ (as in [[S33090]]) and $\chi(W_b)=3$.

(c) comes from the pair product and from $W_5=W_3\otimes|00\rangle+|000\rangle\otimes W_2$.

So the finite lemma L5 (no $3$-dimensional subspace through $W_4$ holds five stabilizer states in general position; [[S33867]], [[S33868]]) gives $P_0(4,5)=P_0(4,6)=6$ ([[S33870]]). That is the product-class form of [[S0339]] at the open cell $(4,6)$.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.4 (Proposition 6 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
