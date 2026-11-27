---
id: S0481
aliases: [S0481]
kind: proposition
title: same-flat real pairs (corrected S0167): the carry has rank 1 iff g1 = g2 and q+1 is a product of two affine functions, or g1 = -g2 and q is; rigid pairs never
status: refereed
priority: archived
date: 2026-10-07
round: attacks/round28-amax
uses: [S0001, S0041, S0100, S4181]
assumes: []
concludes: []
related: [S0167, S0168, S0205, S0160]
proofs: [attacks/round28-amax/05-referee-r25-04.md]
referees: [attacks/round37-referee/referee-R25.md]
superseded_by:
tags: [exact, 2-adic, rigid, rank-2]
statement_sha: 51735321336ad371
---

## Statement

Let $s=\tau\mathbf 1_A$ be a Clifford piece on the flat $A$, $q$ a non-affine quadratic function on $A$, and $u=(g_1+g_2(-1)^q)s$ with units $g_1,g_2\in R^\times$. Then $\chi(u)=1$ iff either $g_1=g_2$ and $q+1$ is a product of two affine functions on $A$ (then $u=2g_1s|_{\{q=0\}}$ and $\{q=0\}=\{\ell_1=\ell_2=1\}$ where $q+1=\ell_1\ell_2$), or $g_1=-g_2$ and $q$ is a product of two affine functions (then $u=2g_1s|_{\{q=1\}}$). Equivalently: $g_1=\pm g_2$ and the surviving level set $\{q=c\}$ is a flat, which happens iff $q+c+1$ is a product of two affine functions. In particular, if neither $q$ nor $q+1$ is a product of two affine functions (a rigid pair, [[S0110]]) then $\chi(u)=2$ for all units $g_1,g_2$.

## Description

Corrected form of [[S0167]], whose Statement glossed "the surviving level set $\{q=c\}$ is a flat" as "$q+c$ is a product of two affine functions"; the correct gloss is $q+c+1$ (a quadratic level set that is a flat has codimension $2$, and $q+c=1+\mathbf 1_F$ with $\mathbf 1_F=\ell_1\ell_2$). Proof: the two values of $u$ are $g_1\pm g_2$ on the two level sets; if one vanishes, $u$ is a multiple of $s$ restricted to the other level set, a stabilizer state iff that set is a flat; if neither vanishes, equal moduli and a $\mu_4$ ratio force $g_2=\pm ig_1$ and $u\propto i^{\mp q}s$, not Clifford for non-affine $q$. Machine-checked on 3 qubits against all 1080 stabilizer states (`scripts/r28_05_checks.py` check B). A sign $\tau'=\pm(-1)^qs$ is absorbed into $g_2$. Pairs with a $\mu_4$-valued ratio or affine $q$ can have rank-1 carries and are Pauli-invariant sub-webs ([[S0205]]). The same gloss slip occurs in [[S0110]](iii), whose conclusions are symmetric in $c$ and unaffected.

## Evidence

`attacks/round28-amax/05-referee-r25-04.md` Section 8; `scripts/r28_05_checks.py` check B (112/112 level-set cases agree with the $q+c+1$ rule, 3584/3584 rank-1 tests agree with the criterion, 0 rigid pairs with a rank-1 carry).

## History

- 2026-10-07 created in round 28 by the route 05 referee as the corrected form of S0167.
- 2026-10-30 Edge S0110 re-pointed to S4181: only the name rigid pair is taken, and this card already has the $q+c+1$ rule; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R25.md`): Correct. Both level-set cases, the $g_2=\pm ig_1$ exclusion, the $q+c+1$ rule and the rigid corollary all re-derived. $i^{\pm q}$ is not Clifford since reduction mod 2 would make $q$ affine. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
