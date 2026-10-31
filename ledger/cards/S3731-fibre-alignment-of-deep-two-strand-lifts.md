---
id: S3731
aliases: [S3731]
kind: theorem
title: fibre alignment of deep two-strand lifts - all pieces through a point share one vertical fibre, with common size 2^d = |sigma_l|^2
status: refuted
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0662, S1541, S2280, S2281, S2282, S3728, S3729]
assumes: []
concludes: []
related: [S3533, S3534, S1546, S1322, S4294]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
superseded_by: S4294
tags: [lossless-lifts, vertical-fiber, fiber-alignment, two-strand-chain, round35]
lean:
statement_sha: 610c3ecb964fce39
---

## Statement

In the setting and under the hypothesis of [[S3729]], for $l\in\mathcal B$ and $x\in A_l$ let $F_l(x)=\{y:\tilde s_l(x,y)\ne0\}$. If $x\in A_l\cap A_{l'}$ then $F_l(x)=F_{l'}(x)$. Moreover there is an integer $d\ge0$ with $|F_l(x)|=2^d$ and $|\sigma_l|^2=2^d$ for all $l\in\mathcal B$ and all $x\in A_l$.

## Description

Successor of clause (2) of [[S3533]]. The sealed clause has a wrong chain model (both level-$0$ bridge pieces over every point of the overlap, while $B^0_2$ vanishes on $F^0_1$) and a wrong fibre law (cosets of $U^\perp$ of size $2^{d_0}$; here $U=\mathbb F_2^k$ while $d$ can be positive, note Section 8). The alignment itself survives. The sign laws of [[S2280]](2), [[S2281]](1) and the proof of [[S2282]](3), which hold for every $z$, invert to $\hat s_{u'^0}=\pm\hat s_{u^0}$ and $\hat s_{u'^j_a}=\pm\hat s_{B^{j-1}_a}$ on fibres, where $\hat s_l=\tilde s_l/\sigma_l$; then at a three-piece point the two remaining terms have equal negative valuation of coefficients ([[S1541]](3)), so a $y$ in exactly one fibre would make $\tilde t(x,y)$ non-integral. At the leaf the same holds directly. Fibres of one piece have constant size ([[S3728]]), the strands connect all pieces, and $|\sigma_l|^2=2^d$ is $\dim U_l=k$ in [[S3728]].

This is not a global trivialisation: an affine section through all fibres, as assumed in [[S3534]], is a further question.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 6. New in this repair note; not in route 14. Needs a referee.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N72.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Wrong. Example K: on $F^0_a\times\{0\}$, $F_{u^0}(x)=\{0\}$ but $F_{B^0_a}(x)=\mathbb F_2$, and $\sigma_{u^0}=1$, $\sigma_{B^0_a}=2$. |
- 2026-10-31 Example K, attacks/round36-referee/referee-N72.md: fibres of $u^0$ and $B^0_a$ differ. S4294 keeps both clauses under support preservation. attacks/round36-referee/Y13-report.md.
