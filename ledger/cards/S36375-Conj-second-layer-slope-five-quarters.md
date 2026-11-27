---
id: S36375
aliases: [S36375]
kind: theorem
title: Conj - second layer slope five quarters - liminf chi(D^n_2)/n >= 5/4 and liminf gamma(m,m)/m >= 5/2
status: proved
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0301, S37385]
assumes: []
concludes: []
related: [S36171, S35867, S1125, S0338, S32867, S36373, S36374]
proofs: [attacks/round56-milestone/corollaries-of-the-milestone.md]
referees: []
superseded_by:
tags: [Dicke, W-state, second-layer, lower-bound, NORM-BASED]
lean:
statement_sha: 4aa3cd667d4ab908
---

## Statement

$\liminf_{n\to\infty}\chi(D^n_2)/n\ge\frac54$ and $\liminf_{m\to\infty}\gamma(m,m)/m\ge\frac52$, where $\gamma(a,b)=\chi(W_a\otimes W_b)$.

## Description

A rung strictly between the refereed slope one ([[S36171]]: $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$, $\gamma(m,m)\ge2m-o(m)$) and the ratio-unbounded conjecture [[S35867]]; implied by [[S35867]], [[S1125]] and [[S0338]]. The second clause gives the first for even $n$ via $\chi(D^{2m}_2)\ge\gamma(m,m)$ ([[S0320]]); the reduction [[S36374]] proves, under its hypothesis, the stronger $\gamma(a,b)\ge a+b+\frac12\min(a,b)-o(m)$ for all $a,b\le m$ with $\min(a,b)$ above a threshold $O(\sqrt{m\log m})$, which gives both clauses for all $n$. It is the bound that moves of rate $\frac32$ at near-balanced cells yield (in either block), the first rate past the cap [[S36173]](a).

Settled 2026-11-24 by [[S37385]]: both ratios tend to infinity, since $m^{1/5}\,2^{-O(\sqrt{\log m})}\to\infty$.

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Section 1.4.

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-24 closed: follows from [[S37385]] (`attacks/round56-milestone/corollaries-of-the-milestone.md`, Corollary 4). Kind changed from conjecture to theorem, status proved, `uses` += S37385, tag `conjecture` removed, NORM-BASED added (inherited from S37385). Not refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
