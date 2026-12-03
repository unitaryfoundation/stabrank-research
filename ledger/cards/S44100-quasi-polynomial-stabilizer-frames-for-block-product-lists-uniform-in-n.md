---
id: S44100
aliases: [S44100]
kind: theorem
title: quasi-polynomial stabilizer frames for block-product lists, uniform in n - every span of k block-product stabilizer states (blocks of at most b qubits) lies in the span of at most 2^(4 c_b log2(2k) log2(b k c_b log2(2k))) unit block-product stabilizer states with Gram eigenvalues in (1/2, 3/2), c_b = 2^(b+1) + 2; for product states 2^(O(log^2 k)), independent of n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-product-frames
uses: [S0001, S2301, S40887, S43860]
assumes: []
concludes: []
related: [S43742, S43822, S42120, S39565, S43900, S43861, S44101, S44102]
proofs: [attacks/auto-S43742-product-frames/README.md#01-qp-frames]
referees: [attacks/auto-S43742-product-frames/referees.md#03-referee-s44100]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, gram, block-product, NORM-BASED]
lean:
statement_sha: afa6f8b10703ad2a
---

## Statement

Let $b\ge1$, $n\ge0$, and let $\mathfrak B$ be a partition of $[n]$ into nonempty blocks of at most $b$ qubits; block-product stabilizer states, $\theta_b$ and $d_b(k)$ are as in [[S43860]], and $c_b=2^{b+1}+2$. For $k\ge1$ let $M_b(k)$ be the least integer $M\ge2$ with $M\ge2+2\log_2k+2d_b(k)\log_2(bkM+1)$. Let $\phi_1,\dots,\phi_k$ be block-product stabilizer states for $\mathfrak B$ and $V=\mathrm{span}\{\phi_i\}$. Then there is a family $U$ of unit block-product stabilizer states for $\mathfrak B$ with $V\subseteq\mathrm{span}\,U$, every eigenvalue of the Gram matrix $G(U)$ in $(\frac12,\frac32)$, and
$$|U|\le k\,(bkM_b(k)+1)^{d_b(k)}\le2^{M_b(k)/2-1},\qquad M_b(k)\le\big\lceil8c_b\log_2(2k)\log_2\!\big(bkc_b\log_2(2k)\big)\big\rceil.$$
Consequently every $v\in V$ has $\xi(v)\le2|U|\,\|v\|^2$, and $\tau_{\rm stab}(V)\le2|U|$ ([[S40887]]). For $b=1$ (product stabilizer states) $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$. None of these bounds depends on $n$.

## Description

Proof (`README.md#01-qp-frames`).
- **Clustering.** Merge clusters of the list while two of them differ, outside both of their active blocks, on fewer than $M$ blocks. Each merge adds fewer than $M$ active blocks, so a cluster of $c$ states has at most $(c-1)(M-1)$ active blocks.
- **Inside a cluster.** All members agree outside the active blocks. [[S43860]] on those at most $bkM$ qubits gives an orthonormal block-product frame of size at most $(bkM+1)^{d_b(k)}$, with no dependence on $n$.
- **Across clusters.** Frame vectors of two final clusters differ on at least $M$ blocks outside both active sets, so their overlap is at most $2^{-M/2}$: distinct stabilizer rays on a block have overlap at most $2^{-1/2}$.
- **Conclusion.** By Gershgorin, $\|G(U)-I\|<|U|2^{-M/2}\le\frac12$.

NORM-BASED.

What it says. This is the frame conjecture HF ([[S43742]]) for block-product lists, with a quasi-polynomial bound in place of a polynomial one. It is the case $a=2$ of the weaker conjecture HF_qp ([[S44101]]), which reaches [[S39565]] and the goal by [[S44102]].

The point is uniformity in $n$. [[S43860]] alone gives $(n+1)^{c_b\ln k}$, and even $|0^n\rangle,|{+}^n\rangle$ need $n+1$ orthonormal frame vectors. Here the pair is its own frame.

For capture of $T^{\otimes n}$ the $n$-dependent bound of [[S43861]] is stronger. This card concerns the frame question only. General lists remain open: the clustering needs a product structure shared by the whole list, and [[S43900]] shows that lists without heavy Paulis are far from one.

## Evidence

`attacks/auto-S43742-product-frames/README.md#01-qp-frames`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 130), status proved.
- 2026-12-03 refereed by a fresh-context referee (`referees.md#03-referee-s44100`): Correct, no required fixes, all constants recomputed. Optional fixes applied: unit letters, the wording of (F1), the deduplication step dropped (proportional states merge at once), "at most" in the Description, and S44101 and S44102 added to `related`. Status refereed.
