---
id: S35653
aliases: [S35653]
kind: theorem
title: reduction - UD (S35651), even for decompositions of size chi + 3, implies chi(D^n_3) >= c n^2/log n (S35652); same for its fractional and mean-square forms at size O(chi)
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35610]
assumes: [S35651]
concludes: [S35652]
related: [S35654, S34670, S35500, S35505]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: []
superseded_by: S35610
tags: [Dicke, third-layer, dimension, padding, reduction]
lean:
statement_sha: 2e86055cb58db2eb
---

## Statement

(a) If [[S35651]] holds with constant $C$ (or only for decompositions $T$ with $|T|\le\chi(D^n_3)+3$), then [[S35652]] holds with every $c<\frac1{3C^2}$.
(b) Let $\eta\in(0,1]$, $C\ge1$, $D(K)=C\sqrt{K\log_2K}+C$. Suppose that for all large $n$ every decomposition $T$ of $\delta_{n,3}$ by odd stabilizer states with $|T|\le(1+3/\eta)\chi(D^n_3)+3$ either has a weight-3 point at least a fraction $\eta$ of whose covering terms have support dimension $\le D(|T|)$, or (in a second version) has $\sum_{s\in T,\ \mathrm{supp}\,s\cap\Lambda_3\ne\emptyset}(\dim\mathrm{supp}\,s)^2\le|T|D(|T|)^2$. Then $\chi(D^n_3)\ge c_{\eta,C}\,n^2/\log_2n$ for large $n$.

## Description

Pad an optimal decomposition by [[S35650]]: with $m=1$ the term $\phi_\ell$ of dimension $n-1$ covers every triple, so UD gives $n-1\le C\sqrt{(\chi+3)\log_2(\chi+3)}+C$, and $\log_2(\chi+3)\le3\log_2n$. With $m=\lceil\chi/\eta\rceil$ every triple has fewer than a fraction $\eta$ of low covering terms, and the mean square is $\ge(n-1)^2/(4+\eta)$, so $D(|T_m|)\ge(n-1)/\sqrt{4+\eta}$.

Meaning: UD and all its universal weakenings by fraction or mean square are as strong as near-CR; the reading "UD with [[S35500]] gives $n^{3/2}$" undersells UD. Also, S35500 needs dimension bounds on all terms realising patterns, not only on covering terms.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.1 (Theorem 1.2).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35610 (referee).
