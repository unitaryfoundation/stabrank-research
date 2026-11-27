---
id: S3927
aliases: [S3927]
kind: proposition
title: Atom and shell classification of pure deep 3-cells at every gap, boundary shells included
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342]
assumes: []
concludes: []
related: [S3088, S2401, S2403, S2681, S2682, S3750, S3926]
proofs: [attacks/round35-repair/W2-H-note.md#sec-3, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-91]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 3-cell, four-atom, leader-pair, successor]
lean:
statement_sha: 6476c2900822384d
---

## Statement

In the setting of S2240, let $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ with $c_{l_j}=\varpi^{-e_{l_j}}(1+\varpi^3r_{l_j})$, $r_{l_j}\in R$, $e_{l_1}=e_{l_2}=:e_1\ge e_{\mathrm{sh}}+3$ and $e_{l_1}>e_{l_3}=:e_3$. Let $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ and $\zeta:=\tau_{l_2}(x)\overline{\tau_{l_1}(x)}$. Then $\zeta=-1$ if $e_1-e_3\ge3$, $\zeta=+1$ if $e_1-e_3=2$, $\zeta\in\{+i,-i\}$ if $e_1-e_3=1$, and in all cases $v_\varpi(c_{l_1}+\zeta c_{l_2})=-e_3$.

## Description

Successor of S3088, stating the classification of route 40 Theorem 9.1. It extends the first part of S3750 to the boundary shells $e_3\in\{e_{\mathrm{sh}}+1,e_{\mathrm{sh}}+2\}$, which S3929 and S3930 need. Compared with S2401 Regime B: when both leaders are normalized mod $\varpi^3$, the single atom at gap 2 needs only $e_1\ge e_{\mathrm{sh}}+3$.

What was wrong with S3088. Clause 1 has $v_\varpi(c_{l_1}+c_{l_2})=-(e_1-1)$; the truth is $-(e_1-2)$, so 3-cells on the atom $\zeta=+1$ have gap 2, not 1. An explicit gap-2 cell: `attacks/round35-repair/referee-R15.md`, $c=(\varpi^{-6},\varpi^{-6}+\varpi^{-2},\varpi^{-4}+i\varpi^{-2})$. The preamble calls the atoms affine flats of codimension 1 or 2; they are quadrics, and $Q_{12}(+1)$ can have density $10/16$. Clause 2's range is below what S3081, S3082 need. The route's Theorem 9.1 says gap 2.

What changed. A pointwise statement, with no claim that atoms are flats and no appeal to a defect locus.

The rest of route Theorem 9.1 is carded and is not repeated: no pure cell on $Q_{12}(-1)$ when $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$ is S2682(2); the punctures are S2682(1a,b), S2681(3); disjointness from gap-1 Type $(2+2)$ cells is S2683(3a); one star per atom is S3926. Single-atom confinement is S3924.

Proof. S2240(1) gives $t:=\sum_jc_{l_j}\tau_{l_j}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Scaling by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ and reducing mod $\varpi^3$ gives $1+\zeta+\varpi^{e_1-e_3}\tau_{l_3}(x)\overline{\tau_{l_1}(x)}\equiv0$, and $v_\varpi(1+\zeta)=\infty,2,1$ for $\zeta=-1,1,\pm i$. Then $(c_{l_1}+\zeta c_{l_2})\tau_{l_1}(x)=t-c_{l_3}\tau_{l_3}(x)$ has valuation $-e_3$. S2342(1) provides the normalization.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 3.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3088.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. Reduction mod $\varpi^3$ at scale $\varpi^{e_1}$ fixes $\zeta$; the valuation needs $e_3>e_{\mathrm{sh}}$, supplied by $T\subseteq H_{\mathrm{deep}}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
