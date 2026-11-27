---
id: S3913
aliases: [S3913]
kind: proposition
title: Conditional rank bound from pair-eliminated slicing with Ov_mu+1 of depth at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S4115]
assumes: []
concludes: []
related: [S3105, S2623, S2906, S0622]
proofs: [attacks/round35-repair/W2-G-note.md#sec-6]
referees: [attacks/round36-referee/referee-N105.md]
superseded_by:
tags: [dicke-layer, general-mu0, pair-eliminated-slicing, successor]
lean:
statement_sha: 066c6df0af4942cc
---

## Statement

Let $k\ge3$, $\mu_0\ge3$ be fixed integers, $s_{\mathbb R}(\mu_0)$ as in S2624, $T:=\lceil\log_2\binom nk\rceil-1+\lceil\frac k2(7+s_{\mathbb R}(\mu_0))\rceil$, and take $L,H,U_{\le T}$ at cutoff $T$ as in S2240, with $H_{\ge s}=\{l\in H:-v_\varpi(c_l)\ge s\}$. For an exact decomposition of $\mathbf 1_{\Lambda_k}$ with coefficients in $\mathbb Q(i)$ and rank $M$, if
$$h_{\mathrm{Ov}_{\mu_0+1}(H_{\ge3})\setminus U_{\le T}}(k)\le(1-\delta)\binom nk$$
for some $\delta\in(0,1]$, then $M\ge c\,(n/\log n)^{k/\mu_0}$ for all large $n$, with $c=c(k,\mu_0,\delta)>0$.

## Description

Successor of S3105. It is S2624 at $e_{\mathrm{sh}}=2$, $e_*=e^*_{\mathrm{acell}}(\mu_0)$, followed by arithmetic: that inequality has the family $\sum_{j=3}^{\mu_0}2^{j-1}\binom{|H_{\ge5}|}j$, and $D_k(T)=O_{k,\mu_0}((\log n)^k)$.

What was wrong with S3105. Its threshold is built on $5+\bar e$ while its residual uses $H_{\ge3}$; S2624 at that threshold has residual $\mathrm{Ov}_{\mu_0+1}(H_{\ge1})$. Its $\bar e_{\mathrm{acell}}(7)\le6$ contradicts $s_{\mathbb R}(7)=8$ of S2260. Removing $2^{j-1}$ through S2623(1) is a non sequitur: that card sums over all active $T$ (R16).

What changed. $7+s_{\mathbb R}(\mu_0)$ in the threshold, and the factor $2^{j-1}$ kept. The case $H_{\ge1}$ at $5+s_{\mathbb R}(\mu_0)$ is S2624 at $e_{\mathrm{sh}}=0$ and has the same arithmetic.

Applied to a rank-attaining decomposition at $k>2\mu_0$ the bound exceeds $n^2$, so such a hypothesis for all large $n$ implies S0622: at $(k,\mu_0)=(7,3)$ exponent $7/3$, at $(9,4)$ exponent $9/4$, at $(9,3)$ exponent $3$, each with $(\log n)$ to the same power. The hypothesis is open in every case and is a Hilbert count, not a layer count.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 6. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3105.
- 2026-10-30 attacks/round36-referee/Z4-report.md: S4115(2) at $e_{sh}=2$ has the family on $H_{\ge3}$, not $H_{\ge5}$; the Statement stands, since only $|H_{\ge3}|\le M$ is used.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N105.md`): Minor. Pointer quotes the refuted S2624 family on $H_{\ge5}$. S4115(2) at $e_{\mathrm{sh}}=2$ has the same threshold, family on $H_{\ge3}$; the arithmetic uses only $\le M$. Constants check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
