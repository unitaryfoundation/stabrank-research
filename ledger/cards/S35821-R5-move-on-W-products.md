---
id: S35821
aliases: [S35821]
kind: lemma
title: R5 move on W products - terms sharing a signed Pauli whose X-part has weight at least 2 in block B2 cost gamma(a, b-2) extra, and a common stabilizer group with X-parts of dimension at least 3 always has such a Pauli
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S34250]
assumes: []
concludes: []
related: [S33801, S34101, S0316, S35823]
proofs: [attacks/round54-second-layer/02-exact-cancellation.md]
referees: [attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md]
superseded_by:
tags: [W-state, product, Pauli-projection, structure, second-layer]
lean:
statement_sha: a3f607475ebf589a
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ with blocks $B_1,B_2$ of sizes $a,b$ ($W_0=0$). Let $T$ be a finite set of stabilizer states with $W_a\otimes W_b\in\operatorname{span}T$, $Q$ a Hermitian Pauli operator with $X$-part $v$, $\lambda\in\{\pm1\}$ and $T_{Q,\lambda}=\{t\in T:Qt=\lambda t\}$. If $|v\cap B_2|\ge2$ then $|T|\ge|T_{Q,\lambda}|+\gamma(a,b-2)$, and symmetrically for $B_1$. Moreover, every linear subspace of $\mathbb F_2^n$ of dimension $\ge3$ contains a vector of weight $\ge3$; hence if two elements $t\ne u$ of $T$ have $\dim\mathrm{Inv}(u/t)\ge3$ on $A_t\cap A_u$, then $|T|\ge2+\min(\gamma(a-2,b),\gamma(a,b-2))$.

## Description

Apply $\frac12(I-\lambda Q)$ (kills $T_{Q,\lambda}$, maps other terms to stabilizer states or $0$) and restrict two coordinates of $v\cap B_2$ to $0$: $Q(W_a\otimes W_b)$ vanishes there and $W_a\otimes W_b$ restricts to $W_a\otimes W_{b-2}$. The weight claim: a 3-dimensional subspace supported on $m$ coordinates has total weight $4m$, so all weights $\le2$ force $m\le3$, impossible. With [[S34250]](a) (common signed stabilizers have exactly the $X$-parts $\mathrm{Inv}$), and since a weight-$\ge3$ vector has weight $\ge2$ in one of two blocks, the last clause follows.

The block form of the round-21 move R5 and of [[S33801]] (which at $k=2$ restricts three coordinates of $\delta_{n,2}$, gaining two terms per three coordinates). On $W_a\otimes W_b$ the gain is two terms per two coordinates, which is what [[S35823]] uses.

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Sections 1.1 (Lemma 1) and 1.2 (Lemma 2(b)).

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md (fixes listed there).
