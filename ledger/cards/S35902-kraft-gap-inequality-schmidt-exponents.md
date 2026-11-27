---
id: S35902
aliases: [S35902]
kind: lemma
title: NORM-BASED - Kraft-gap inequality for Schmidt exponents - the high part of a decomposition needs low-rank mass 2^rho / B_*, exponent gaps are at most log2 B_*(N) + log2(N+1), and every uncertainty function has beta(k) > k^2/4
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S35900]
assumes: []
concludes: []
related: [S35901, S35903, S35905, S1125, S0338]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [uncertainty-principle, operator-picture, NORM-BASED, barrier, round54]
lean:
statement_sha: bc34346eb7e64855
---

## Statement

Let $v=\sum_{s\in T}c_ss$ be a stabilizer decomposition, $N=|T|$, fix a bipartition, let $X$ be the amplitude matrix of $v$ across it, $R_X=\operatorname{rank}X$, $X_s$ and $r_s=\log_2\operatorname{rank}X_s$ the amplitude matrix and Schmidt exponent of $s$, and $H_\rho=\sum_{r_s\ge\rho}c_sX_s$; $\mathcal B_*$ as in [[S35900]]. (a) If $H_\rho\ne0$ (automatic when $T$ has minimum size and some $r_s\ge\rho$), then $R_X+\sum_{r_s<\rho}2^{r_s}\ge2^\rho/\mathcal B_*(\#\{s:r_s\ge\rho\})$. (b) If moreover no $r_s$ lies in $[\rho-g,\rho)$ and $2^{\rho-g}\ge R_X$, then $g\le\log_2\mathcal B_*(N)+\log_2(N+1)$. (c) If $\beta$ is nondecreasing and every nonzero sum $Y$ of $k$ Clifford unitaries on $n$ qubits (all $n$) has $\|Y\|_F^2/\|Y\|_{\mathrm{op}}^2\ge2^n/\beta(k)$, then $\beta(k)\ge4^{\lfloor\log_2k\rfloor}>k^2/4$ for all $k\ge1$.

## Description

The answer to the warning of task (2), round 54 line 04: a split of the terms at one Schmidt threshold yields exactly (a), and (a) is met by a single lower term of exponent $\rho-\log_2\mathcal B_*(N)$. All thresholds together give only (b): the exponents form a ladder with steps at most $\lambda(N)=\log_2\mathcal B_*(N)+\log_2(N+1)$, and a ladder of about $r_{\max}/\lambda(N)$ terms satisfies the whole system. Pigeonhole over coranks would need an empty window longer than $\lambda(N)$ among $N$ exponents in $[0,m]$, which is forced only when $N=O((m^2/\log m)^{1/3})$. Item (c) comes from $\mathrm{diag}(\mathbf 1[x=0])=\prod_i\frac12(\mathbb 1+Z_{2i-1}Z_{2i}CZ_{2i-1,2i})$. It shows that no improvement of Sinha-Lovitz can see terms of Schmidt rank below $N^2/4$: in the linear regime, Schmidt ranks up to order $m^2$ are invisible to every stable-rank argument. Proof: the high terms have corank at most $n-\rho$ after padding, so $\mathrm{sr}(H_\rho)\ge2^\rho/\mathcal B_*$ by [[S35900]], while $\mathrm{sr}(H_\rho)\le\operatorname{rank}(X-\text{low part})$.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.2 (Lemma 3, its proof, and the paragraphs on the warning and on pigeonhole).

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
