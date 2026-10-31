---
id: S0054
aliases: [S0054]
kind: theorem
title: exact residual: a cheap exact decomposition has (1-o(1))N deep layer points
status: deprecated
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047, S4170]
proofs: [attacks/round24-k5/10-exact.md]
referees: [attacks/round24-k5/11-referee-10.md]
tags: [exact, Dicke, 2-adic, reduction]
superseded_by: S4234
statement_sha: 054d45d6ba29084f
---

## Statement

(Thm 10.1 / Cor 10.2, pointwise exact closure at three rates.) If $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ exactly with $M\le n^{2+\epsilon}$, then for every $T\le n^{3/5-\epsilon}$ at least $(1-o(1))N$ layer points are deep: they are not in the degree-5 closure of the low supports and are covered only through pieces whose coefficients have large negative $\varpi$-adic valuation.

## Description

The reduction that defines the current frontier: [[S0045]] is equivalent to showing that cheap exact decompositions cannot be that deep. Depth alone is cheap ([[S0055]]), so the missing ingredient is optimality of rank-attaining decompositions ([[S0057]]). Junk reformulation: $|\chi(D^n_5)-\chi(J)|\le n+4$ with $J=\mathbf 1\{|x|\equiv1\ (4),\ |x|\ge9\}$ (improved from $\lceil n/2\rceil+4$).

## Evidence

`attacks/round24-k5/REPORT.md` (Route 10 hand-back; REFEREED route 11).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-10 reading note (round 30 routes 02 and 09, `attacks/round30-structure/09-referee-02.md` item 7): "covered only through pieces whose coefficients have large negative valuation" is to be read through the definition of $\mathrm{Deep}_T$ in `10-exact.md` Cor 10.2, i.e. $\nu_T(y)>\frac2k(T+1-a_N)-3$, a property of the whole off-$U$ system at $y$ (every exact high web vanishing off $U\cup\Lambda$ has large valuation at $y$); the proof does not give that each individual piece through $y$ has a deep coefficient. Arguments that need a pointwise even cover of the layer by deep pieces must add that hypothesis (cf. [[S1644]]).
- 2026-10-30 Thm 10.1 at $k=5$ rests on S4170(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N63.md`): Overclaimed. Final clause "covered only through pieces" with deep coefficients is not in the route: the proof gives $\nu_T(y)>$ threshold, a depth global over $H$. Read per piece, it implies open S0045, by padding. |
- 2026-10-31 Overclaimed, attacks/round36-referee/referee-N63.md: the per-piece final clause is not proved and would imply S0045. Replaced by S4234; attacks/round36-referee/Y7-report.md.
