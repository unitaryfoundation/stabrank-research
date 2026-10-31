---
id: S3829
aliases: [S3829]
kind: theorem
title: Stratified t-wise overlap inequality on Ov_mu(H_deep) cap Lambda_k under the three-part origin dichotomy
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2567, S2722, S2724, S2725]
assumes: []
concludes: []
related: [S2726, S3830, S3831]
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [dicke, high-deep-locus, overlap, origin-dichotomy, successor]
lean:
statement_sha: d92ecc7961285139
---

## Statement

Let $H_{\mathrm{deep}}=H_{\mathrm{deep}}^{(0)}\sqcup H_{\mathrm{deep}}^{(1)}\sqcup H_{\mathrm{deep}}^{(\ge2)}$ be partitioned as in [[S2724]], let $k\ge2$, $\mu\ge t\ge2$, and let $Y\subseteq\mathrm{Ov}_\mu(H_{\mathrm{deep}})\cap\Lambda_k$. Let $\mathcal N_t$ be the set of $T\in\binom{H_{\mathrm{deep}}}t$ with $A_T\ne\emptyset$, let $\mathcal N_t^{(0)}:=\mathcal N_t\cap\binom{H_{\mathrm{deep}}^{(0)}}t$, and let $\mathcal T_t^{(1)}$ be the set of $T\in\mathcal N_t\setminus\mathcal N_t^{(0)}$ with $S_1(A_T)\ne\emptyset$. With $c_k=\frac{k-1}2+\frac1k$ and
$$R_k(A_T):=\min\left(\frac{s_{\max}(A_T)}2\Big(\binom n{k-1}-\binom{s_0(A_T)}{k-1}\Big),\ \big(1+c_ks_{\max}(A_T)\big)\Big(\binom{\dim A_T}{\le k-1}-\binom{s_0(A_T)}{k-1}\Big)\right),$$
we have
$$\binom\mu t|Y|\ \le\ \sum_{T\in\mathcal N_t^{(0)}}\binom{s_0(A_T)}k+\sum_{T\in\mathcal T_t^{(1)}}s_1(A_T)\binom{s_0(A_T)}{k-1}+\sum_{T\in\mathcal N_t}R_k(A_T),$$
and the three sums may be restricted to the $T$ with $A_T\cap Y\ne\emptyset$. Moreover, with $T_{\mathrm{deep}}(e_i)$ as in [[S2724]](3) and $T_{\mathrm{deep}}^{(0)}(e_i):=T_{\mathrm{deep}}(e_i)\cap H_{\mathrm{deep}}^{(0)}$,
$$\sum_{T\in\mathcal T_t^{(1)}}s_1(A_T)\binom{s_0(A_T)}{k-1}\ \le\ \binom n{k-1}\sum_{i=1}^n\left(\binom{|T_{\mathrm{deep}}(e_i)|}t-\binom{|T_{\mathrm{deep}}^{(0)}(e_i)|}t\right).$$

## Description

Clause 1 of the deprecated [[S2726]], with the empty intersections excluded explicitly and the restricted form recorded for [[S3831]]. It is a statement about a finite family of flats; nothing about the decomposition is used except the labels.

Proof: route 22 Theorem 6.1. Each $x\in Y$ lies in $A_T$ for at least $\binom\mu t$ tuples $T$, and all of them are in $\mathcal N_t$ (the double count of [[S2567]](1)). Apply [[S2722]](2),(3) to each $A_T$: the head term is $\binom{s_0}k$ if $0\in A_T$ and $s_1\binom{s_0}{k-1}$ otherwise. The "Moreover" is [[S2725]](2) with $K=H_{\mathrm{deep}}$ and $\deg_{\mathcal F}(e_i)=|T_{\mathrm{deep}}(e_i)|$ ([[S2724]](3)), and $\binom{s_0}{k-1}\le\binom n{k-1}$.

This bounds the layer count $|Y|$ only. It does not bound the Hilbert function of $\mathrm{Ov}_\mu(H_{\mathrm{deep}})$: see [[S3831]].

## Evidence

Route 22, Theorem 6.1(1). Checked by `attacks/round35-repair/referee-R06.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2726, clause 1.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. Double count, S2722(2),(3) on each $A_T$, and S2725(2) for the "Moreover". Summands are non-negative, so the restriction to $A_T\cap Y\ne\emptyset$ holds. |
