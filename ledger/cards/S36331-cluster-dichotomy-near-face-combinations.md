---
id: S36331
aliases: [S36331]
kind: theorem
title: cluster dichotomy - k near partners of t give rate (k+1)/2 or rate (k+1)/(D0 + log2(k+1) + 3), so faces of a maximal term cancelled by any combinations of near terms give rate at least 3/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S36330, S36091, S36092, S35821]
assumes: []
concludes: []
related: [S36093, S36094, S36173, S36240]
proofs: [attacks/round54-second-layer/17-rate-above-one.md]
referees: [attacks/round54-second-layer/19-referee-17.md]
superseded_by:
tags: [W-state, product, group-move, Lagrangian, cancellation, rate, second-layer]
lean:
statement_sha: 949758fc91138c27
---

## Statement

Let $T$ be a decomposition of $W_a\otimes W_b$ (nonzero coefficients $c_u$, pairwise non-proportional terms), $t\in T$, $B$ a block, $p=\dim\pi_B(A_t)$, $\delta$ the Lagrangian distance of [[S36330]], and $U\subseteq T\setminus\{t\}$ with $k=|U|\ge1$, $A_t\cap A_u\ne\emptyset$ and $\delta(t,u)\le D_0$ for all $u\in U$.
(i) If $k(D_0+1)\le p-2$, then $|T|\ge k+1+\gamma'$, where $\gamma'$ is $\gamma$ with $B$ shrunk by $2$.
(ii) If $D_0+\lceil\log_2(k+1)\rceil+2\le p$, then $|T|\ge k+1+\gamma''$, where $\gamma''$ is $\gamma$ with $B$ shrunk by $D_0+\lceil\log_2(k+1)\rceil+2$.
(iii) Suppose $t$ has maximal support dimension in $T$, $p\ge\max(4,4(D_0+3)^2,D_0+\lceil\log_2|T|\rceil+3)$, $I_B\subseteq B$ is a set of $p$ coordinates independent on $A_t$, and for every pair $i\ne j$ in $I_B$ there is $S_{ij}\subseteq T\setminus\{t\}$ with $\big(c_tt+\sum_{u\in S_{ij}}c_uu\big)\big|_{A_t\cap\{x_i=x_j=1\}}\equiv0$ and $\delta(t,u)\le D_0$, $A_u\cap A_t\cap\{x_i=x_j=1\}\ne\emptyset$ for $u\in S_{ij}$. Then $U=\bigcup S_{ij}$ has $|U|\ge2$ and $T$ admits a move on $B$ removing $q$ coordinates and at least $\frac32q$ terms, for some $q\ge2$.

## Description

(i) [[S36091]] gives a common Pauli on a subspace of codimension $\le\sum(\sigma_u+e_u)\le k(D_0+1)$, with two ones in $B$; then [[S35821]]. (ii) is [[S36330]] with a cluster. (iii): one partner cannot serve all faces of a maximal term ([[S36092]](a)), so $|U|\ge2$; small $U$ use (i), large $U$ use (ii) (rate $\frac{k+1}{D_0+\log_2(k+1)+3}\ge\frac32$ once $k>2D_0+2\lceil\log_2(D_0+2)\rceil+8$). This extends the model move [[S36092]] (each face cancelled by a single cut partner; such partners have $\delta\le8$) to faces cancelled by arbitrary combinations, provided every cancelling term is within Lagrangian distance $D_0=O(\sqrt p)$ of $t$: gap G1 is closed for near pieces. Unlike the cut model (rate unbounded by Ramsey, referee 16 of line 10), a fixed near family can serve every face (padding $t=t\mathbf 1_{x_c=0}+t\mathbf 1_{x_c=1}$, rate exactly $\frac32$). Bounded near families are global paddings: the common group makes the cancelling functions invariant, so they cancel $t$ on all of $A_t$ at most faces. Open: pieces far from $t$ (middle class of [[S36093]], far super-aligned pieces). Part (i) and (iii) depend on [[S36091]], unrefereed when this card was written.

## Evidence

`attacks/round54-second-layer/17-rate-above-one.md`, Section 1.3 (Theorem C, Corollary C', remark).

## History

- 2026-11-22 created in round 54 by line 17.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
