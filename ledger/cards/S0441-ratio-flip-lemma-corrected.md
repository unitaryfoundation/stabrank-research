---
id: S0441
aliases: [S0441]
kind: lemma
title: ratio flip, corrected: a flip deficit is absorbed by the target or by third pieces of valuation m+1 to m+delta
status: refuted
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0144]
related: [S0145, S0055, S0146]
proofs: [attacks/round26-towers/05-referee-r25-03.md]
referees: []
superseded_by: S4224
tags: [exact, 2-adic, exchange]
statement_sha: 9082bcac7f2448af
---

## Statement

In an exact decomposition $t=\sum_jb_js_j$, $s_j=\tau_j\mathbf 1_{A_j}$, $b_j\in\mathbb Q(i)$, $v=v_{1+i}$, let $l\ne l'$ and let $X_{ll'}$ be the set of points $x$ where $l,l'$ are the only pieces attaining $m(x)=\min\{v(b_j):x\in A_j\}$ and $m(x)<v(t(x))$. Put $\rho(x)=\overline{\tau_l(x)}\tau_{l'}(x)$, $c=b_{l'}/b_l$, $r(x)=\sum_{j\ne l,l'}b_j\tau_j(x)$ and $\delta(x)=v(t(x)-r(x))-m(x)$. Then $\delta(x)>0$ and $v(1+c\rho(x))=\delta(x)$ on $X_{ll'}$. If $\delta(x_0)\ge3$ at some $x_0\in X_{ll'}$, then every $x\in X_{ll'}$ with $\rho(x)\ne\rho(x_0)$ has $\delta(x)=v(1-\rho(x)/\rho(x_0))\in\{1,2\}$, and either $v(t(x))=m(x)+\delta(x)$ or some piece $j\ne l,l'$ through $x$ has $m(x)<v(b_j)\le m(x)+\delta(x)$. If at most one piece other than $l,l'$ contains $x$, that piece has valuation exactly $m(x)+\delta(x)$ in the second case. Without that restriction "exactly" can fail.

## Description

Corrected successor of [[S0145]] (round 25 route 03, Lemma 2.6). S0145's last clause claimed a third piece of valuation *exactly* $m(x)+\delta(x)$. When $\delta(x)=2$, two third pieces at $m(x)+1$ can cancel to valuation $m(x)+2$ with nothing at $m(x)+2$. The referee's counterexamples are on $\mathbb F_2^2$ (independent pieces) and on $\mathbb F_2^3$ (integral target). Under multiplicity $\le3$ (the use in [[S0146]](3)) "exactly" holds. The mechanism is that of the deep chain ([[S0055]]): two elements of $\mu_4$ congruent modulo $\varpi^3$ are equal, so a pair cancelling to order $\ge3$ at one point cancels only to order $1$ or $2$ where its phase ratio differs.

## Evidence

`attacks/round26-towers/05-referee-r25-03.md` §8; `scripts/r26_05_counterexamples.py` Parts B and B2.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N96.md`, under this card.

## History

- 2026-10-05 created in round 26 by route 05 (referee of round 25 route 03), superseding S0145.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N96.md`): Wrong. "At most one third piece, exactly $m+\delta$" fails: on $\mathbb F_2$, $\mathbf 1-(-1)^x+\varpi\delta_1$ has $\delta(1)=2$, $v(t(1))=1$, third piece at valuation $1$, not $2$. |
- 2026-10-31 Single third piece need not have valuation $m+\delta$: attacks/round36-referee/referee-N96.md. The rest stands in S4224; see attacks/round36-referee/Y6-report.md.
