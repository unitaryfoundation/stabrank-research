---
id: S0620
aliases: [S0620]
kind: theorem
title: layer depth inequality at every k - dim V * D_k(a_N - 1 + ceil((k/2)(e+3))) >= C(n,k) for every stabilizer span V containing 1_{Lambda_k}
status: refereed
priority: high
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S4170, S4180]
assumes: []
concludes: []
related: [S0054, S0111, S0357, S0587, S0621]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, Dicke, exchange, general-k]
lean:
statement_sha: 756065d9778de887
---

## Statement

Let $k\ge2$, $n\ge\max(k,2)$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, and let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned with $\mathbf 1_{\Lambda_k}\in V$, $M=\dim V$, $e=e^{\min}(V,\mathbf 1_{\Lambda_k})$. Then
$$M\cdot D_k\big(a_N-1+\lceil\tfrac k2(e+3)\rceil\big)\ \ge\ N,$$
and consequently
$$a_{\max}(V)\ \ge\ e^{\min}(V,\mathbf 1_{\Lambda_k})\ \ge\ \frac2k\Big(\frac n{k\,M^{1/k}}-k\log_2n-2\Big)-3 .$$

## Description

The engine of the whole exchange route, stated once at every layer and for every span (rank-attaining or not). A basis $B$ of $V$ attaining $e^{\min}(V,\mathbf 1_{\Lambda_k})$ (finitely many bases) is an exact decomposition with $M$ pieces all of valuation $\ge-e$; route 24's Thm 4.2 ([[S0052]], `attacks/round24-k5/04-slack.md` §4, proved there for every $k\ge2$ with the threshold $T\ge a_N-1+\frac k2(e_H+3)$) gives $N\le MD_k(T)$. The second display uses $D_k(T)\le(T+1)^k$, $N\ge(n/k)^k$, $a_N\le k\log_2n+1$, and $e^{\min}\le a_{\max}$ ([[S0103]]). Reading: a span of dimension $M$ containing the layer is forced to have depth about $\frac2{k^2}nM^{-1/k}$; at $M=n^{2+\epsilon}$ this is $n^{1-(2+\epsilon)/k}$. All the round-29 reductions (layer $k$ laws, dichotomy, log form, two-parameter form) are one-line consequences. No pointwise closure (Thm 10.1) and no shell is needed.

## Evidence

`attacks/round29-depth/01-general-k.md` §1 (audit: no hidden use of $k=5$ in S0047, S0052, Lemma 10.0, Thm 10.1, Cor 10.2) and §2, Proposition 2.1.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §1, §3: 04 Lemma 4.1 and Thm 4.2 re-derived at every $k\ge2$ with the sharper threshold $a_N-1+\frac k2(e_H+3)$ of the 04 text, which the wording of [[S0052]] implies; the $e^{\min}$-attaining basis has all coefficients of valuation $\ge-e$; elementary bounds checked). Status set to refereed.
- 2026-10-30 $k\ge2$: the card's threshold is S4170(4) as stated; attacks/round36-referee/Y1-report.md.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
