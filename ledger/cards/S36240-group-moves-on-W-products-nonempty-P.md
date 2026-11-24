---
id: S36240
aliases: [S36240]
kind: proposition
title: group moves on W products, corrected - an abelian Pauli group whose nonidentity X-parts have two ones on a nonempty P inside one block kills every wrong-sign eigenvector at the cost of |P| coordinates; rank H <= |P| - 1
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0373]
assumes: []
concludes: []
related: [S36172, S33193, S35821, S36171, S36173]
proofs: [attacks/round54-second-layer/12-past-three-quarters.md, attacks/round54-second-layer/14-referee-12.md]
referees: [attacks/round54-second-layer/referee-S36240.md]
superseded_by:
tags: [W-state, product, lower-bound, row-step, technique]
lean:
statement_sha: 97250c772b55101b
---

## Statement

Let $T$ be a finite set of stabilizer states whose span contains $W_a\otimes W_b$ (blocks $B_1\sqcup B_2$, $|B_1|=a$, $|B_2|=b$), let $H$ be an abelian group of Hermitian Pauli operators with $-I\notin H$, let $\varepsilon:H\to\{\pm1\}$ be a homomorphism, and let $P\subseteq B_1$ be **nonempty** and such that every $Q\in H\setminus\{I\}$ has $X$-part $v_Q$ with $|v_Q\cap P|\ge2$. Put $T_{H,\varepsilon}=\{s\in T:\ Qs=-\varepsilon(Q)s\ \text{for some}\ Q\in H\}$. Then
$$|T|\ \ge\ |T_{H,\varepsilon}|+\chi\big(W_{a-|P|}\otimes W_b\big)\qquad(\chi(W_0\otimes W_b):=0),$$
and $H$ is elementary abelian of rank at most $|P|-1$.

## Description

Corrects [[S36172]], whose rank clause is false in the degenerate case $P=\emptyset$ (then the hypothesis forces $H=\{I\}$, of rank $0>|P|-1$); the inequality part of S36172 is true for every $P$ and is unchanged here. Proof (as in S36172): $\Pi=|H|^{-1}\sum_{Q\in H}\varepsilon(Q)Q$ is the projector onto the $\varepsilon$-eigenspace and $\Pi Q=\varepsilon(Q)\Pi$, so $\Pi s=0$ for $s\in T_{H,\varepsilon}$; Pauli projections and $\langle0_P|$ keep stabilizer states or kill them ([[S0373]]); for $Q\ne I$ the support $\{e_i+e_j+v_Q\}$ of $Q(W_a\otimes W_b)$ has nonzero $P$-part, so $\langle0_P|\Pi(W_a\otimes W_b)=|H|^{-1}W_{a-|P|}\otimes W_b$. Rank: $Q\mapsto(v_Q)_P$ is an injective homomorphism into $\mathbb F_2^P$ whose image has minimum weight $\ge2$, hence dimension $\le|P|-1$ for $P\ne\emptyset$. With $H=\{I,Q\}$ and an R5 pair this is [[S35821]]; group form of [[S33193]](i). The rate $|T_{H,\varepsilon}|/|P|$ decides the slope an induction can reach ([[S36173]]).

## Evidence

`attacks/round54-second-layer/12-past-three-quarters.md`, Section 1.4 (Proposition 3); `attacks/round54-second-layer/14-referee-12.md`, Section 3 (check and the degenerate case).

## History

- 2026-11-22 created in round 54 (wave 2) by referee A of line 12 (file 14), correcting S36172 (rank clause at $P=\emptyset$). If adopted, set `superseded_by: S36240` on S36172.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); proved; no independent referee yet.
- 2026-11-24 independent referee (`attacks/round54-second-layer/referee-S36240.md`): Correct. Both clauses re-derived; status refereed. Remark R1: [[S0373]](1) covers the slices $\langle0_P|$ but not, as written, a projector $\frac12(I\pm g)$ for a general Pauli $g$; that standard fact is proved in Section 2.3 of the report.
