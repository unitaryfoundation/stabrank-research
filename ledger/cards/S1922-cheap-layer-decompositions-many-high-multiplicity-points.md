---
id: S1922
aliases: [S1922]
kind: theorem
title: exceptional-set form of the multiplicity bound - chi_R of the layer is at most M + |H_mu| + (4 floor(n/2)+5)^mu binom(M, <= mu), H_mu the points in more than mu deep pieces
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0060, S0820, S0821, S0822, S1722]
related: [S1724, S1726, S0054, S0621, S0740, S1921, S1925]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md, attacks/round36-referee/referee-N41.md]
superseded_by:
tags: [layer, multiplicity, integral-rank, shadow, round30]
statement_sha: 77177cdbcc74199c
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ on $n\ge k\ge2$ qubits ($b_l\in\mathbb Q(i)$, unit-entry stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$, not necessarily independent), let $\mu\ge0$ be an integer and $H_\mu=\{x:\#\{l:x\in A_l,\ v_\varpi(b_l)<0\}>\mu\}$. Then
$$\Big(\frac{n-k+1}{k(\log_2n+2)}\Big)^k\ \le\ \chi_R(\mathbf 1_{\Lambda_k})\ \le\ M+|H_\mu|+(4\lfloor n/2\rfloor+5)^{\mu}\sum_{j=1}^{\mu}\binom Mj .$$
Consequently, if $k\ge3$, $0<\epsilon<k-2$, $M\le n^{2+\epsilon}$ and $|H_\mu|\le\frac12(\frac{n-k+1}{k(\log_2n+2)})^k$, then $\mu\ge\frac k{3+\epsilon}-o(1)$ as $n\to\infty$.

## Description

Strengthens [[S1724]] (which has $\mu$ = the maximum over all points and all pieces) in two ways: only the deep pieces count (this is [[S1723]](b)), and a set of exceptional points of high multiplicity costs only one point state each. Proof: the shallow pieces are an $R$-combination of $\le M$ states, so $t_W=\sum_{v(b_l)<0}b_ls_l$ is integral, lies in the deep span and is constant on its atoms ([[S1722]]). Atoms with more than $\mu$ pieces lie in $H_\mu$. Off $H_\mu$ the inclusion-exclusion for an atom only involves intersections of $\le\mu$ pieces, so the truncated sums (each quadric level set on a flat expanded by the ladder [[S0822]], $(4\lfloor n/2\rfloor+5)^{|T'|}-1$ states per intersection $T'$, as in S1722) agree with the atom indicators off $H_\mu$; the error is integral and supported on $H_\mu$. Lower bound: $\chi_R\ge\rho_2$ ([[S0821]](ii)) and $\rho_2\ge N/D_k(a_N+k)$ ([[S0060]]) with $D_k(T)\le(T+k)^k/k!$, $N\ge(n-k+1)^k/k!$, $a_N\le k\log_2n$. The restriction $\epsilon<k-2$ is needed: it excludes $\mu=0$ (which gives only $L/2\le M$, $L$ the left side of the display); without it the decomposition of $\mathbf 1_{\Lambda_3}$ into $\binom n3\le n^3$ point states ($\mu=0$, $H_0=\emptyset$) would contradict the clause at $k=3$, $\epsilon=1$. Reading: a cheap decomposition ($0<\epsilon<k-2$) has at least $c_k(n/\log n)^k$ points in more than $\frac k{3+\epsilon}-1$ deep pieces (not only one point), and a set of $O_k(n^{k-1})$ exceptional points, as in packings ([[S1925]]), is harmless. The off-layer remark of the route file shows the exceptional points cannot be forced onto $\Lambda_k$ by this count. The method stops at $\mu\approx k/3$: forcing $\mu\to\infty$ at fixed $k$ needs the multiplicity form [[S1726]].

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Theorem 1.3, Corollary 1.4, Section 4.3.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct after fix by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 2). The Statement was corrected before the first build: the Consequence clause now assumes $0<\epsilon<k-2$ (without it the point-state decomposition of $\mathbf 1_{\Lambda_3}$, $\mu=0$, refutes it at $\epsilon=1$); the Description reading carries the same restriction. Re-derived: integrality of $t_W$ (so S1723(b) counts the deep web only, for integral targets), the truncated inclusion-exclusion off $H_\mu$, the S1722 count per intersection, the shadow lower bound S0821(ii) + S0060 and its clean constants ($a_N+2k\le k(\log_2n+2)$). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Correct. Truncated sums agree off $H_\mu$, the error is integral on $H_\mu$, the count is S1722's; lower bound from S0821(ii) and S0060 with clean constants; Consequence re-derived, including the exclusion of $\mu=0$. |
- 2026-10-30 Referee N41: the proof uses S1722's atoms and count. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
