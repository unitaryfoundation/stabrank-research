---
id: S42902
aliases: [S42902]
kind: theorem
title: reduction - EXT_gamma (S39565) implies CAP_gamma (S42900) with the same constants, since f*(d) <= S_opt(d)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-merge-bound
uses: [S2301, S4550]
assumes: [S39565]
concludes: [S42900]
related: [S2305, S41811, S41673]
proofs: [attacks/auto-S41673-merge-bound/README.md#01-merge-bound]
referees: [attacks/auto-S41673-merge-bound/referees.md#02-referee-s42901-s42902]
superseded_by:
tags: [reduction, capture, extent, rank-extent, T-state]
lean:
statement_sha: 6a07b5acd968bd59
---

## Statement

For every $d\ge1$, $f^*(d)\le\mathcal S_{\rm opt}(d)$, where $f^*$ is as in [[S42900]] and $\mathcal S_{\rm opt}$ as in [[S39565]]. Consequently, if EXT_gamma ([[S39565]]) holds with constants $\gamma<\frac12$ and $C$, then CAP_gamma ([[S42900]]) holds with the same $\gamma$ and $C$.

## Description

For a unit $v\in W$ and a stabilizer decomposition $v=\sum_ic_it_i$, $|\langle v|T^{\otimes n}\rangle|\le\|c\|_1F^{n/2}$ (stabilizer fidelity of $T^{\otimes n}$ is $F^n$, [[S4550]]), so $|\langle v|T^{\otimes n}\rangle|^2\le\xi(v)F^n$ ([[S2301]]). As $\chi(v)\le\dim W=d$, $\xi(v)\le\mathcal S_{\rm opt}(d)$. Maximise over unit $v\in W$. This is the argument of [[S2305]](1) with $\mathcal S_{\rm opt}$ in place of $\mathcal S$. Proof: `attacks/auto-S41673-merge-bound/README.md#01-merge-bound`, Proposition 3.

## Evidence

Proof file, Section 4.

## History

- 2026-12-02 created by agent D (claim PR #87, ids S42900-S42939).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S41673-merge-bound/referees.md#02-referee-s42901-s42902`.
