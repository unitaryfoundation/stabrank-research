---
id: S4496
aliases: [S4496]
kind: theorem
title: orbit-closed full-support rank - for n >= 9 a symmetric f with delta(F) >= 1 has C(n, delta(F)) <= fs_{S_n}(f) <= 6 C(n, delta(F)), so every layer has order 2^(H(1/4) n)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S1663, S1665, S4495]
assumes: []
concludes: []
related: [S1666, S1664, S4499]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T10.md]
superseded_by:
tags: [symmetry, full-support, Dicke, orbit, literature-dependent, round39]
lean:
statement_sha: 2fdf93bc80394952
---

## Statement

For a symmetric $f$ on $\mathbb F_2^n$ let $\mathrm{fs}_{S_n}(f)$ be the least size of an $S_n$-invariant set $\mathcal F$ of normalised full-support phases with $f\in\mathrm{span}\,\mathcal F$. Let $n\ge9$, $f\ne0$ symmetric with weight function $F$, and $\delta=\delta(F)$ as in [[S4495]].

1. If $\delta=0$ then $\mathrm{fs}_{S_n}(f)\le4$.
2. If $\delta\ge1$, every linear combination of normalised full-support phases equal to $f$, closed under $S_n$ or not, has a term whose $S_n$-orbit has at least $\binom n\delta$ elements, and
$$\binom n\delta\le\mathrm{fs}_{S_n}(f)\le6\binom n\delta.$$
3. For all $0\le k\le n$, with $\delta_k=N_k-1\ge\lfloor(n-3)/4\rfloor$: $\binom n{\delta_k}\le\mathrm{fs}_{S_n}(\mathbf 1_{\Lambda_k})\le6\binom n{\delta_k}$.

## Description

Item (e) of the line, settled to a constant factor: $\mathrm{fs}_{S_n}(\mathbf 1_{\Lambda_k})=2^{H(1/4)n-\frac12\log_2n+O(1)}$, $H(1/4)=0.8112$, for every $k$ including the middle, and for $\delta_0$.

Upper bound: $\mathcal F_\delta$ of [[S4495]](2), of size at most $4\sum_{e\le\delta}\binom ne$. Since $\delta\le\lfloor n/4\rfloor$, consecutive binomials have ratio at most $\frac13$, so the sum is at most $\frac32\binom n\delta$. Lower bound: by [[S4495]](1) some term has defect at least $\delta$. Then [[S1665]](b) with $c=\delta-1$; its hypotheses hold, since $\frac{n-\delta}{\delta+1}\ge\frac{3n}{n+4}\ge\frac{27}{13}$ and $\delta+1\le\lfloor n/2\rfloor$ for $n\ge9$. The lower bound therefore rests on the literature theorem behind [[S1665]](b) (Dixon-Mortimer, Section 5.2). The rest does not.

Reading. The optimal closed sets use no quadratic terms at all, only products of one-qubit phases. So under $S_n$-closure, quadratic terms help by at most the factor 6. The jump from $2^{n/2}$, where non-closed decompositions of all symmetric functions live (S4481 of line L04), to $2^{0.81n}$ is the price of closure. This gives no bound on $\mathrm{fs}$ itself, since closing a decomposition costs up to $n!$. Clause 2 is the part that speaks about every decomposition: low-orbit phases never suffice.

Tests: $n=4$, $k=0$: 20 phases by [[S4495]], with weight check in the note (below the range $n\ge9$ of the lower bound). $n=7$, $k=0$: $\delta=1$ and 32 phases. $\delta=0$: 4-periodic weight functions.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 6 (Theorem 6.2).

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T10.md`): Correct. Upper bound $4\cdot\frac32\binom n\delta$ holds. Lower bound is S4495(1) plus S1665(b) with $c=\delta-1$; binomial hypothesis rechecked for $n\ge9$; ray orbit equals phase orbit since $S_n$ fixes $0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
