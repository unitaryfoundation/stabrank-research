---
id: S0626
aliases: [S0626]
kind: theorem
title: A_01(M) <= C M^theta gives chi(D^n_k) >= min((n/(10k^2 log2 n))^k, (n/(k^2 C))^(k/(1+k theta))) at every layer k; superquadratic iff theta < 1/2 - 1/k
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0392, S0585, S0620, S4180]
assumes: [S0386]
concludes: [S0045]
related: [S0587, S0111, S0112, S0622, S0628]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, 0/1-target, reduction, general-k]
lean:
statement_sha: b0fc7e28358ba5ab
---

## Statement

Let $k\ge2$, $C\ge1$, $\theta\ge0$, and suppose $A_{01}(M)\le CM^\theta$ for all $M\ge1$. Then for every $n\ge\max(k,2)$
$$\chi(D^n_k)\ \ge\ \min\Big\{\Big(\frac n{10k^2\log_2n}\Big)^k,\ \Big(\frac n{k^2C}\Big)^{k/(1+k\theta)}\Big\}.$$
In particular, if $\theta<\frac12-\frac1k$ then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<\frac{k-2-2k\theta}{1+k\theta}$ and all large $n$. At $k=5$: the first question of [[S0386]] ($\theta<3/10$) implies [[S0045]].

## Description

The general-$k$ form of the chain [[S0587]] + [[S0111]], done self-consistently instead of by contradiction. Proof: $e=e^{\min}(\mathbf 1_{\Lambda_k})\le A_{01}(\chi(D^n_k))\le CM^\theta$ ([[S0585]]; $\mathbf 1_{\Lambda_k}$ is a $0/1$ vector of rank $M=\chi(D^n_k)$), and the layer depth inequality [[S0620]] at a rank-attaining span attaining $e$ gives $\binom nk\le M(T_e+1)^k$ with $T_e+1\le\max(10k\log_2n,\ kCM^\theta)$. The exponent $k/(1+k\theta)$ exceeds $2$ iff $\theta<\frac12-\frac1k$; at $k=5$ this is the old threshold $3/10$, which is therefore an artifact of the layer. A law holding only for $M\ge M_0$ holds for all $M$ with $C'=\max(C,M_0\log_2M_0)$ since $A_{01}(M)\le A(M)\le M\log_2M$ ([[S0392]], [[S0103]]). Transfer to $T^{\otimes m}$: [[S0623]]. Only the first clause of [[S0386]] is used. At $\theta=0$ the bound is $\Omega((n/\log n)^k)$.

## Evidence

`attacks/round29-depth/01-general-k.md` §3, Theorem 3.1 (with the check against the (W) bookkeeping).

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §4, §5: $T_e+1\le\max(10k\log_2n,kCM^\theta)$ for $n,k\ge2$, both cases of the minimum, the exponent $\epsilon_k(\theta)=\frac{k-2-2k\theta}{1+k\theta}$, the large-$M$ remark). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $A(M)\le M\log_2M$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
