---
id: S42096
aliases: [S42096]
kind: theorem
title: HALF implies the T-count of every ball-supported synthesis is at least 2(K - t) - O(eps K), so under HALF the ball-supported route of S42084 needs eps < 0.00055655 and tau in (1.6017, 1.6416)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-cost
uses: [S42094, S42088, S42089, S42163]
related: [S42084, S42085, S42095, S42091, S42260]
proofs: [attacks/auto-S42094-half-cost/README.md#01-half-k6]
referees: [attacks/auto-S42094-half-cost/referees.md#03-referee-s42096]
tags: [T-count, barrier, reduction]
statement_sha: 11dad50981dedd47
---

## Statement

Let $1\le t\le K/2$ and $\psi=\sum_{j=1}^R\psi_j$, where each $\psi_j$ is an output on at most $n$ copies of $|T\rangle$ (Clifford gates, stabilizer ancillas and Pauli postselections, as in [[S42089]]) with $\mathrm{supp}\,\psi_j\subseteq\{x:|x|\le t\}$, and $|\mathrm{supp}\,\psi\cap\{|x|=t\}|\ge2^{-e}\binom Kt$ with $2^{2t}<2^{-e}\binom Kt/R$. If every $\psi_j$ satisfies the conclusion of [[S42094]] (in particular, if [[S42094]] holds), then
$$n\ \ge\ 2\Big(K-t-\frac{e+\log_2R+\log_2(t+1)}{\log_2(K/(K-t))}\Big).$$
Consequently, if [[S42094]] holds, every family as in [[S42084]] whose summands are supported in $B(K,t_K)$ has $\tau\ge2(1-\rho)-2\varepsilon/\log_2(1/(1-\rho))\ge1.60528021-6.3056702\,\varepsilon$ (with $\rho=\alpha\theta$ as in [[S42163]] and $0\le\varepsilon<0.3$), and together with $0.014\tau<0.02298134-\varepsilon$ this forces $\varepsilon<0.00055655$.

## Description

The proof does not look inside the synthesis. Some summand fills the top layer up to a factor $R$. Its affine hull therefore has codimension $O(\varepsilon K)$, by the density count in the proof of [[S42089]] (3). HALF then puts an affine subspace of codimension at most $n/2$ in that hull inside the support, and an affine subspace inside the ball has dimension at most $t$ ([[S42088]] (1)).

The point is that this covers syntheses whose branches interfere. For those, only the nullity bound $\tau\ge0.8026-3.153\varepsilon$ of [[S42089]] is known; the circuit models of [[S42091]] and the gadget circuits of pull request 79 are confined to the same window by direct arguments. The unconditional case $n\le6$ is [[S42095]], which is trivial asymptotically.

So [[S42094]] together with a yes to [[S42084]] (through ball-supported summands) leaves only $\varepsilon<0.00056$. A counterexample to [[S42094]] is the kind of gadget a yes would need. Not covered: summands that leave the ball and cancel outside it, as in [[S42089]].

## Evidence

`attacks/auto-S42094-half-cost/README.md#01-half-k6`, sections Theorem and Corollary.

## History

- 2026-12-02 Proved by agent B (round `attacks/auto-S42094-half-cost`), conditional on [[S42094]]; awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42094-half-cost/referees.md#03-referee-s42096`), fresh-context subagent given the Statement, the proof and the cards used: Correct (as an implication from [[S42094]]). Outputs on $n$ copies are postselected-Clifford images; pigeonhole, the $2^{2t}$ exclusion, the density count, HALF at a support point, [[S42088]] (1) and the parity step hold; constants recomputed ($6.30567018$ rounded up, threshold $0.00055654885$, $h(\rho)-2\rho=0.3219>0.3$). Minor remarks applied outside the Statement: the range of $\tau$ is $(1.60177,1.64152)$, with lower end $1.6053$ only at $\varepsilon=0$ (title and proof file corrected); the $\psi_j$ are $K$-qubit vectors; [[S42094]] is applied with $k=n$ (or the summand's own $n_j\le n$). Status set to refereed.
