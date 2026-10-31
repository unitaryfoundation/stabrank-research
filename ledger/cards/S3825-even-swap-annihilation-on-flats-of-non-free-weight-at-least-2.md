---
id: S3825
aliases: [S3825]
kind: lemma
title: Even-swap annihilation on weight-3 layer points of flats avoiding Lambda_0 and Lambda_1
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2561, S2700, S2721]
assumes: []
concludes: []
related: [S2723, S3826, S3827, S3828]
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [dicke, layer-3, affine-flats, even-swap-annihilation, successor]
lean:
statement_sha: 6aff938737d4a0f7
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be an affine flat with $A\cap(\Lambda_0\cup\Lambda_1)=\emptyset$, i.e. $0\notin A$ and $s_1(A)=0$ ([[S2721]](1)). Then every $x\in A\cap\Lambda_3$ has $p=0$ in [[S2561]], so it meets every non-zero column class of $A$ in at most one coordinate, and, with $N_r^{\mathrm{odd}}(A)$ as in [[S2561]],
$$|A\cap\Lambda_3|=s_0(A)N_2^{\mathrm{odd}}(A)+N_3^{\mathrm{odd}}(A).$$
If moreover $w_{\min}(A)\ge3$, then $N_2^{\mathrm{odd}}(A)=0$ and $|A\cap\Lambda_3|=N_3^{\mathrm{odd}}(A)$.

## Description

The identity part of clause 3 of the refuted [[S2723]]. Notation $N_r^{\mathrm{odd}}$ from [[S2561]]; $N_2^{\mathrm{odd}}(A)$ equals $P_b(A)$ of [[S2700]].

The two exact identities of the root, clauses 1 and 2, need no new card: they are [[S2700]](1),(2). The root's claim $|\Lambda_3^{(2)}(A)|=0$ at $0\in A$ is false ($n=3$, $M=(1\ 1\ 0)$, $b=0$ has $111\in\Lambda_3^{(2)}(A)$, `attacks/round35-repair/referee-R06.md`); the true statement is $\mathcal F_{3,1}(A)=\emptyset$ in [[S2700]](1).

Proof: route 22 Theorem 4.1(3). Put $s_b(A)=0$ in [[S2700]](2). In [[S2561]], $j+2p+r=3$ and $r\ge w_0(\bar A)\ge2$ force $p=0$.

Dropped: the root's phrase "completely independent of $s_0(A)$ and $d_{\mathrm{pair}}(A)$". It is loose, since $N_3^{\mathrm{odd}}$ is a function of the $s_v(A)$, which determine $d_{\mathrm{pair}}(A)$.

## Evidence

Route 22, Theorem 4.1 clause 3 and first lines of proof (3). Checked by `attacks/round35-repair/referee-R06.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2723, clause 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. $r\ge w_0(\bar A)\ge2$ and $j+2p+r=3$ leave only $(j,p,r)=(1,0,2),(0,0,3)$; this gives the identity, and $w_{\min}\ge3$ kills $N_2^{\mathrm{odd}}$. |
