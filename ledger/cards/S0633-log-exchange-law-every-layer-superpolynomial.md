---
id: S0633
aliases: [S0633]
kind: theorem
title: a logarithmic 0/1 law A_01(M) <= C log2 M + C' gives chi(D^n_k) = Omega_k((n/log n)^k) at every k, so chi(T^m) is superpolynomial
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0585, S0620, S0623, S0302]
assumes: [S0157]
concludes: [S0045, S0622, S0023]
related: [S0359, S0360, S0426, S0132, S0627]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, 0/1-target, reduction, general-k]
lean:
statement_sha: f33b1bc150df4353
---

## Statement

Suppose $A_{01}(M)\le C\log_2M+C'$ for all $M\ge2$ (implied by [[S0157]], by [[S0426]] and by [[S0132]]). Then for every $k\ge2$ and $n\ge\max(k,2)$,
$$\chi(D^n_k)\ \ge\ \Big(\frac n{k\,c_k\log_2n}\Big)^k,\qquad c_k=2+\tfrac k2\,(Ck+C'+5),$$
and $\chi(T^{\otimes m})=\Omega_k((m/\log m)^k)$ for every fixed $k$; in particular $\chi(T^{\otimes m})=m^{\omega(1)}$.

## Description

Proof: $M=\chi(D^n_k)\le\binom nk\le n^k$ and $A_{01}(1)=0$, so $e^{\min}(\mathbf 1_{\Lambda_k})\le Ck\log_2n+C'$; the layer depth inequality [[S0620]] then has $T_e+1\le c_k\log_2n$. Transfer as in [[S0623]] ($n=\lfloor m/4\rfloor+1$). At $k=5$ this recovers [[S0359]]/[[S0360]]; since the layer is free, the log law proves far more than the goal. Under [[S0426]] ($C=2$, $C'=0$), $c_k=2+\frac k2(2k+5)$. Hypothesis chain: [[S0426]] ($A\le2\log_2M$) implies [[S0157]] ($e^{\min}(t)\le C(1+\log_2\chi(t))$ for integral $t$), which implies the hypothesis because $0/1$ vectors are integral.

## Evidence

`attacks/round29-depth/01-general-k.md` §6, Theorem 6.1.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §5: $c_k$ re-derived using $\log_2n\ge1$; $A_{01}(1)=0$; the implications [[S0426]], [[S0132]] $\Rightarrow$ [[S0157]] $\Rightarrow$ hypothesis checked, using $A(1)=0$ for $\chi(t)=1$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): [[S0157]] is refuted, so this reduction no longer bears on an open card.
