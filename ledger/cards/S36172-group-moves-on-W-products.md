---
id: S36172
aliases: [S36172]
kind: proposition
title: group moves on W products - an abelian Pauli group whose nonidentity X-parts have two ones on P inside one block kills every wrong-sign eigenvector at the cost of |P| coordinates; rank H <= |P| - 1
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0373]
assumes: []
concludes: []
related: [S33193, S33190, S35821, S36171, S36173]
proofs: [attacks/round54-second-layer/12-past-three-quarters.md]
referees: []
superseded_by: S36240
tags: [W-state, product, lower-bound, row-step, technique]
lean:
statement_sha: f2a3919140e5d6b1
---

## Statement

Let $T$ be a finite set of stabilizer states whose span contains $W_a\otimes W_b$ (blocks $B_1\sqcup B_2$, $|B_1|=a$, $|B_2|=b$), let $H$ be an abelian group of Hermitian Pauli operators with $-I\notin H$, let $\varepsilon:H\to\{\pm1\}$ be a homomorphism, and let $P\subseteq B_1$ be such that every $Q\in H\setminus\{I\}$ has $X$-part $v_Q$ with $|v_Q\cap P|\ge2$. Put $T_{H,\varepsilon}=\{s\in T:\ Qs=-\varepsilon(Q)s\ \text{for some}\ Q\in H\}$. Then
$$|T|\ \ge\ |T_{H,\varepsilon}|+\chi\big(W_{a-|P|}\otimes W_b\big)\qquad(\chi(W_0\otimes W_b):=0),$$
and $H$ is elementary abelian of rank at most $|P|-1$.

## Description

Group form of [[S33193]](i): there each generator contributes one named term; here every term that is an eigenvector of some element of $H$ with the eigenvalue opposite to $\varepsilon$ dies (the route file writes $\chi$ for $\varepsilon$). Proof: $\Pi=|H|^{-1}\sum_{Q\in H}\varepsilon(Q)Q$ is the projector onto the $\varepsilon$-eigenspace, $\Pi Q=\varepsilon(Q)\Pi$, so $\Pi s=0$ for $s\in T_{H,\varepsilon}$; Pauli projections and the restriction $\langle0_P|$ keep stabilizer states or kill them ([[S0373]]); for $Q\ne I$ the support $\{e_i+e_j+v_Q\}$ of $Q(W_a\otimes W_b)$ has nonzero $P$-part, so $\langle0_P|\Pi(W_a\otimes W_b)=|H|^{-1}W_{a-|P|}\otimes W_b$. Rank: $Q\mapsto(v_Q)_P$ is an injective homomorphism onto a binary code of minimum distance $\ge2$. With $H=\{I,Q\}$ and an R5 pair this is [[S35821]]. The rate $|T_{H,\varepsilon}|/|P|$ decides the slope an induction can reach ([[S36173]]): rate $1$ gives [[S36171]], and rate above $1$ needs more dying terms than independent Paulis.

## Evidence

`attacks/round54-second-layer/12-past-three-quarters.md`, Section 1.4 (Proposition 3).

## History

- 2026-11-22 created in round 54 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S36240 (referee).
