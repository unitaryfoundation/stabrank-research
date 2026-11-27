---
id: S3849
aliases: [S3849]
kind: theorem
title: Extinction of tiered (2+...+2+1) and (2+...+2+1+1) deep cells at bottom gap at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2240, S2342, S2952]
assumes: []
concludes: []
related: [S2953, S2943, S2682, S3462]
proofs: [attacks/round35-repair/W2-D-note.md#sec-4]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [odd-cell-extinction, congruence-class-exchange, successor]
lean:
statement_sha: 9d7e2c03e57dd698
---

## Statement

In the $\varpi^3$-normalized setting of `S2952`, let $m\ge1$ and $T=\{l_1,\dots,l_{2m}\}\sqcup B\subseteq H_{\mathrm{deep}}$, where $B=\{l_{2m+1}\}$, or $B=\{l_{2m+1},l_{2m+2}\}$ with $e_{2m+1}>e_{2m+2}$. Suppose $e_{2j-1}=e_{2j}$ and $l_{2j-1}\equiv_{\mathrm{sh}}l_{2j}$ for $1\le j\le m$, $e_{2j}-e_{2j+1}\ge2$ for $1\le j\le m-1$, and $e_{2m}-e_{2m+1}\ge3$. Then $\Omega_T^\circ=\emptyset$.

## Description

Clause 2 of S2953 with the bottom gap raised from $2$ to $3$. The sealed clause is false at gap 2: R09's example $\varpi^{-3}+\varpi^{-3}(-1)^{x_1}+\varpi^{-1}i\,\mathbf 1_{\{x_1=0\}}=0$ has $e=(3,3,1)$, $l_1\equiv_{\mathrm{sh}}l_2$, and a non-empty cell. There $\tau_{2m}+\tau_{2m-1}+\varpi^2\tau_{2m+1}\equiv0\pmod{\varpi^3}$ forces $\tau_{2m}=+\tau_{2m-1}$ (`S2682`(1)), not anti-alignment. At $m=1$ this card is `S2682`(2) (one bottom piece) and `S2943`(3) (two bottom pieces); succ-10-12's example E2 shows the gap-3 bound is also needed in the scaled form with $e=(5,5,3)$.

## Evidence

Proof: `attacks/round35-repair/W2-D-note.md#sec-4`. Counterexample: `attacks/round35-repair/referee-R09.md`, section S2953.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 2 of S2953.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Correct. Tier step at gap $\ge2$ and bottom gap $\ge3$ gives anti-alignment on every pair; then $B$ alone has exact valuation $-e_{2m+1}<-e_{\mathrm{sh}}$, contradicting S2240(1). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
