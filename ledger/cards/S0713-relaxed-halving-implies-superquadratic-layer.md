---
id: S0713
aliases: [S0713]
kind: theorem
title: relaxed halving with theta < 1/2 (S0712) gives chi(D^n_k) >= n^(2+eps) at a fixed layer k (S0622)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0711, S0740]
assumes: [S0712]
concludes: [S0622]
related: [S0623, S0744, S0747, S0303, S0626]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [reduction, enlargement, relaxed, layer]
lean:
statement_sha: da78e85f609e9e40
---

## Statement

If $\mathrm{Rel}(c,C,\theta)$ holds with $\theta<\frac12$ ([[S0712]]), then for every $\epsilon>0$ with $\eta=(2+\epsilon)\theta<1$ and every $k\ge3$ with $k(1-\eta)>(2+\epsilon)\beta$ ($\beta$ the dimension exponent of [[S0711]]) one has $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$.

## Description

Suppose $\chi=\chi(D^n_k)<n^{2+\epsilon}$. A span $V\ni t=\mathbf 1_{\Lambda_k}$ of dimension $\chi$ lies, by [[S0711]], in $V'$ with $K=\dim V'\le C_1n^{(2+\epsilon)\beta}$ and $e^{\min}(V',t)\le r(V,V')\le C'n^\eta$ (or $O(\log n)$ if $\theta=0$). Put $T=a_N+\lceil\frac k2(e+3)\rceil\le kn^\eta$ for large $n$. Route 07's span form of [[S0740]] (Theorem 0.1 there; it needs no rank-attainment) gives $\binom nk-D_{k-1}(n)\le KD_k(T)\le C_1(2k)^kn^{(2+\epsilon)\beta+k\eta}$, while the left side is $\ge\frac12(n/k)^k$: false for large $n$ once $k(1-\eta)>(2+\epsilon)\beta$. With route 01's S0623 (S0622 implies S0023) this is a reduction of the goal to [[S0712]]. Rests on S0740, hence on 10-exact Thm 10.1(1) at general $k$ (route 01's audit).

Referee notes (route 13). (a) Constant: with $C'=C/(1-(1-c)^\theta)$ one has $T\le\frac k2C'n^\eta+O(k\log n)\le kC'n^\eta$ for large $n$ (not $\le kn^\eta$ unless $C'<2$), so $D_k(T)\le(T+1)^k\le(2kC')^kn^{k\eta}$; the contradiction and the condition $k(1-\eta)>(2+\epsilon)\beta$ are unchanged. (b) $e^{\min}(V',t)\le r(V,V')$ because $t\in L_V$ and [[S0101]] ($e^{\min}(V',t)=\min\{e:\varpi^et\in L_S(V')\}$); S0100, S0101 added to `uses`. (c) $\beta$ is any exponent supplied by [[S0711]], e.g. any $\beta>\max(C,\log_\lambda2)$. (d) Cross-check with route 01's [[S0626]]: without enlargement ($\beta=1$) the condition reads $\epsilon<\frac{k-2-2k\theta}{1+k\theta}$, exactly S0626's range.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Corollary 9.4.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 6): bookkeeping re-derived and matched against S0626; fixes: constant in $T$ (note (a)), `uses` completed with S0100, S0101. Conditional on route 07's S0740 (in `uses`). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
