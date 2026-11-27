---
id: S34820
aliases: [S34820]
kind: question
title: LG with polynomial constants - is there alpha < 2 with a cancelling group of E-multiplicity at most K nonzero on at most C_0 K^alpha |G| weight-3 points, for every K
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34736]
assumes: []
concludes: []
related: [S34737, S34739, S34740, S34730, S33281]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, open]
lean:
statement_sha: 0ccafdba7904af30
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$. Are there $\alpha<2$ and $C_0$ such that for every $K\ge1$, every $n$, every finite set $G$ of stabilizer states on $n$ qubits and all nonzero coefficients $c_s$ with $\sum_{s\in G}c_ss=0$ on $E_n$ and $\#\{s\in G:x\in\operatorname{supp}s\}\le K$ for every $x\in E_n$, the function $\sum_sc_ss$ is nonzero at no more than $C_0K^\alpha|G|$ points of weight $3$?

## Description

The uniform, polynomial-constant form of the linear group lemma [[S34736]]. Line 68's reduction S34737(b) assumes exactly this, not S34736: LG$(K)$ for every $K$ with an arbitrary constant (for instance $C(K)=K^K$) gives no bound at $K=|T|$. Carded by referee line 71 so that the chain to [[S33281]] runs through a card whose hypothesis is the one actually used.

By [[S34821]] it implies the polynomial group lemma [[S34739]] with $\beta=1+\alpha<3$, hence $\chi(D^n_3)\ge c\,n^{3/(1+\alpha)}$ by [[S34740]]; $\alpha\le\frac12$ gives the quadratic third layer. Known: $K=1$ holds with constant $26$ ([[S34733]](a)). Bounded-size groups: [[S34730]].

## Evidence

`attacks/round52-first-rungs/71-referee-68.md`, Section 1.5 (S34737); `attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Proposition 1.7(b).

## History

- 2026-11-22 created in round 52 by referee line 71 (fix for the `concludes` field of S34737).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
