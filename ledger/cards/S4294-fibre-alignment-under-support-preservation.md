---
id: S4294
aliases: [S4294]
kind: theorem
title: under support preservation all pieces through a point share one vertical fibre, with common size 2^d = |sigma_l|^2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0662, S1541, S3728, S4291, S4292]
assumes: []
concludes: []
related: [S3731, S3533, S3534, S1546, S1322]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [lossless-lifts, vertical-fiber, fiber-alignment, two-strand-chain, round36]
lean:
statement_sha: c479258ef31e0ef8
---

## Statement

In the setting of [[S4292]], assume (S). For $l\in\mathcal B$ and $x\in A_l$ let $F_l(x)=\{y:\tilde s_l(x,y)\ne0\}$. If $x\in A_l\cap A_{l'}$ then $F_l(x)=F_{l'}(x)$. Moreover there is an integer $d\ge0$ with $|F_l(x)|=2^d$ and $|\sigma_l|^2=2^d$ for all $l\in\mathcal B$ and all $x\in A_l$.

## Description

Successor of [[S3731]], which is refuted: it took supports from [[S3729]], and in Example K of `attacks/round36-referee/referee-N72.md` one has $F_{u^0}(x)=\{0\}$ but $F_{B^0_a}(x)=\mathbb F_2$ on $F^0_a\times\{0\}$, with $\sigma_{u^0}=1$, $\sigma_{B^0_a}=2$. Under (S) the proof of `attacks/round35-repair/succ-14-note.md` Section 6 is correct, with the sign laws of [[S4291]](2): each three-piece point has two terms of equal negative valuation, so a $y$ in exactly one fibre would make $\tilde t(x,y)$ non-integral. The strands connect all pieces, [[S3728]](i) gives constant fibre size, and $\dim U_l=k$ gives $|\sigma_l|^2=2^d$ by [[S3728]](ii). This is not a global trivialisation: an affine section through all fibres is a further question ([[S3534]]).

## Evidence

`attacks/round36-referee/Y13-note.md` Section 6. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13 as successor of S3731.
- 2026-10-31 Successor of S3731. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. Sign laws of S4291(2) reduce each point to two terms of negative valuation; every overlap is covered; the strands link all pieces; S3728 gives $d$ and $|\sigma_l|^2=|F_l(x)|$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
