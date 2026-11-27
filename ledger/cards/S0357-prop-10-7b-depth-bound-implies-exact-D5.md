---
id: S0357
aliases: [S0357]
kind: theorem
title: Prop 10.7b: depth <= C M^theta, theta < 3/10, for rank-attaining decompositions of the layer gives chi(D^n_5) >= n^(2+eta); log depth gives (n/log n)^5
status: refereed
priority: archived
date: 2026-10-03
round: attacks/round24-k5
uses: [S0001, S0004, S0041, S4170]
assumes: [S0056]
concludes: [S0045]
related: [S0111, S0055, S4234]
proofs: [attacks/round24-k5/10-exact.md]
referees: [attacks/round24-k5/11-referee-10.md, attacks/round36-referee/referee-N63.md]
superseded_by:
tags: [exact, 2-adic, Dicke, reduction]
statement_sha: 807822b3cfb9e10e
---

## Statement

Suppose there are $C$ and $\theta<\frac3{10}$ such that every rank-attaining exact decomposition of $\mathbf 1_{\Lambda_5}$ with $M$ terms has high-piece depth $e_H(T)\le CM^\theta$ at every threshold $T$; this holds in particular if every such decomposition has 2-adic depth at most $CM^\theta$ ([[S0056]]). Then $\chi(D^n_5)\ge n^{2+\eta}$ for some $\eta=\eta(\theta)>0$ and all large $n$ ([[S0045]]). If instead $e_H(T)\le C\log M$ at every threshold, then $\chi(D^n_5)=\Omega((n/\log n)^5)$.

## Description

Reduction card for Conj 10.7a. Proposition 10.7b of round 24 route 10, until now cited only through the conjecture card [[S0056]]. Proof: if $M=\chi\le n^{2+\eta}$, the exact residual [[S0054]] at $T=n^{3/5-\eta}$ forces $e_H(T)>\frac25(T+1-a_N)-3\ge\frac15n^{3/5-\eta}$, while the hypothesis gives $e_H\le Cn^{(2+\eta)\theta}$; $2\theta<3/5$ gives a contradiction for small $\eta$. Log form: the same at $T=O(\log n)$. The one-decomposition, one-threshold sharpening is [[S0111]].

## Evidence

`attacks/round24-k5/10-exact.md` (Proposition 10.7b); referee `attacks/round24-k5/11-referee-10.md` §3.2 (Correct, implication re-derived, log form included).

## History

- 2026-10-03 card created from round 24 route 10 so that S0056 and S0155 can cite it; status refereed on the existing round-24 referee record.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N63.md`): Correct. Both forms re-derived from S4170 clause 4, at $T=\lfloor n^{3/5-\eta}\rfloor$ and at $T=O(\log n)$, for $\eta<(\frac35-2\theta)/(1+\theta)$. Does not need S0054's failed clause. |
- 2026-10-31 Per attacks/round36-referee/referee-N63.md, the pointer invokes S4170 clause 4 directly, while S0054 is only in the Description and cannot supply the log form.
- 2026-10-31 N63: the proof invokes S4170 clause 4, not S0054, including at the log form; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
