---
id: S1921
aliases: [S1921]
kind: theorem
title: a layer decomposition into M independent stabilizer states whose deep pieces have multiplicity at most 2 has M at least N / D_k(a_N - 1 + ceil(5k/2))
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S0100, S0620, S1620, S1920]
related: [S0727, S1621, S1724, S1922, S0442]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [Dicke, exact, 2-adic, multiplicity, lower-bound, general-k, round30]
statement_sha: 67c2beb9cd8ec611
---

## Statement

Let $n\ge k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$. If $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ with linearly independent unit-entry stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$ and every point of $\mathbb F_2^n$ lies in at most two of the $A_l$ with $v_\varpi(b_l)<0$, then
$$M\ \ge\ \frac N{D_k\big(a_N-1+\lceil5k/2\rceil\big)}\ \ge\ \Big(\frac{n-k+1}{k(\log_2n+\frac72)}\Big)^k .$$
In particular, if for some $k\ge3$ and all large $n$ some decomposition of $\mathbf 1_{\Lambda_k}$ with $\chi(D^n_k)$ terms has deep multiplicity $\le2$, then $\chi(D^n_k)\ge n^{k-\epsilon}$ for every $\epsilon>0$ and large $n$.

## Description

[[S1920]] gives presented depth $\le2$, so $\varpi^2\mathbf 1_{\Lambda_k}\in L_S(V)$ for $V=\mathrm{span}(s_l)$, $\dim V=M$, i.e. $e^{\min}(V,\mathbf 1_{\Lambda_k})\le2$; [[S0620]] at $e=2$ gives the first inequality, and the arithmetic of [[S1620]] (Description) at $e=2$ the second. A rank-attaining decomposition has independent pieces, so the last sentence follows. The hop to the goal for deep multiplicity $\le2$ is the depth inequality, giving near-dimension size; for multiplicity $3$ no depth bound exists (sign chains) and the hop is the shadow count [[S1922]]. Reading: every cheap decomposition with independent pieces ($M\le n^{2+\epsilon}$ with $0<\epsilon<k-2$, $k\ge3$, large $n$; or $M<N/D_2(a_N+4)$ at $k=2$) has a point lying in at least three deep pieces. Compare [[S1621]]: depth $\le2$ and deep multiplicity $\le2$ give the same bound, and the second implies the first.

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Theorem 1.2.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 4): [[S1920]] gives $e^{\min}(V,\mathbf 1_{\Lambda_k})\le2$ for the span of the pieces, [[S0620]] with $D_k$ nondecreasing gives the first bound, [[S1620]] at $e=2$ the clean form. Description fix: the "cheap" reading now assumes $0<\epsilon<k-2$ (point-state decompositions have deep multiplicity $0$ and $\binom n3\le n^3$ terms). Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
