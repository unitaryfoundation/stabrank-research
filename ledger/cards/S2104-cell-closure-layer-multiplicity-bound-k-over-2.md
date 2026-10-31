---
id: S2104
aliases: [S2104]
kind: theorem
title: cell-closure layer bound - any layer decomposition satisfies ((n-k+1)/(k(log2 n + (e(mu)+5)/2)))^k <= M + |H_mu| + mu binom(M, <= mu), forcing deep multiplicity >= k/(2+eps)
status: deprecated
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0004, S0041, S0100, S0620, S1620, S2102]
related: [S1724, S1921, S1922, S1925, S1926, S1927, S0045, S2105, S2106, S2144, S2145, S2260, S2263]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]
superseded_by: S4196
tags: [Dicke, layer, multiplicity, cells, lower-bound, general-k, round30]
statement_sha: d6e227d2a2edbcfe
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ on $n\ge k\ge2$ qubits ($b_l\in\mathbb Q(i)$, unit-entry stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$, not necessarily independent), let $W=\{l:v_\varpi(b_l)<0\}$, let $\mu\ge0$ be an integer, and let $H_\mu=\{x\in\mathbb F_2^n:\#\{l\in W:x\in A_l\}>\mu\}$. Put $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, and $\bar e(\mu)$ as in [[S2102]] ($\bar e(0)=\bar e(1)=0$, $\bar e(2)=2$, $\bar e(3)=3$, $\bar e(4)=4$, $\bar e(\mu)=s(\mu)$ for $\mu\ge5$). Then
$$\Big(\frac{n-k+1}{k\,(\log_2n+\frac{\bar e(\mu)+5}2)}\Big)^k\ \le\ \frac{\binom nk}{D_k\big(a_N-1+\lceil\frac k2(\bar e(\mu)+3)\rceil\big)}\ \le\ M+|H_\mu|+\mu\sum_{j=1}^\mu\binom{|W|}j\ \le\ M+|H_\mu|+\mu\sum_{j=1}^\mu\binom Mj .$$
Consequently, if $k\ge3$, $0<\epsilon<k-2$, $M\le n^{2+\epsilon}$ and $|H_\mu|\le\frac12\big(\frac{n-k+1}{k(\log_2n+(\bar e(\mu)+5)/2)}\big)^k$, then
$$\mu\ \ge\ \frac{k}{2+\epsilon}-o(1)\qquad(n\to\infty).$$
In particular, at $k=5$ ([[S0045]]), for every $0<\epsilon<1/2$ and all large $n$, every decomposition of $\mathbf 1_{\Lambda_5}$ with $M\le n^{2+\epsilon}$ terms has at least $\frac12\big(\frac{n-4}{5(\log_2n+7/2)}\big)^5$ points lying in at least $3$ deep pieces.

## Description

Improves [[S1724]] and [[S1922]] by eliminating the multiplicative ladder factor $(4\lfloor n/2\rfloor+5)^\mu\approx(2n)^\mu$. Proof: instead of reducing the exponent to $0$ via Dickson ladders and invoking the depth-$0$ shadow bound [[S0060]], apply the $n$-free truncated cell closure [[S2102]](b), which gives a stabilizer-spanned $V'\ni\mathbf 1_{\Lambda_k}$ of dimension $\le M+|H_\mu|+\mu\sum_{j=1}^\mu\binom{|W|}j$ with $e^{\min}(V',\mathbf 1_{\Lambda_k})\le\bar e(\mu)$, and then apply the layer depth inequality [[S0620]] (with [[S1620]]'s arithmetic) at depth $\bar e(\mu)$. Because [[S0620]] absorbs bounded depth $\bar e(\mu)$ additively inside $D_k(a_N-1+\lceil\frac k2(\bar e(\mu)+3)\rceil)$, no power of $n$ multiplies $\binom{M}{\le\mu}$.

Reading: for $M\le n^{2+\epsilon}$ the forced deep multiplicity on $\Omega((n/\log n)^k)$ points rises from $k/(3+\epsilon)-o(1)$ ([[S1922]]) to $k/(2+\epsilon)-o(1)$, and the layer threshold for bounded deep multiplicity $\le\mu_0$ to imply the goal drops from $k>3\mu_0$ ([[S1926]], [[S1927]]) to $k>2\mu_0$ ([[S2105]], [[S2106]]). At $k=5$, $\mu=2$ is now excluded for cheap decompositions without assuming linear independence of the deep pieces (compare [[S1921]]).

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 4.1 (Theorem 4.1, Corollary 4.2).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): application of S2102(b) to 1_{Lambda_k} and asymptotic multiplicity bound verified; upgraded with V^acell bounds in S2263. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Overclaimed. At $\mu=4$ a non-flat $|T|=4$ cell gives only $s(4)=5$, not $\bar e(4)=4$, because the cutoff is not the true multiplicity. Every other $\mu$ and the Consequence stand. |
- 2026-10-30 Referee N41, Overclaimed at $\mu=4$: cutoff cells give only $s(4)=5$. S4196 has exponent 5 there, otherwise unchanged. attacks/round36-referee/Y3-report.md.
