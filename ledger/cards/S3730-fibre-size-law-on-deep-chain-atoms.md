---
id: S3730
aliases: [S3730]
kind: theorem
title: fibre size law on the atoms of a deep two-strand lift - the fibre over N_0 has size |gamma|^2
status: refuted
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S1680, S2282, S3729]
assumes: []
concludes: []
related: [S3532, S2283, S1546, S1322, S4293]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
superseded_by: S4293
tags: [lossless-lifts, vertical-fiber, complement-atoms, two-strand-chain, round35]
lean:
statement_sha: 31107a21fc4aa6ed
---

## Statement

In the setting and under the hypothesis of [[S3729]], let $x\in N_0\times\{0\}$ and $F_x=\{y:\tilde t(x,y)=1\}$. Then $\gamma=\sum_{y\in F_x}\varphi(y)$ and $|F_x|=|\gamma|^2$. In particular $|F_x|=1$ if and only if $\gamma\in\mu_4$, and if $\varphi=\mathbf 1_k$ then $\gamma=1$.

## Description

Successor of clauses (2) and (3) of [[S3532]]. The root claimed $|F_x|=1$ always, from a chain model with one root piece; the chain has the root pair ([[S0662]], $M=4L+2$), and the singleton claim is false: $\tilde t=c_0\otimes(1,1)$, $\varphi=(1,i)$ is a deep lift in regime (a) with $|F_x|=2$ (note, Section 8). The true law comes from [[S2282]](3): $b_z(x)=\gamma s'_{u^0}(x,z)$ has modulus $|\gamma|$ for every $z$, and $b_z(x)$ is the Walsh transform of $\varphi\mathbf 1_{F_x}$, so Parseval on $\mathbb F_2^k$ gives the size. The same holds on $N^j_a\times\{j\}$, $1\le j\le L-1$, with $n^j_a$ for $\gamma$. For $\varphi=\mathbf 1_k$ this sharpens the value list $\{0,1,2,\dots,2^k\}$ of [[S2283]](2) to $\{0,1\}$. The odd-unit remark of [[S3532]](3) is the equivalence stated here.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Sections 6 and 8. New in this repair note; not in route 14. Needs a referee.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N72.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Wrong. Example K2 below, $L=3$, $k=2$, $\varphi=(-1)^{y_1y_2}$, regime (a), $\gamma=2$: $\lvert F_x\rvert=2\ne4=\lvert\gamma\rvert^2$. Also $k=0$: regime (b) is vacuous, $t_L$ has $\gamma=0$, not $1$. |
- 2026-10-31 Example K2, attacks/round36-referee/referee-N72.md: fibre size 2, $|\gamma|^2=4$. S4293 keeps the phase-sum formula, and the size law under support preservation. attacks/round36-referee/Y13-report.md.
