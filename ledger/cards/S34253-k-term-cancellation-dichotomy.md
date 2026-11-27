---
id: S34253
aliases: [S34253]
kind: theorem
title: k-term cancellation dichotomy - vanishing on a large flat inside all supports forces two terms to share a large group of non-diagonal stabilizers; Warning density bound
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S2385, S34106, S34251, S34252, S34255]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [structure, junk, rigidity, NORM-BASED]
lean:
statement_sha: a42c17f16636dad1
---

## Statement

Let $s_1,\dots,s_k$ ($k\ge2$) be stabilizer states, $c_j\ne0$, and $B$ a flat of dimension $D$ contained in every support. (a) If $\sum_jc_js_j$ is not identically $0$ on $B$, it is nonzero on at least $2^{D-3(k-1)}$ points of $B$. (b) If $\sum_jc_js_j$ vanishes on a flat $B'\subseteq B$, then two of the $s_j$ have common stabilizers whose $X$-parts span a space of dimension at least $\dim B'-\Delta-2\log_2(k-1)$, where $\Delta=\max_{j\ne j'}\dim(A_{s_j}\cap A_{s_{j'}})-\dim B'$. (c) If $\sum_jc_js_j$ vanishes on all but $\theta|B|$ points of $B$ with $\theta<\frac1k$, the conclusion of (b) holds with $B$ in place of $B'$ and $2\log_2\frac{k-1}{1-k\theta}$ in place of $2\log_2(k-1)$.

## Description

(a) is Warning's second theorem: the nonzero set is a union of fibres of the normal-form data $(L_j,q_j)_{j\ge2}$ of the ratios $s_j/s_1$, each fibre cut out by $k-1$ affine and $k-1$ quadratic equations. (b), (c) are NORM-BASED: pair the relation with the term of largest coefficient; the inner products of phase functions on a flat are $0$ or $2^{-\rho/2}$ ([[S34250]]), so some partner has invariance codimension $\rho\le2\log_2\frac{k-1}{1-k\theta}$ on the flat; an invariance on a subflat of codimension $c'$ in $A_{s_j}\cap A_{s_{j'}}$ extends to one on the whole intersection after losing at most $c'$ dimensions (the polar form maps it into a $c'$-dimensional annihilator), and [[S34250]](a) turns it into common stabilizers. Without the lift nothing global follows: $s-Z_1s$ vanishes on $\{x_1=0\}$.

Sharp at $k=2$: a hyperbolic quadric ratio of rank $D_F$ vanishes on a flat of dimension $D_F/2$ ($\Delta=D_F/2$) with no common non-diagonal stabilizer. The dichotomy asked for in round 52 wave 4 (line 52): cancellation on a flat larger than $\Delta+2\log_2(k-1)$ is aligned; below that it is thin, and at $k=2$ thin means a full-rank quadric (the tile of [[S0312]]). [[S2385]] (proved, unrefereed) has the stronger density bound $\frac3{4^k-1}$ in place of $2^{-3(k-1)}$.

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.4 (Theorem 1.6, Corollary 1.7).

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
