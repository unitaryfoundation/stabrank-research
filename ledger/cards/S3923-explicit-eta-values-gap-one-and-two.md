---
id: S3923
aliases: [S3923]
kind: lemma
title: Explicit third-piece phase constants eta at gap 1 and gap 2 under varpi^3 normalization
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3750]
assumes: []
concludes: []
related: [S3081, S3082]
proofs: [attacks/round35-repair/W2-H-note.md#sec-2, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-21]
referees: [attacks/round36-referee/referee-N18.md]
superseded_by:
tags: [2-adic, 3-cell, phase-lock, successor]
lean:
statement_sha: b340810f179f8b17
---

## Statement

Let $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, and let $c_{l_1}=\varpi^{-e_1}(1+\varpi^3r_1)$, $c_{l_2}=\varpi^{-e_1}(1+\varpi^3r_2)$ with $r_1,r_2\in R$. Let $\epsilon\in\{0,1\}$ be the residue of $r_1+r_2$ modulo $\varpi$. For $e_3<e_1$ and $\zeta\in\mu_4$ with $\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\in R^\times$, let $\eta(\zeta)\in\mu_4$ be the element with $\eta(\zeta)\equiv-\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\pmod{\varpi^3R}$, as in S3750. Then:

1. If $e_3=e_1-1$, then $\eta(i)=-(-1)^\epsilon$ and $\eta(-i)=i(-1)^\epsilon=-i\,\eta(i)$.
2. If $e_3=e_1-2$, then $\eta(1)\equiv i-\varpi(r_1+r_2)\pmod{\varpi^3R}$, and $\eta(1)=i$ when $r_1\equiv r_2\pmod{\varpi^2R}$.

## Description

Carries the true table of S3081(2), as route 40 Theorem 2.1(1) states it. S3750 holds the other clauses of S3081 and defines $\eta$ by the congruence; this card evaluates that congruence.

What was wrong with S3081(2). Its formulas in $(q_{12},\varepsilon_1,s_{12})$ are false: for $u=(1,-1+2i,1)$, $e=(4,4,3)$ the card gives $\eta_3=-i$, the true value is $+1$, and it has $\eta_4=+i\eta_3$ against the true $\eta_4=-i\eta_3$ (`attacks/round35-repair/referee-R14.md`). Its normalization mod $\varpi^2$ also fails to make $\eta$ independent of $l_3$. Under normalization mod $\varpi^3$ the values are as above.

At $\delta\ge3$ there is no table: $\eta(-1)$ is read off $c_{l_1}-c_{l_2}$ directly.

Use: S3924.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 2. The arithmetic is equations of route section 2.1, items 2-4.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3081 clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N18.md`): Correct. All three evaluations of $\eta$ recomputed; agree with E1 and with $u=(1,-1+2i,1)$, $e=(4,4,3)$ by direct calculation. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
