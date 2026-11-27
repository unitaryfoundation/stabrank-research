---
id: S4011
aliases: [S4011]
kind: theorem
title: Hybrid support bound on every flat of a cell and b*(T,F) as cell exponent
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2303, S2781, S4010]
assumes: []
concludes: []
related: [S3200, S2782, S2882]
proofs: [attacks/round35-repair/W2-L-note.md#s4011]
referees: [attacks/round36-referee/referee-N22.md]
superseded_by:
tags: [round35, layer-cell-hull, support-bound, reed-muller, sinha-lovitz]
lean:
statement_sha: 6ba3b5782b6bca9e
---

## Statement

In the setting of [[S4010]], let $\emptyset\ne T\subseteq H$, $m=|T|$, and let $F\subseteq A_T$ be an affine flat with $g_T^H|_F\not\equiv0$. Then
$$\big|\mathrm{supp}_F(g_T^H)\big|\ge2^{\dim F-b^*(T,F)},\qquad b^*(T,F)\le b^*(m),$$
and $b^*(T,F)$ is a cell exponent of $T$ on $F$. The hypothesis holds whenever $F$ contains a point of $\Omega_T^\circ$.

## Description

The local support form of what route 46 Theorem 1.1 uses at every step. S2782 has it only on point-anchored slices, with the global $b^*(T)$. The exponent is a support exponent, not a degree: at $|T|=2$ the relative phase $i^{x_1}(-1)^{x_2x_3}$ gives $P_T^{\ne0}$ of degree 3 while $b^*=2$ (R19), which is why S3200's "algebraic degree $\le b^*(T)$" is false.

Successor of the clause of S3200 that states this bound. Proof: nowhere zero at $m=1$; S2781(3) at $m=2$; S2781(2) and S2303(2) at $m\ge3$; and $\mathrm{supp}_F(g_T^H)\subseteq(F\cap\Lambda_k)\cup(F\cap\mathcal P_T)$.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4011.
- Route 46, proof of Theorem 1.1(2)-(3).

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3200.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N22.md`): Correct. Three ranges of $m$ checked; S2781(2),(3), S2303(2) say what is cited; support inclusion follows from S2621(1); $\tilde r_\lambda\le\rho-1\le m-1$ gives $b^*(T,F)\le b^*(m)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
