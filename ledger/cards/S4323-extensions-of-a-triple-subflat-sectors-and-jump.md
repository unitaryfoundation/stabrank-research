---
id: S4323
aliases: [S4323]
kind: lemma
title: Extensions of a triple subflat - two parity sectors of equal dimension, relative codimension jump, selected hub
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2260, S2940, S3622, S3623, S3624]
assumes: []
concludes: []
related: [S3267, S3268, S3625, S3626, S4324]
proofs: [attacks/round38-prove/P01-note.md#S4323]
referees: [attacks/round38-prove/referee-Q01.md]
superseded_by:
tags: [Dicke, ambient-subflat, triple-hub, jump-4cells, round38]
lean:
statement_sha: 650498f8fdd59f88
---

## Statement

In the setting of [[S3624]] with $\mu_0=4$, let $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$ and $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$. Let $S\in\binom{H_{\mathrm{deep}}}3$, $b\in W_S$ with $F_0:=A_{S,b}\ne\emptyset$, $l\in H_{\mathrm{deep}}\setminus S$, $Q=S\cup\{l\}$, $E=F_0\cap A_l$.

1. If $E\ne\emptyset$, then $E$ is the disjoint union of the two sectors $A_{Q,a}$, $a|_S=b$, and either one sector is empty or both are hyperplanes of $E$. In particular two non-empty sectors have equal dimension.
2. If some $(Q,a)$ with $a|_S=b$ is active and outside $\mathcal H_4$, then $\dim E\le T_4+1$ and $\dim F_0-\dim E\ge\dim A_S-T_4-3$.
3. If $(S,b)$ is active and $\dim A_S\ge T_3+3$, then $(S,b)\in\mathcal H_3$.

## Description

The sound content of clause (2) of S3267. Clause (1) of S3267 is inside S3625. Its last inequality $D_k(d)\le\binom dk$ is false for the $D_k$ of S0041.

Item 1 settles the promotion sentence of S3267. That sentence supposes one sector of dimension $>T_*^{(4)}$ and the other of dimension $\le T_*^{(4)}$. Two non-empty sectors have equal dimension, so the second is empty and $E$ is the first sector: nothing is promoted.

Item 2 is the jump, one better than the sealed bound, since an unselected atom has dimension $\le T_4$ and $E$ is at most two atoms. It gives $c_j\ge d_3^*-T_4-2$ for $\dim A_S>d_3^*$, which covers the bound of S3268.

Proof. Inside $E$ the sectors are the level sets of the affine form $\lambda_l+\lambda_{l_1}$, $l_1\in S$. An unselected active atom has $\dim\le T_*(e)+\Delta_m$ by S3624, with $e\le e_{\mathrm{sh}}+2$ at level 3 and $\le e_{\mathrm{sh}}+4$ at level 4 by S3623, S3622. Atoms of $S$ are fibres of an affine map to $\mathbb F_2^2$.

## Evidence

`attacks/round38-prove/P01-note.md`, sections S3267 and S4323.

## History

- 2026-10-31 created in round 38 by agent P01 as successor of S3267(2).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q01.md`): Correct. Sectors are level sets of one affine form on $E$. Fact W follows from S3624's selection rule, the S3623 depth clause and S3622. All constants recomputed. |
- 2026-10-31 attacks/round38-prove/P01-report.md: successor of S3267(2) in the web of S3624.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
