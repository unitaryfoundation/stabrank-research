---
id: S42946
aliases: [S42946]
kind: theorem
title: reduction - rank-extent of degree 16 (S42122) implies CAP_16 (S42941), since f*(d) <= S_opt(d)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S2301, S4550]
assumes: [S42122]
concludes: [S42941]
related: [S42940, S2305, S42120, S42123, S42947]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, extent, rank-extent, T-state]
lean:
statement_sha: 9732e34282c5c363
---

## Statement

For every $d\ge1$, $f^*(d)\le\mathcal S_{\rm opt}(d)$, with $f^*$ as in [[S42940]] and $\mathcal S_{\rm opt}$ as in [[S42120]]. Consequently, if [[S42122]] holds with constant $A$, then [[S42941]] holds with the same $A$.

## Description

NORM-BASED.
- For a unit $v\in W$ and any decomposition $v=\sum_ic_it_i$ into normalised stabilizer states, $|\langle v|T^{\otimes n}\rangle|\le\|c\|_1F^{n/2}$, by [[S4550]] with $\ell=n$.
- So $|\langle v|T^{\otimes n}\rangle|^2\le\xi(v)F^n$, with $\xi$ the extent of [[S2301]].
- $\chi(v)\le\dim W$, so $\xi(v)\le\mathcal S_{\rm opt}(\dim W)$.
- Maximise over unit $v\in W$.

This is the argument of [[S2305]](1). The same inequality appears as S42902 in pull request 87. Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Lemma B and Proposition R4.

## Evidence

Proof file, Lemma B.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct with minor fixes; the fix is applied: [[S42940]] was moved from `uses` to `related`, since it supplies only the definition of $f^*$. Referee file `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`.
