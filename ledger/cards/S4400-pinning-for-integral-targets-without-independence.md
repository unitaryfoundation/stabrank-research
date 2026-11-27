---
id: S4400
aliases: [S4400]
kind: lemma
title: top-shell components of an R-valued sum are pinned or carry an exact unit relation, no independence assumed
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2342, S3720]
assumes: []
concludes: []
related: [S3537, S3520, S4401]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q17.md]
superseded_by:
tags: [01-depth, shell-subtraction, pinning, round38]
lean:
statement_sha: 41e9177206884d6a
---

## Statement

Let $(s_l)_{l\le M}$ be stabilizer states with entries in $\{0\}\cup\mu_4$, supports $A_l$, realised cells $\Omega_T$. Let $c_l\in K=\mathbb Q(i)$ and $t=\sum_lc_ls_l$ with $t(x)\in R=\mathbb Z[i]_{(\varpi)}$ for all $x$. Put $e_l=\max\{0,-v_\varpi(c_l)\}$, $E=\max_le_l\ge3$, $H=\{l:e_l=E\}$, and for $l\in H$ let $u_l\in\mu_4$ with $\varpi^Ec_l\equiv u_l$ mod $\varpi^3R$ and $d_l=\varpi^{-E}u_l$. Join $l,l'\in H$ if both lie in a realised $T$ with $|T|\in\{2,3\}$, and let $\mathcal C$ be a connected component of this graph on $H$. Then at least one of the following holds: (a) some realised $T=\{l_1,l_2,l_3\}$ has $l_1,l_2\in\mathcal C$ and $e_{l_3}\in\{E-1,E-2\}$; (b) some realised $T$ with $|T|\ge4$ has $\sum_{l\in T\cap\mathcal C}d_ls_l\not\equiv0$ on $\Omega_T$; (c) $\sum_{l\in\mathcal C}d_ls_l\equiv0$ on $\mathbb F_2^n$.

## Description

[[S3520]](2) for $R$-valued targets, with the independence hypothesis removed and its use isolated as alternative (c). If the $s_l$ are independent, (c) cannot hold. The proof is the cell check of `attacks/round36-referee/referee-N74.md`: parity at each point, and [[S3720]] with $d=3$ on $2$-cells and on $3$-cells of step at least $3$. Alternative (c) really occurs for Walsh slices of a lift: Example P of `attacks/round38-prove/P09-note.md`.

## Evidence

`attacks/round38-prove/P09-note.md`, section S4400.

## History

- 2026-10-31 created in round 38 by agent P09.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q17.md`): Correct. Parity at each point, then S3720 with $d=3$ on 2-cells and on 3-cells of step at least 3; not (b) covers $\lvert T\rvert\ge4$. $M=1$ vacuous; $E=3$ and zero target checked. |
- 2026-10-31 Created in round 38 by P09, attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
