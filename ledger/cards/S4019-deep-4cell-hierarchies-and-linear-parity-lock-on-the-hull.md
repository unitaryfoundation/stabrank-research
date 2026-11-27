---
id: S4019
aliases: [S4019]
kind: theorem
title: Deep 4-cell hierarchies and linear parity lock on the layer-cell hull
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2400, S4010]
assumes: []
concludes: []
related: [S3203, S2404, S3383]
proofs: [attacks/round35-repair/W2-L-note.md#s4019, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-42]
referees: [attacks/round36-referee/referee-N22.md]
superseded_by:
tags: [round35, deep-4-cell, parity-lock, layer-cell-hull]
lean:
statement_sha: 7e49acdec73ac8dc
---

## Statement

In the setting of [[S4010]], let $T=\{l_1,l_2,l_3,l_4\}\subseteq H_{\mathrm{deep}}$, $e_j:=e_{l_j}$ with $e_1\ge e_2\ge e_3\ge e_4$, and $\Omega_T^\circ\ne\emptyset$. Then $T$ is of exactly one of the types

- **I:** $e_1=e_2>e_3>e_4$;
- **II:** $e_1=e_2>e_3=e_4$;
- **III:** $e_1=e_2=e_3=e_4=:e$;

and on all of $F_*(T)$: in I, $\tilde\lambda_{12}\equiv\mathbf 1_{e_1-e_3=1}$; in II, $\tilde\lambda_{12}\equiv0$; in III, $\tilde\lambda_{12}\oplus\tilde\lambda_{13}\oplus\tilde\lambda_{14}\equiv\mathbf 1_{e=1}$. In III with $e=1$, moreover, $g_T^H(y)\ne0$ at every $y\in F_*(T)$.

## Description

Route 46 Theorem 4.2(1). Since $x\in\Omega_T^\circ$ lies in $C_T^H$, the route's assumption "$T_{H_{\mathrm{sh}}}=\emptyset$" at $e=1$ is automatic here. Each lock is modulo $\varpi^2$ at the points of $\Omega_T^\circ$ and extends to the hull because the bits are affine. So $\tilde r_\lambda(T,F_*(T))\le2$.

What was wrong with S3203 clause 1: "every $x\in\Omega_T^\circ$ has even weight" contradicts the card's own "Moreover" at $e=1$: four pieces $\varpi^{-1}(1,i,1,-1)$ sum to $1$ with $a=(0,1,0,0)$. Route 46 has the lock $\mathbf 1_{e=1\wedge e_{\mathrm{sh}}=0}$.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, sections 0 and S4019.
- `attacks/round35-repair/referee-R19.md`, S3203.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3203 clause 1.
- 2026-10-30 Round 36: W2-L note proves the hierarchies and locks directly and only compares with S2683; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N22.md`): Correct. Top multiplicity is even, so 2 or 4, giving exactly I, II, III; each lock recomputed mod $\varpi^2$ at $\Omega_T^\circ$ and extended by affinity; type III $e=1$ non-vanishing follows on the hull. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
