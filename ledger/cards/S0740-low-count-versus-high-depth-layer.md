---
id: S0740
aliases: [S0740]
kind: theorem
title: low count versus high depth - any representation of 1_{Lambda_k} with high pieces of depth <= (2/k)(T+1-a_N)-3 has >= (C(n,k)-D_{k-1}(n))/D_k(T) pieces of dimension <= T
status: refereed
priority: high
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0041, S0047, S0100, S0101, S4170]
related: [S0054, S0065, S0111, S0181, S0346, S0587, S0381, S0620]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md, attacks/round36-referee/referee-N56.md]
superseded_by:
tags: [exact, 2-adic, exchange, Dicke, lower-bound, relaxed]
statement_sha: 430bf002b3fce6bf
---

## Statement

Let $k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $D_k(d)=\binom d{\le k}$, and let $\mathbf 1_{\Lambda_k}=\sum_{s\in\mathcal F}c_ss$ be any finite representation by stabilizer states $s=\tau\mathbf 1_A$ with $c_s\in\mathbb Q(i)$ (the family $\mathcal F$ need not be linearly independent). For $T\ge0$ let $\mathcal F_{\rm lo}=\{s\in\mathcal F:\dim A\le T\}$ and $e_{\rm hi}=\max(0,-\min_{s\notin\mathcal F_{\rm lo}}v(c_s))$. If $e_{\rm hi}\le\frac2k(T+1-a_N)-3$, then
$$\binom nk\ \le\ |\mathcal F_{\rm lo}|\,D_k(T)+D_{k-1}(n).$$
In particular, every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ with $\dim V=K$ and $e^{\min}(V,\mathbf 1_{\Lambda_k})\le\frac2k(T+1-a_N)-3$ satisfies $\binom nk\le K\,D_k(T)+D_{k-1}(n)$.

## Description

Route 07 of round 29, Theorems 0.1 and 4.1. Cor 10.2 of round 24 route 10 ([[S0054]]) counts only the **low** pieces (through the closure cost of the low cover $U$) and sees the **high** pieces only through their valuations. So the statement holds for any representation, rank-attaining or not, and the number of high pieces is irrelevant. Proof: $U$ = low supports plus the shell $\{|x|\le k-1\}$; $u\varpi^{e_{\rm hi}}$ times the high part ($u$ an odd integer clearing odd denominators) is an exact integral high web equal to $u\varpi^{e_{\rm hi}}\mathbf 1_\Lambda$ off $U$. Thm 10.1(1) puts every layer point in $\mathrm{cl}_k(U)$, and the closure count gives the bound. The span form uses a lattice-maximal basis ([[S0101]]).

Reading: every span of dimension $K$ containing the layer has depth $\gtrsim\frac2knK^{-1/k}-O(\log n)$. A representation whose high pieces have bounded depth needs $\Omega_k((n/\log n)^k)$ low pieces. This is the all-rank form of the counting mechanism of [[S0181]], with polynomial rigidity ([[S0065]]) in place of "no large flat in the support", and the depth-0 case parallels [[S0346]](1). It is a lower bound on depth; route 07 found no upper-bound lever.

Dependence: for $k\ge2$ this is [[S0052]] (round 24 route 04 Thm 4.2). That card is stated and refereed at every $k\ge2$, does not assume independence, and leaves the low coefficients free. Here the shell $\{|x|\le k-1\}$ is added to $U$. The shell is optional: without it the term $D_{k-1}(n)$ disappears. Route 01's [[S0620]] is the span form. The restriction $k\ge2$ is necessary: the twisted Gauss-sum rate is $\min(1,2/k)$, and at $k=1$ the statement fails. On one qubit $\delta_0=\alpha+\beta i^x$ with $v(\alpha)=v(\beta)=-1$, so $\mathbf 1_{\Lambda_1}$ has a representation by full-cube pieces of depth $n$, with no low pieces, at $T=n-1$. The referee file has the details.

## Evidence

`attacks/round29-depth/07-target-lever.md` §0 Theorem 0.1, §4 Theorem 4.1, Cor 4.2; `attacks/round24-k5/10-exact.md` §1 Thm 10.1, Cor 10.2.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): Statement corrected from $k\ge1$ to $k\ge2$ (false at $k=1$); `uses` re-pointed to S0052/S0047 (S0054, S0065 moved to related).
- 2026-10-30 $k\ge2$: S4170(4), the card having already excluded $k=1$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N56.md`): Correct. Representation clause is S4170(4) with $e=e_{\rm hi}$, same threshold; the shell only adds $D_{k-1}(n)$. Span clause: a basis attaining $e^{\min}$. Gauss bound, isolation, pairing and count re-derived by hand. |
