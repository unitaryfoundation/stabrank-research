---
id: S4062
aliases: [S4062]
kind: theorem
title: Conditional near-dimension bound from a Hilbert bound on the deep 3-overlap, rate (n/log n)^k
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2342, S2880, S3906]
assumes: []
concludes: []
related: [S2346, S2645, S3220, S3221, S3743, S3831, S4063]
proofs: [attacks/round35-repair/W3-D-note.md#sec-2]
referees: [attacks/round36-referee/referee-N100.md]
superseded_by:
tags: [Dicke, near-dimension, conditional-bound, hilbert-function, successor]
lean:
statement_sha: f2d74933ad33b115
---

## Statement

Let $n\ge k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, let $D_k$ be as in [[S0041]] and $h$ the Hilbert function of [[S0047]]. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact stabilizer decomposition with $c_l\in\mathbb Q(i)$, fix an integer $e_{\mathrm{sh}}\ge0$, put $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$, and take $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ as in [[S2880]]. If
$$h_{\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$$
for some $\delta\in(0,1]$, then $|L|\ge\delta\binom nk/D_k(T_*)$. If moreover $M=\chi(D^n_k)$, then
$$\chi(D^n_k)\ \ge\ \frac{\delta\binom nk}{D_k(T_*)},$$
and for fixed $k$, $e_{\mathrm{sh}}$ the right side is $\Omega_{k,e_{\mathrm{sh}},\delta}\big((n/\log n)^k\big)$.

## Description

Correct form of S2346 (the case $e_{\mathrm{sh}}=0$) and of S2645(2) (the case $e_{\mathrm{sh}}=e_{\mathrm{cut}}$). The proof is one line from [[S2880]](3).

What was wrong with S2346 (`attacks/round35-repair/referee-X4.md`):

1. Its $D_k$ was the formula $\sum_j\binom k{2j}\binom{T-k+j}j$, which is no capacity. The rate $n^k/(\log n)^{\lfloor k/2\rfloor}$ came from it. With S0041's $D_k$ the rate is $(n/\log n)^k$, so $n^3/\log n$ and $n^4/(\log n)^2$ are not proved.
2. $h$ was undefined there. It is the Hilbert function: an in-layer count does not feed the inequality (Example E).
3. "Any decomposition" was wrong. The Walsh expansion on $\mathbb F_2^n$ has $\mathrm{Ov}_3=\mathbb F_2^n$. The hypothesis is on one decomposition, and the bound on $\chi$ needs that decomposition to attain the rank.
4. The hypothesis is not an instance of S2149, so this card has no `assumes`. See S4063 for the chain.

For fixed $k\ge3$ the rate $(n/\log n)^k$ still beats $n^{2+\epsilon}$. Compare [[S3743]], the capped form, and [[S3831]], where the overlap is split into a counted in-layer part and a Hilbert off-layer part.

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2346 and of S2645(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N100.md`): Minor. S2880(3) with cover $Y$ gives $\delta N\le\lvert L\rvert D_k(T_*)$; $T_*=T(e_{\mathrm{sh}}+2)$ of S3906. Slip: S2880 is sealed for normalized nonzero coefficients; the route needs that only on $H_{\mathrm{deep}}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
