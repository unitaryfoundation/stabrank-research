---
id: S32863
aliases: [S32863]
kind: theorem
title: low-dimensional terms are rare - sum over terms of 2^(-dim span) <= r - ceil(n/2) + 1 + r 2^(2-n) for every decomposition of delta_{n,2}
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32861, S32862]
related: [S4100, S0345, S1125]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, averaging, structure]
lean:
statement_sha: 1d7bd3d224078519
---

## Statement

Let $n\ge6$ and let $T$ be a set of $r$ stabilizer states with $\delta_{n,2}\in\operatorname{span}T$. For $s\in T$ let $U_s$ be the linear span of the support of $s$. Then
$$\sum_{s\in T}2^{-\dim U_s}\ \le\ r-\lceil\tfrac n2\rceil+1+r\,2^{2-n}.$$
In particular, for every $t\ge0$ at most $2^t\big(r-\lceil\frac n2\rceil+1+r2^{2-n}\big)$ elements of $T$ have $\dim U_s\le t$.

## Description

[[S32861]] with $\mu$ uniform on the $2^n-2$ odd cuts $\Pi_{-Z^C}$ of [[S32862]](b): each costs at most one term below $\frac n2$, and kills $s$ iff $\mathbf 1_C\perp U_s$, which happens for at least $2^{n-\dim U_s}-2$ of them. So a decomposition with $\frac n2+K$ terms has at most $2^t(K+2)$ terms of span dimension $\le t$ (for $n$ large): all but $o(n)$ terms have dimension $\ge\log_2n-\omega(1)$. Together with the covering bound $\sum_sD_2(\dim A_s)\ge\binom n2$ (from [[S4100]]), restriction counting (each coordinate constant on at most $2K+1$ terms) and the $X$-projection cap, this is the profile of a hypothetical decomposition with $\frac n2+O(1)$ terms (route file, Theorem D). It is the input of the reductions [[S32868]] and [[S32870]].

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.4 (Theorem D, item D2).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
