---
id: S4401
aliases: [S4401]
kind: theorem
title: on support-preserved Walsh slices the cell graph is constant, and each top-shell component is pinned or its twisted pieces satisfy an exact unit relation
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S1680, S4400]
assumes: []
concludes: []
related: [S3537, S3520, S4292, S1322]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q17.md]
superseded_by:
tags: [lossless-lifts, walsh-slices, pinning, round38]
lean:
statement_sha: 47d65a7e1e53b71f
---

## Statement

Let $(r_l)$ be independent stabilizer states on flats $A_l$, $c=\sum_lx_lr_l$ integral, and $\tilde t$ a lift of $c$ in $V$ ([[S1680]]) through a full-support stabilizer functional, with normalised slices $s'_l$ and $b_z=\sum_lx_ls'_l(\cdot,z)$. Let $\mathcal S\ni0$ be a set of $z$ with $\mathrm{supp}\,s'_l(\cdot,z)=A_l$ for all $l$, and let $d_0\ge0$ with $b_z\in2^{d_0}\mathbb Z[i]^{2^n}$ for all $z\in\mathcal S$. Use the notation of [[S4400]] for the coefficients $2^{-d_0}x_l$, with $E\ge3$. Then the cells, the depths and the components are the same at every $z\in\mathcal S$. For every $z\in\mathcal S$ and every component $\mathcal C$ one of the following holds: (a) as in [[S4400]]; (b$_z$) some realised $T$ with $|T|\ge4$ has $\sum_{l\in T\cap\mathcal C}d_ls'_l(\cdot,z)\not\equiv0$ on $\Omega_T$; (c$_z$) $\sum_{l\in\mathcal C}d_ls'_l(\cdot,z)\equiv0$. Moreover (c$_0$) never holds, and if no realised cell of size at least $4$ meets $\mathcal C$, then (a) holds.

## Description

The true core of [[S3537]]. That card claims that [[S3520]] applies to each slice; its proof asserts that the twisted pieces are independent, which is false: Example P of `attacks/round38-prove/P09-note.md` is a lift with every support preserved, an $8$-piece family, depth $4$, in which one component satisfies (c$_1$) and neither (a) nor (b$_1$). What is true: (a) is a statement about supports and depths, so it passes from slice $0$ to every support-preserved slice; alternative (b) may die at $z\ne0$, and then the twisted pieces of the component carry an exact relation. For two-strand chains the piece basis has multiplicity at most $3$, so (a) holds for every component.

## Evidence

`attacks/round38-prove/P09-note.md`, sections S3537 and S4401.

## History

- 2026-10-31 created in round 38 by agent P09 as successor of S3537.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q17.md`): Correct. Supports and coefficients do not depend on $z\in\mathcal S$; S1680(2) gives stabilizer slices with unit entries; S4400 at each $z$; independence kills (c$_0$); (a) has no $z$ in it. |
- 2026-10-31 Successor of S3537, attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
