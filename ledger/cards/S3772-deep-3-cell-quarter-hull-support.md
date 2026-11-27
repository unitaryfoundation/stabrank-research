---
id: S3772
aliases: [S3772]
kind: theorem
title: quarter-hull nonvanishing on every parity sub-hull of an active deep 3-cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762, S3771]
related: [S2981, S3382, S3460, S3773]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [project-b, deep-cells, parity-sub-hull, reed-muller]
statement_sha: 77221e6ca44d660a
---

## Statement

In the setting of [[S3771]], put $j_*:=3$ if $e_3=2$ and $j_*:=2$ otherwise, and $Z_*:=\{x\in F_*(T,a):\hat q_{1j_*}(x)=0\}$. Then $x_0\in Z_*$, $g_T^H$ has no zero on $Z_*$, and
$$\bigl|\mathrm{supp}\bigl(P_T^{\ne0}|_{F_*(T,a)}\bigr)\bigr|\ge|Z_*|\ge\tfrac14|F_*(T,a)|=2^{d_*(T,a)-2}.$$

## Description

Route 35 Theorem 2.1(4)(b). By [[S3771]], $\Theta(q_{12},q_{13})\ne0$ whenever $q_{1j_*}=0$. Since $\hat q_{1j_*}(x_0)=0$, the polynomial $1\oplus\hat q_{1j_*}$ is nonzero of degree $\le2$ on $F_*(T,a)$, and the Reed-Muller minimum distance gives the bound (trivial for $d_*(T,a)\le1$, since $x_0\in Z_*$).

Off the layer: [[S3766]] with $Z=Z_*$ gives $Z_*\setminus(\Lambda_k\cup U_{\le T_*})\subseteq F_*(T,a)\cap\mathrm{Ov}_4(H)$.

This is the bound the route writes as $D^*_{\mathrm{eff}}(T,a)\le2$. It is a statement on the size of the support, not on the degree: $D_T^*(a)$ may still be up to $4$ ([[S3764]]). The Reed-Muller step in the route also names S2341(1), which is not needed; the minimum distance of degree-2 polynomials is standard.

For a 3-cell outside the depth pattern here, S3773 gives the same size bound without valuations.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(4)(b), lines 153-155, proof at line 169.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the quarter-hull clause of S2981(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. On $\{\hat q_{1j_*}=0\}$ the values of $\Theta$ are nonzero by valuations in all depth patterns; S3762 transfers this to $g_T^H$; degree-2 Reed-Muller distance, trivial at $d\le1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
