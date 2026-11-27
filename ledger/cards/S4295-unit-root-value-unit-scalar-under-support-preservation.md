---
id: S4295
aliases: [S4295]
kind: theorem
title: under support preservation a deep two-strand lift in V with gamma a unit is unit-scalar, so chi(c) <= 2L+3
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S1542, S4291, S4293, S4294]
assumes: []
concludes: []
related: [S3732, S3733, S3535, S2283, S1546, S1322]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [lossless-lifts, two-strand-chain, round36]
lean:
statement_sha: eb32bc2c089de762
---

## Statement

In the setting of [[S4292]], assume (S). If $\gamma\in\mu_4$ then $\sigma_l\in\mu_4$ for all $l\in\mathcal B$, $c(x)\in\{0\}\cup\mu_4$ for all $x$, and $\chi(c)\le2L+3<4L+2$.

## Description

The form of [[S3732]] that the proof gives. Sealed S3732 has regime (a) or (b) in place of (S), and its first clause fails: Example K of `attacks/round36-referee/referee-N72.md` has $\gamma=1$ and $\sigma_{B^0_a}=2$. Under (S): $|F_x|=1$ on the atom ([[S4293]]), $F_x=F_{u^0}(x)$ ([[S4291]](3)), so $d=0$ ([[S4294]]), $|\sigma_l|=1$, $\sigma_l\in\mathbb Z[i]$ gives $\mu_4$, the $\sigma_l^{-1}\tilde s_l$ are stabilizer states with $\Phi_\varphi$-image $r_l$, and [[S1542]] applies. With [[S4293]] this also covers $\varphi=\mathbf 1_k$, $\gamma\ne0$ under (S), the case of [[S3733]].

## Evidence

`attacks/round36-referee/Y13-note.md` Section 6. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13, conditional replacement of S3732.
- 2026-10-31 Conditional form of S3732. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. $|F_x|=1$, $F_x=F_{u^0}(x)$, so $d=0$, $\sigma_l\in\mu_4$; $\tilde r_l=\sigma_l^{-1}\tilde s_l$ meet every hypothesis of S1542. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
