---
id: S3842
aliases: [S3842]
kind: theorem
title: Parity-hull active-cell Kraft inequality and partner forcing on the full web
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0041, S2621, S2940, S3841, S4090]
assumes: []
concludes: []
related: [S2946, S2944, S2622]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-43]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [active-cell-kraft, parity-hull, successor]
lean:
statement_sha: 3fdcc32cc5e86f46
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb C\setminus\{0\}$, $T_*\ge0$, and $L,H,U_{\le T_*},C_T^H,g_T^H,P_T^{\ne0}$ as in `S2621`. Let $T\subseteq H$, $|T|=m\ge2$, $a\in W_T$, with $\Omega:=(C_T^H\setminus U_{\le T_*})\cap A_{T,a}\cap\Lambda_k\ne\emptyset$, and let $F:=\mathrm{aff}_{\mathbb F_2}(\Omega)$, $d:=\dim F$. Then, with $D_k$ as in `S0041`,
$$2^{d-2(m-1)}\le\big|\mathrm{supp}_F(P_T^{\ne0})\big|\le D_k(d)+|F\cap U_{\le T_*}|+\Big|\bigcup_{l\in H\setminus T}(F\cap A_l)\Big|,$$
and every non-empty $F\cap A_l$ $(l\in H\setminus T)$ has codimension $\ge2$ in $F$. If moreover $d\ge T_*+2(m-1)+\lceil\log_2(4|L|)\rceil$ and $2^{d-2(m-1)-2}>D_k(d)$, then
$$\sum_{l\in H\setminus T:\ F\cap A_l\ne\emptyset}2^{-\mathrm{codim}_F(F\cap A_l)}>2^{-2(m-1)-1},$$
so some $l\in H\setminus T$ has $2\le\mathrm{codim}_F(F\cap A_l)\le2(m-1)+\lceil\log_2|H\setminus T|\rceil+1$.

## Description

Clause 1 of S2946, with $D_k$ pinned to S0041 and the hull taken of the in-layer fibre, as the root does. R08 confirmed it. A point of $F$ off $\Lambda_k$, off $U_{\le T_*}$ and off every $A_l$ $(l\in H\setminus T)$ has active set $T$, so $g_T^H=0$ there by `S2621`(1); `S2420`(1) bounds $|F\cap\Lambda_k|$. The codimension-2 claim is the one-line argument of S2944(1) applied to $\Omega$: a puncture of codimension 0 or 1 would confine $\Omega$ to a proper subflat of its hull. If $L=\emptyset$ read the $\log_2$ term as $0$.

The closed form of clause 2 of S2946 was the false part; see S3843.

## Evidence

Route 33 Theorem 4.3(1); `attacks/round35-repair/referee-R08.md`, section S2946.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2946.
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; the sealed text is unaffected; re-pointed to S4090.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. S3841 on the hull, S2621(1) off the punctures, S4090(1) for the layer, union bound; the codimension-2 and Kraft steps were rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
