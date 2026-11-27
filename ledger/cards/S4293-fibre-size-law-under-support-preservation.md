---
id: S4293
aliases: [S4293]
kind: theorem
title: fibre law on the root atom - gamma is the phase sum over the fibre, and under support preservation the fibre has size |gamma|^2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S1680, S4291, S4292]
assumes: []
concludes: []
related: [S3730, S3532, S2283, S1546, S1322]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [lossless-lifts, vertical-fiber, complement-atoms, two-strand-chain, round36]
lean:
statement_sha: 9e42eef3a6706a47
---

## Statement

In the setting of [[S4292]], let $x\in N_0\times\{0\}$ and $F_x=\{y:\tilde t(x,y)=1\}$. Then $\gamma=\sum_{y\in F_x}\varphi(y)$. If moreover (S) holds, then $|F_x|=|\gamma|^2$; in particular $|F_x|=1$ if and only if $\gamma\in\mu_4$, and if $\varphi=\mathbf 1_k$ and $\gamma\ne0$ then $\gamma=1$.

## Description

Successor of [[S3730]], which is refuted. Example K2 of `attacks/round36-referee/referee-N72.md` ($L=3$, $k=2$, $\varphi=(-1)^{y_1y_2}$, regime (a), $\gamma=2$) has $|F_x|=2\ne4$; there (S) fails at $z_2=1$. The first formula needs no hypothesis. The size law needs $b_z(x)=\gamma s'_{u^0}(x,z)$ for all $z$, which is [[S4291]](2) under (S), then Parseval on $\mathbb F_2^k$. The root's clause "$\varphi=\mathbf 1_k\Rightarrow\gamma=1$" also failed at $k=0$ with $\gamma=0$; hence the added $\gamma\ne0$. Without (S), $\gamma=1$ at $\varphi=\mathbf 1_k$ is open ([[S3733]]). The same law holds on $N^j_a\times\{j\}$, $1\le j\le L-1$, with $n^j_a$ for $\gamma$ ([[S4291]](3)).

## Evidence

`attacks/round36-referee/Y13-note.md` Sections 5 and 6. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13 as successor of S3730.
- 2026-10-31 Successor of S3730. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. $\gamma=c(x)=\Phi_\varphi\tilde t(x)$ needs no (S); Parseval under (S) gives $|F_x|=|\gamma|^2$; the two corollaries follow. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
