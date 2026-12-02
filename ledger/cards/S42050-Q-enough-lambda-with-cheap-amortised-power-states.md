---
id: S42050
aliases: [S42050]
kind: question
title: Q RATES - are there enough lambda in Q(zeta_8) whose power states (|0>+lambda|1>)^l have amortised exact T-rate below 1.6415
status: refuted
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-vandermonde-heights
uses: [S0001, S42047]
related: [S42052, S42049, S42161, S41810, S42980, S42981]
proofs: []
referees: []
superseded_by:
tags: [T-state, exponent, T-count]
lean:
statement_sha: 18fdf0d2f9514674
---

## Statement

With $r(\lambda)$ as in [[S42047]], $A=0.02298134$, $\alpha\theta=0.46010\cdot0.42895$ and $h$ the binary entropy: are there finitely many $\lambda\in\mathbb Q(\zeta_8)$ and numbers $\delta_\lambda\in[0,1/2)$ with $\sum_\lambda\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+0.014\,r(\lambda)<A$ for every $\lambda$?

## Description

What it asks. Equivalently, whether $\sum_\lambda h^{-1}\big(\max(0,A-0.014\,r(\lambda))\big)>1-\alpha\theta=0.80264$ (strictly, with room) over finitely many $\lambda$. By [[S42052]] only $\lambda\in\mathbb Q(\zeta_8)$ count, the five stabilizer values $0,\pm1,\pm i$ have rate $0$, all others have rate at least $\max(1,\log_2H(\lambda))$, and the twelve Clifford images of $|T\rangle$ have rate exactly $1$. By the census of [[S42049]], a yes needs about $716$ values of rate strictly between $1$ and $1.6415$ (each contributes less than $0.000761$; rate-$\le1$ values contribute at most $0.258$), so it needs amortised exact synthesis of $P_\lambda^{\otimes l}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, well below the single-copy $T$-count for hundreds of $\lambda$ (single-copy synthesis gives integer rates, and $T$-count $1$ gives only the twelve values).

A yes gives $c_T\ge0.014$ by [[S42047]] (recorded as the reduction [[S42051]]).

## History

- 2026-12-02 created by agent A (claim PR #49, ids S42047-S42079).
- 2026-12-02 answered **no**, status `refuted` (the positive answer is false), by [[S42981]] (refereed twice). The code-mass height bound [[S42980]] caps the sum $\sum_\lambda h^{-1}(A-0.014\,r(\lambda))$ at $0.5587<0.80264$, so no finite choice of $\lambda$ and $\delta_\lambda$ works. The reduction [[S42051]] stays true but is now vacuous. Claim PR #90.
