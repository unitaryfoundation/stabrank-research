---
id: S4573
aliases: [S4573]
kind: theorem
title: The gadget is half tower, half norm form - an eight-phase relation from the Fourier expansion of majority on three bits
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4492, S4532, S4571]
assumes: []
concludes: []
related: [S4572]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U08.md]
superseded_by:
tags: [round40, gadget, exchange, relation, norm-form, majority]
lean:
statement_sha: cf833670b260c2a6
---

## Statement

In the notation of S4571 put $\psi_1=(-1)^{N(a)}$, $\psi_2=(-1)^{N(b)}$, $\psi_3=(-1)^{N(c)}$, $\psi=\psi_1\psi_2\psi_3$, $\chi_\lambda=(-1)^{\mathrm{Tr}(\lambda G)}$ for $\lambda\in\mathbb F_4^*$, $A=1+\psi_1+\psi_2+\psi_3$, $B=\psi+\sum_\lambda\chi_\lambda$. Then $A=B$, and:

1. $8\delta_0=(1+\psi)A=\prod_i(1+\psi_i)$, the tower;
2. $8\delta_0=(1+\psi)B$, the norm-form decomposition of S4492 at $c=3$;
3. $8\delta_0=A+\psi B$, which is S4532.

The relation $A=B$ is $2\cdot\mathbf 1_Y-1=\frac12(\psi_1+\psi_2+\psi_3-\psi_1\psi_2\psi_3)=\mathrm{Maj}_3(\psi_1,\psi_2,\psi_3)$, where $Y=G^{-1}(0)$ is the union of the three axes.

## Description

Seven terms instead of eight because $A$ and $\psi B$ share the constant. Both sides of $A=B$ are four phases. So the union of three coordinate axes has a second expansion from the low Fourier sparsity of $\mathrm{Maj}_3$. General recipe: if $f$ has decompositions $\mathcal A,\mathcal B$ and $(1+\psi)f$ is a multiple of $\delta_0$, then $\mathcal A+\psi\mathcal B$ has $|\mathcal A|+|\mathcal B|-|\mathcal A\cap\psi\mathcal B|$ terms. Applied to tensor powers this gives the tensor of the gadget and no more. Analogue for $q=2^{c'}$: $\{\mathcal N(x)\in\mathbb F_q\}\subset\mathbb F_{q^6}$ is a Kestenband arc, the triangle at $q=2$. No analogue of $A$ is known for $q\ge4$.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Theorem 4.1.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U08.md`): Correct. $A=B$ is the common value table $-2,0,2,4$ at $z=0,1,2,3$. Items 1-3 are expansions, with the norm group from S4571(5); $I$ is $\gamma=1$ because the three roots sum to 1. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
