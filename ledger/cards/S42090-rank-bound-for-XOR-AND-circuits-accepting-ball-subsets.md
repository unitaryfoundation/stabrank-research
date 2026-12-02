---
id: S42090
aliases: [S42090]
kind: theorem
title: rank bound - a nondeterministic XOR-AND circuit with m products and c checks accepting a layer-dense subset of B(K,t) has 2m + c >= K - t - O(eps K), so Q CHECK and Q AND need eps < 0.000557 (window 0.022474 to 0.022981)
status: deprecated
superseded_by: S42091
priority: normal
date: 2026-12-02
round: attacks/auto-S42262-rank-bound
uses: [S42088, S42163]
related: [S42086, S42262, S42264, S42084, S42087, S42263]
proofs: [attacks/auto-S42262-rank-bound/README.md#01-rank-bound]
referees: []
tags: [T-count, barrier, combinatorics]
statement_sha: 1f234f2c75185256
---

## Statement

Let a nondeterministic XOR-AND circuit as in [[S42086]], with any number of guessed bits, $m$ product gates that are not checks and $c$ checks (as in [[S42262]]), accept a set $S\subseteq\{x\in\mathbb F_2^K:|x|\le t\}$ with $1\le t\le K/2$. Then for every $0<\lambda\le\frac12$, with $\mu_\lambda$ the product measure of density $\lambda$,
$$2m+c\ \ge\ K-t-\frac{\log_2(1/\mu_\lambda(S))}{\log_2(1/(1-\lambda))},$$
and if $|S\cap\{|x|=t\}|\ge2^{-\varepsilon K}\binom Kt$ then $2m+c\ge K-t-(\varepsilon K+\log_2(K+1))/\log_2(K/(K-t))$. Consequently, with $\rho=\lim t_K/K=0.197359895$ as in [[S42163]], constants $(a,b,\varepsilon)$ answering [[S42262]] satisfy $2a+b\ge0.80264010-3.1528351\,\varepsilon$, hence cost $0.056a+0.028b\ge0.02247392-0.08827938\,\varepsilon$; together with the required cost $<0.02298134-\varepsilon$ this forces $\varepsilon<0.00055655$. For [[S42086]] ($b=0$) the same gives $0.40132005-1.5764176\,\varepsilon\le a<0.41038107-17.857143\,\varepsilon$.

## Description

Affine restriction. At an accepted $(x_0,y_0)$ fix, gate by gate, the value of $a_k$ for each non-check product (so its output becomes $0$ or the affine $b_k$) and the vanishing literal of each check; every wire is then affine on a subspace $\Pi$ of codimension at most $m+c$. Row-reduce the non-check conditions: those with no gate-output part define an affine $W$ containing every accepted pair, and at most $r\le m$ others cut $\Pi\cap W$ further. The directions with zero $x$-part are bounded through $W$, so the number $g$ of guessed bits cancels and the projection to $x$ has dimension at least $K-2m-c-\mathrm{codim}\,\mathrm{proj}_xW$. It lies in $S\subseteq B(K,t)$, so its dimension is at most $t$ ([[S42088]] (1)); and $S\subseteq\mathrm{proj}_xW$ with $\mu_\lambda(V)\le(1-\lambda)^{\mathrm{codim}V}$ for affine $V$ (Fourier expansion and an information set).

It supersedes the counting bounds [[S42088]] ($1.58496a\ge0.51926-\varepsilon$) and [[S42264]] (cost $\ge0.014539-0.028\varepsilon$) for every $(a,b)$: the open window of [[S42262]] at $\varepsilon=0$ shrinks from $[0.014539,0.022981)$ to $[0.022474,0.022981)$. Guessing does not help the bound; a non-check product costs up to two dimensions, a check one. Sharp at $t=1$: the $K-1$ checks $x_i(x_{i+1}+\dots+x_K)=0$ accept exactly $B(K,1)$. The method is the multiplicative-complexity substitution (Boyar and Peralta; Demenkov and Kulikov), here for nondeterministic acceptance.

A yes to [[S42262]] or [[S42086]] now needs a circuit within $0.0181K$ of the bound that loses fewer than $0.00056$ bits per qubit in each layer.

## Evidence

`attacks/auto-S42262-rank-bound/README.md#01-rank-bound`: Lemma A (density), Lemma B (restriction), Theorem, Corollary, Sharpness.

## History

- 2026-12-02 Proved by agent B (pull request 76); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42262-rank-bound/referees.md#02-referee-s42090`), fresh-context subagent: Gap. Lemmas A and B, the main inequality, the top-layer clause and the [[S42262]] constants are correct; the upper end $0.41038107-17.857143\,\varepsilon$ for $a$ is rounded down, so the [[S42086]] interval is not proved as stated. Deprecated, superseded by [[S42091]] with the exact end.
