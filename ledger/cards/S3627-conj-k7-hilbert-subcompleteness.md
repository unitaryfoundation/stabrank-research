---
id: S3627
aliases: [S3627]
kind: conjecture
title: Conj - at k=7 the jump 4-atoms and Ov_5 have Hilbert function at most (1-delta) C(n,7) for every decomposition of rank n^(2+eps)
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S3624, S3625]
assumes: []
concludes: []
related: [S3273, S3103, S0622, S3569, S3628, S3621]
proofs: []
referees: []
superseded_by:
tags: [round35, k7, conjecture, hilbert-function, jump-cells]
lean:
statement_sha: c0f18483c28169d8
---

## Statement

There are $\epsilon,\delta>0$ and integers $e_{\mathrm{sh}},\Delta_3,\Delta_4,d\ge0$ such that for all large $n$, every exact decomposition of $\mathbf 1_{\Lambda_7}$ with coefficients in $\mathbb Q(i)$ and at most $n^{2+\epsilon}$ pieces satisfies, for some choice of the solutions $f$ in the web of S3625 at $k=7$,
$$h_{\mathcal J}(7)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(7)\le(1-\delta)\binom n7,$$
with $h$ the Hilbert function of a subset of $\mathbb F_2^n$.

## Description

Successor of S3273, with the Hilbert function in place of the in-layer count and with symbols that are defined ("balanced", "witness component" and $C$ in S3273 are not). The in-layer statement does not feed the closure. S3621 gives $x_*\in\mathrm{cl}_7(E)$, which contradicts nothing: $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$ meets every hypothesis of S3621 with $E\cap\Lambda_k=\emptyset$. R16 makes the same point for S3103 and S3104.

A weaker hypothesis would do. It suffices to find $y\in\Lambda_7\setminus E$ with $y\notin\mathrm{cl}_7(E\cap W_y)$, for instance a flat through $y$ inside $W_y=\{x\supseteq y\}$, of codimension $\le7$ in $W_y$, disjoint from $E$.

Status of this card: parked on purpose. It is a reformulation. If $\chi(D^n_7)>n^{2+\epsilon}$ for all large $n$, the statement holds vacuously, and conversely it implies that bound (S3628). So it is equivalent to S0622 at $k=7$, up to the value of $\epsilon$. It records the form the residual problem takes and does not make the problem easier.

Support-level proofs are impossible. S3569 realizes jump cells whose cores exhaust $\Lambda_7$ on $O(n^2\log n)$ flats, below the range here, and one 5-overlap flat of dimension $\alpha n$ has Hilbert function about $\alpha^7\binom n7$. A proof has to use coefficients and the web condition. S3569 is not a counterexample: its family is not known to carry an exact decomposition.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 6.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3273.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: parked, as S3627 is equivalent to S0622 at $k=7$; the withdrawn stub cards-succ-01/S3627-conj-k7-local-closure-escape.md is omitted.
