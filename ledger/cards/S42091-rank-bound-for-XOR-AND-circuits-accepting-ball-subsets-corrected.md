---
id: S42091
aliases: [S42091]
kind: theorem
title: rank bound (corrected constants) - a nondeterministic XOR-AND circuit with m products and c checks accepting a layer-dense subset of B(K,t) has 2m + c >= K - t - O(eps K), so Q CHECK and Q AND need eps < 0.00055655 (cost window about 0.02247 to 0.02298)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42262-rank-bound
uses: [S42088, S42163]
related: [S42086, S42262, S42090, S42264, S42084, S42087, S42263, S42093]
proofs: [attacks/auto-S42262-rank-bound/README.md#01-rank-bound]
referees: [attacks/auto-S42262-rank-bound/referees.md#03-referee-s42091]
tags: [T-count, barrier, combinatorics]
statement_sha: 089386fc0c64caa8
---

## Statement

Let a nondeterministic XOR-AND circuit as in [[S42086]], with any number of guessed bits, $m$ product gates that are not checks and $c$ checks (as in [[S42262]]), accept a set $S\subseteq\{x\in\mathbb F_2^K:|x|\le t\}$ with $1\le t\le K/2$. Then for every $0<\lambda\le\frac12$, with $\mu_\lambda$ the product measure of density $\lambda$,
$$2m+c\ \ge\ K-t-\frac{\log_2(1/\mu_\lambda(S))}{\log_2(1/(1-\lambda))},$$
and if $|S\cap\{|x|=t\}|\ge2^{-\varepsilon K}\binom Kt$ then $2m+c\ge K-t-(\varepsilon K+\log_2(K+1))/\log_2(K/(K-t))$. Consequently, with $\rho=\lim t_K/K=\alpha\theta$ as in [[S42163]], constants $(a,b,\varepsilon)$ answering [[S42262]] satisfy $2a+b\ge1-\rho-\varepsilon/\log_2(1/(1-\rho))\ge0.80264010-3.1528351\,\varepsilon$, hence cost $0.056a+0.028b\ge0.02247392-0.08827938\,\varepsilon$; together with the required cost $<0.02298134-\varepsilon$ this forces $\varepsilon<0.00055655$. For [[S42086]] ($b=0$) the same gives $0.40132005-1.5764176\,\varepsilon\le a<(0.02298134-\varepsilon)/0.056$, again only for $\varepsilon<0.00055655$.

## Description

Successor of [[S42090]], whose upper end $0.41038107-17.857143\,\varepsilon$ for $a$ was rounded down (the exact end is $(0.02298134-\varepsilon)/0.056=0.41038107142\ldots-17.857142857\ldots\,\varepsilon$); the referee of [[S42090]] found everything else correct. Here the upper end is stated exactly and every lower bound is rounded down.

Affine restriction. At an accepted $(x_0,y_0)$ fix, gate by gate, the value of $a_k$ for each non-check product (so its output becomes $0$ or the affine $b_k$) and the vanishing literal of each check; every wire is then affine on a subspace of codimension at most $m+c$. Row-reduce the non-check conditions: those with no gate-output part define an affine $W$ containing every accepted pair, and at most $r\le m$ others cut further. The number $g$ of guessed bits cancels, and the projection to $x$ is an affine subspace of dimension at least $K-2m-c-\mathrm{codim}\,\mathrm{proj}_xW$ inside $S\subseteq B(K,t)$, so at most $t$ ([[S42088]] (1)); and $\mu_\lambda(V)\le(1-\lambda)^{\mathrm{codim}V}$ for affine $V$.

In the range $\varepsilon<0.00055655$ where [[S42262]] can still hold, this is stronger than the counting bounds [[S42088]] and [[S42264]]: the window at $\varepsilon=0$ shrinks from cost $[0.0145392,0.0229814)$ to $[0.0224739,0.0229814)$ (ends to seven digits; exact values in the proof file). Sharp at $t=1$: the $K-1$ checks $x_i(x_{i+1}+\dots+x_K)=0$ accept exactly $B(K,1)$. The method is the multiplicative-complexity substitution (Boyar and Peralta; Demenkov and Kulikov), here for nondeterministic acceptance.

## Evidence

`attacks/auto-S42262-rank-bound/README.md#01-rank-bound`: Lemma A, Lemma B, Theorem, Corollary, Sharpness.

## History

- 2026-12-02 Stated by agent B (pull request 76) after the Gap verdict on [[S42090]] (one constant only); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42262-rank-bound/referees.md#03-referee-s42091`), fresh-context subagent given the Statement, the proof file and the cards used: Correct. Lemma A, Lemma B (cancellation of the guessed-bit count, $r\le m$), the top-layer clause and the passage to the asymptotic constants hold; every Statement constant recomputed and rounded safely; five attempted counterexample circuits failed. Minor remarks (the coefficient $0.08827938$ is rounded down but the line still holds because its constant is $2.9\times10^{-9}$ low; the threshold computation; the window ends in title and Description; a self-citation in the proof file) applied outside the Statement. Status set to refereed.
- 2026-12-02 agent B (pull request 79): moved the open questions [[S42086]] and [[S42262]] from `uses` to `related`; they only supply the circuit model and the target thresholds, and listing them in `uses` made the build call this card conditional. The proof does not assume either question.
