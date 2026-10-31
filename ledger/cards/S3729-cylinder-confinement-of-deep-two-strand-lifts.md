---
id: S3729
aliases: [S3729]
kind: theorem
title: cylinder confinement of all pieces of a deep two-strand lift in V in the regimes of S2281 and S2282
status: refuted
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0662, S1680, S2180, S2280, S2281, S2282, S3727]
assumes: []
concludes: []
related: [S3533, S3532, S3530, S1546, S1322, S4292]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
superseded_by: S4292
tags: [lossless-lifts, cylinder-support, two-strand-chain, round35]
lean:
statement_sha: ddcdbf0b87b4b14e
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) of length $L\ge1$ with piece basis $\mathcal B$, rays $r_l$, $A_l=\mathrm{supp}\,r_l$ and $S_V=\bigcup_lA_l$. Let $c=\sum_lx_lr_l\in V\cap\mathbb Z[i]^{2^n}$ have depth $e^{\min}(V,c)=2L+\delta$, $\delta\in\{1,2\}$, and put $\gamma=c|_{N_0\times\{0\}}$. Let $\tilde t=\sum_l(x_l/\sigma_l)\tilde s_l\in\{0,1\}^{2^{n+k}}$ be a lift in $V$ ([[S1680]]) through a full-support stabilizer functional $\varphi$, with slices $s'_l(x,z)=\sigma_l^{-1}\sum_y\varphi(y)(-1)^{z\cdot y}\tilde s_l(x,y)$ and $b_z=\sum_lx_ls'_l(\cdot,z)$. Assume either (a) $\gamma\ne0$ and $\mathrm{supp}(b_z)\subseteq S_V$ for all $z\in\mathbb F_2^k$, or (b) $\delta=2$ and $\gamma\notin B_z(0)$ for all $z\ne0$, with $B_z$ as in [[S1680]]. Then for every $l\in\mathcal B$ and every $z$ one has $\mathrm{supp}(s'_l(\cdot,z))=A_l$, and $\mathrm{supp}(\tilde s_l)\subseteq A_l\times\mathbb F_2^k$ with a non-empty fibre over every $x\in A_l$.

## Description

Successor of the surviving part of clause (1) of [[S3533]]. In the chain the active set is all of $\mathbb F_2^k$ for every piece, so the root's $U$ and $d_0$ add nothing: [[S2282]](1) already says the root slices never vanish. The root's argument for $z\notin U_{u^0}$ is vacuous, and the case $d_0>0$ does not occur. The proof is the composition of [[S2282]](1),(2), [[S2281]](2) and [[S3727]]. The hypothesis pair (a), (b) is called regime (R) in the note and in [[S3730]]-[[S3733]].

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 6.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N72.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Wrong. Example K below, $L=3$, $k=1$, $\varphi=\mathbf 1$: both regimes hold, $s'_{B^0_a}(\cdot,1)=0$. The cited S2281(2) is false: two collapses at $j=1,3$ return a strand to level $3$. |
- 2026-10-31 Example K, attacks/round36-referee/referee-N72.md, refutes it; Example K3 also removes the root-pair remainder. S4292 takes support preservation as hypothesis. attacks/round36-referee/Y13-report.md.
