---
id: S33801
aliases: [S33801]
kind: theorem
title: stabilizer-sharing bound - in a decomposition T of D^n_k at most |T| - chi(D^(n-k-1)_k) terms share a Pauli stabilizer of X-weight >= k+1
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0316]
assumes: []
concludes: []
related: [S33286, S33287, S33561, S33800, S33802, S33804]
proofs: [attacks/round52-first-rungs/39-twist-rigidity.md]
referees: [attacks/round52-first-rungs/44-referee-39.md]
superseded_by:
tags: [Dicke, third-layer, structure, projection]
lean:
statement_sha: d1216a76daf78352
---

## Statement

Let $1\le k<n$, let $T$ be a finite set of stabilizer states with $\delta_{n,k}=\sum_{|x|=k}|x\rangle\in\operatorname{span}T$, let $Q$ be a Hermitian Pauli operator with $X$-support $S$, $w=|S|$, and $\lambda\in\{\pm1\}$. Put $T_{Q,\lambda}=\{s\in T:Qs=\lambda s\}$. Then $|T_{Q,\lambda}|\le|T|-\chi\big(\tfrac12(I-\lambda Q)\delta_{n,k}\big)$, and $\chi\big(\tfrac12(I\pm Q)\delta_{n,k}\big)$ is at least $\chi(D^n_k)$ if $w$ is odd, at least $\chi(D^{n-k-1}_k)$ if $w\ge k+1$, and at least $\chi(D^{n-k}_k)-1$ if $w=k$ is even. In particular, at $k=3$, if $|T|=\chi(D^n_3)+e$ then $|T_{Q,\lambda}|\le e+\chi(D^n_3)-\chi(D^{n-4}_3)$ for every $Q$ of $X$-weight $\ge4$.

## Description

The Pauli projector $\frac12(I-\lambda Q)$ kills the terms with $Qs=\lambda s$ and maps the others to stabilizer states or $0$. Lower bounds: for odd $w$, $Q\delta$ lies in the other parity sector and the sector projector returns $\frac12\delta_{n,k}$ (this case is [[S0316]]); for $w\ge k+1$, restrict $x_{S'}=0$ for $S'\subseteq S$ with $|S'|=k+1$, which kills $Q\delta_{n,k}$ (supported on $\Lambda_k+S$) and leaves $\frac12\delta_{n-k-1,k}$; for $w=k$ restrict $x_S=0$, leaving $\frac12(\delta_{n-k,k}\pm c|0\rangle)$. For even $2\le w<k$ the same restriction leaves a skip state $\delta_{n-w,k}+\gamma$, $\gamma$ a unimodular weighting of $\Lambda_{k-w}$; at $k=3$, $w=2$ (the anchored twists of [[S33800]]) route file Lemma 1.5 gives only $\max(\frac12\chi(D^N_3),\chi(D^N_3)-\lceil N/2\rceil)$ for it. At $X$-weight $0$ the statement is the restriction and pair-cut bounds [[S33286]], [[S33287]].

Meaning: in a near-optimal decomposition of the third layer, a non-diagonal Pauli stabilizer of $X$-weight $\ge4$ is shared by at most $e$ plus four Pascal increments' worth of terms. Through [[S33800]] this bounds every co-twisted family of the lifting identity [[S33561]], which is what [[S33802]] and [[S33804]] use. At layer $2$ every non-diagonal Pauli is bounded ($w=2$ is the case $w=k$).

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Section 1.2 (Theorem 1.2) and Section 1.5 (Lemma 1.5).

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/44-referee-39.md (fixes listed there).
