---
id: S3986
aliases: [S3986]
kind: proposition
title: Phantom-reduced layer count over active cells with hull dimensions
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3970, S3971, S4090]
assumes: []
concludes: []
related: [S3167, S2623]
proofs: [attacks/round35-repair/W2-J-note.md#sec-7]
referees: [attacks/round37-referee/referee-R21.md]
superseded_by:
tags: [round35, Dicke, phantom-cluster, layer-count]
lean:
statement_sha: 2abd47a602716684
---

## Statement

In the setting of [[S3970]], call $T\subseteq H$ active if $\Omega_T^\circ:=(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$, and for active $T$ fix a phantom-reduced set $T_{\mathrm{red}}$ on $A_T$ and put $F_*(T):=\mathrm{aff}_{\mathbb F_2}(\Omega_T^\circ)$. Then $|T_{\mathrm{red}}|\ge1$ for every active $T$, and for every integer $\mu_0\ge1$,
$$\binom nk\le|L|\,D_k(T_*)+\sum_{\substack{T\text{ active}\\|T_{\mathrm{red}}|\le\mu_0}}D_k(\dim F_*(T))+\sum_{\substack{T\text{ active}\\|T_{\mathrm{red}}|>\mu_0}}|\Omega_T^\circ|.$$

## Description

The second inequality of [[S3167]](1), the only part of that card with a proof. Its last term is the card's $|(\mathrm{Ov}_{\mu_0+1}^{\mathrm{red}}(H)\setminus U_{\le T_*})\cap\Lambda_k|$, a symbol the sealed card does not define. It is a pure count: the sets $\Omega_T^\circ$ partition $\Lambda_k\setminus U_{\le T_*}$, and [[S2420]](1) bounds each on its hull.

The first inequality of S3167(1) is false (referee R18: Fourier expansion on hyperplanes $a^\perp$ gives $\binom{20}{3}\le0$), and clause (2) has no proof. Neither gets a successor.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 7.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the second inequality of S3167(1).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1) on each hull, which stands; re-pointed to S4090.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R21.md`): Correct. Cells partition $\Lambda_k\setminus U$ by $T(x)=\{l\in H:x\in A_l\}$; $g_{T_{\mathrm{red}}}^H=1$ on $\Omega_T^\circ$; S4090(1) and $D_k$ monotone bound each part. $\mu_0$ only splits the sum. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
