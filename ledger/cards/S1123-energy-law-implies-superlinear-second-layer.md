---
id: S1123
aliases: [S1123]
kind: theorem
title: an energy law sum_l delta_l^2 <= C n^alpha M^(1+theta) with alpha + theta < 1 inside optimal second-layer spans implies chi(D^n_2) superlinear
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S1121]
assumes: [S1124]
concludes: [S1125]
related: [S0634, S0620, S0103, S0338, S0125, S0546, S0663, S0664]
proofs: [attacks/round29-depth/26-second-layer-exact.md]
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [exact, 2-adic, Dicke, second-layer, reduction]
lean:
statement_sha: d4f3dbf3c507b53c
---

## Statement

Let $C\ge1$, $\alpha,\theta\ge0$. Suppose that for all large $n$ the span $V$ of every optimal decomposition of $\mathbf 1_{\Lambda_2}$ on $n$ qubits contains a decomposition $\mathbf 1_{\Lambda_2}=\sum_{l\le M'}b_l\tau_l\mathbf 1_{A_l}$ into $M'\le M=\dim V$ stabilizer states with $\sum_l\delta_l^2\le Cn^\alpha M^{1+\theta}$, where $\delta_l=\max(0,-v_\varpi(b_l))$. Then for all large $n$, with $a=\lceil\log_2\binom n2\rceil$,
$$\chi(D^n_2)\ \ge\ \min\Big\{\frac{n(n-1)}{4((a+3)^2+1)},\ \Big(\frac{n^{2-\alpha}}{8C}\Big)^{1/(1+\theta)}\Big\}.$$
In particular, if $\alpha+\theta<1$ then $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $\epsilon<\frac{2-\alpha}{1+\theta}-1$ and all large $n$.

## Description

Proof: [[S1121]] together with $(a+3+\delta)^2+1\le2((a+3)^2+1)+2\delta^2$ gives $n(n-1)\le2M((a+3)^2+1)+2\sum\delta_l^2$. One of the two summands is $\ge n^2/4$. The proof uses only one decomposition of $\mathbf 1_{\Lambda_2}$ with at most $\chi(D^n_2)$ terms and the energy bound for each $n$; that it lies in an optimal span, and that every optimal span has one, are not used.

Scope: the hypothesis is target-specific and must stay so. Universal versions (every stabilizer span and every target in it) are false. A two-strand chain ([[S0663]]) of dimension $M=4L+2$ has a target $t_L$ with $e^{\min}=2L+2$. So every decomposition of $t_L$ into stabilizer states of the span has energy $\ge(M+2)^2/4$, and in the presented basis (per-piece depths $2,4,\dots,2L+2$) the energy is $\sim M^3/12$, i.e. $\theta=2$. These spans contain no layer and are not rank-attaining for $t_L$ ([[S0664]] is the corresponding bound $A(M)\ge M/2-1$), so this card is untouched.

Comparison with [[S0634]]. At $k=2$ that card needs $e^{\min}\le Cn^aM^b$ with $a+b<\frac12$. Such a bound implies the energy bound here with $\alpha=2a$ and $\theta=2b$, so this card is never weaker. It is strictly stronger when few pieces are deep. For example, $O(M^{\theta_1})$ pieces of depth $>C\log n$, all of depth $\le CM^{\theta_2}$, suffice when $\theta_1+2\theta_2<2$; polylogarithmically many pieces of depth up to $M^{1-\gamma}$ already suffice.

What the known laws give. The only proved depth law is $a_{\max}\le M\log_2M$ ([[S0103]]). It gives $\theta=2$, i.e. $n^{2/3}$, below [[S0311]]. A log law (sieve towers: every piece has depth $2\log_2M$) gives $\Omega(n^2/\log^2n)$, within $\log^2n$ of [[S0338]].

## Evidence

`attacks/round29-depth/26-second-layer-exact.md` Section 2, Theorem 2.4 and Remarks.

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 refereed Correct by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §4: both cases of the minimum, the $\epsilon$ range, "superlinear iff $\alpha+\theta<1$" and the comparison with S0634 at $k=2$ checked). Fixes before first build: Description notes that one decomposition per $n$ suffices and that the law must be target-specific (two-strand chains S0663 violate every universal energy law with $\theta<1$); `related` += S0663, S0664. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
