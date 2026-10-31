---
id: S0145
aliases: [S0145]
kind: lemma
title: ratio flip: depth climbs by at most 2 per phase-ratio flip of a minimal pair
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0144]
related: [S0055, S0146]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by: S4224
tags: [exact, 2-adic, technique]
statement_sha: 4ad047a636680c52
---

## Statement

In an exact decomposition let $l\ne l'$ and $X_{ll'}$ be the set of points $x$ where $l,l'$ are the only pieces attaining $m(x)=\min\{v(b_j):x\in A_j\}$ and $m(x)<v(t(x))$. Put $\rho(x)=\overline{\tau_l(x)}\tau_{l'}(x)\in\mu_4$, $c=b_{l'}/b_l$, and the excess $\delta(x)=v\big(t(x)-\sum_{j\ne l,l'}b_j\tau_j(x)\big)-m(x)>0$. Then $v(1+c\rho(x))=\delta(x)$ on $X_{ll'}$, and if $\delta(x_0)\ge3$ at some $x_0$ with $\rho(x_0)=\rho_0$, then every $x\in X_{ll'}$ with $\rho(x)\ne\rho_0$ has $\delta(x)=v(1-\rho(x)/\rho_0)\in\{1,2\}$: either $v(t(x))=m(x)+\delta(x)$ or a third piece through $x$ has valuation exactly $m(x)+\delta(x)$.

## Description

Lemma 2.6 of route 03. Two elements of $\mu_4$ congruent modulo $\varpi^3$ are equal, so a pair that cancels to order $\ge3$ at one point and has a different phase ratio at another cancels there only to order $1$ ($\pm i$ flip) or $2$ (sign flip), and the deficit must be absorbed by a third piece one or two valuations higher. This is exactly the mechanism of the deep chain ([[S0055]]): on $X_t$ the pair $(P_t,Q_t)$ has the opposite sign ratio from $Y_t$ and $P_{t-1}$ sits two valuations higher. With [[S0144]] it says depth climbs only through ratio flips (by $\le2$) or through points where $\ge4$ pieces share the minimum.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.2, Lemma 2.6.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §8: last clause Wrong. Counterexample (independent pieces on $\mathbb F_2^2$): pieces $\mathbf 1,(-1)^{x_1},\delta_{(1,0)},\mathbf 1_{\{x_2=0\}}$ with coefficients $\varpi^{-3},-\varpi^{-3},-\varpi^{-2},i\varpi^{-2}$; at $x_0=(0,0)$: $\delta=\infty$; at $x=(1,0)$: $\rho=-1$, $m=-3$, $\delta=2$, $t(x)=0$, third pieces both at valuation $-2$, none at $-1=m+\delta$. An integral-target variant on $\mathbb F_2^3$ is in `scripts/r26_05_counterexamples.py` Part B2. Correct form: some third piece with valuation in $\{m+1,\dots,m+\delta\}$; exactly $m+\delta$ if at most one third piece contains $x$. First part Correct.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 deprecated by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md), superseded by S0441 (last clause corrected).
