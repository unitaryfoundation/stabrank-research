---
id: S4066
aliases: [S4066]
kind: theorem
title: Hull-compressed 3-overlap slicing with the off-layer Hilbert term paid
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2342, S2820, S2821, S2880]
assumes: []
concludes: []
related: [S2826, S3831, S3834, S3222, S3225]
proofs: [attacks/round35-repair/W3-D-note.md#sec-4]
referees: [attacks/round36-referee/referee-N100.md]
superseded_by:
tags: [Dicke, layer-hull, slicing, off-layer, successor]
lean:
statement_sha: daa95bb41e50740f
---

## Statement

Let $n\ge k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $T_*=a_N-1+\lceil5k/2\rceil$, $e_{\mathrm{sh}}=0$, let $D_k$ be as in [[S0041]] and $h$ the Hilbert function of [[S0047]]. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact stabilizer decomposition with $c_l\in\mathbb Q(i)$, with $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ as in [[S2880]], let $Y:=\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$ and $Y_{\mathrm{off}}:=Y\setminus\Lambda_k$. For a flat $A$ meeting $\Lambda_k$ let $A^{(k)}$, $d^{(k)}(A)$, $r_1(A^{(k)})$, $s_{\max}^{(k)}(A)$ be as in [[S2820]], [[S2821]], and put $c_k=\frac{k-1}2+\frac1k$. Fix $D_*\ge T_*$, and split the triples $T\in\binom{H_{\mathrm{deep}}}3$ with $A_T\cap\Lambda_k\ne\emptyset$ into $\mathcal T_{\mathrm{lo}}(D_*)=\{T:d^{(k)}(A_T)\le D_*\}$ and $\mathcal T_{\mathrm{hi}}(D_*)=\{T:d^{(k)}(A_T)>D_*\}$. With $E_{\mathrm{hi}}(D_*):=\bigcup_{T\in\mathcal T_{\mathrm{hi}}(D_*)}(A_T\cap\Lambda_k)\setminus U_{\le T_*}$,
$$\binom nk\le|L|D_k(T_*)+\sum_{T\in\mathcal T_{\mathrm{lo}}(D_*)}\min\Big(D_{k-r_1(A_T^{(k)})}\big(d^{(k)}(A_T)\big),\ \big(1+c_ks_{\max}^{(k)}(A_T)\big)D_{k-1}\big(d^{(k)}(A_T)\big)\Big)+h_{E_{\mathrm{hi}}(D_*)}(k)+h_{Y_{\mathrm{off}}}(k).$$

## Description

Correct form of S2826(1): the sealed display plus the last term. The root's proof bounded $h_Y(k)$ by a sum over the in-layer sets $A_T\cap\Lambda_k$, that is, it dropped $Y_{\mathrm{off}}$. On Example E of `attacks/round35-repair/referee-X4.md` the root reads $\binom nk\le0$, while here $h_{Y_{\mathrm{off}}}(k)\ge\binom nk$. Same shape as [[S3831]], [[S3834]].

The hull gain is a statement on layer points only. Without the last term the valid form charges each triple the full $D_k(\dim A_T)$, which has no hull gain. Whether $h_{Y_{\mathrm{off}}}(k)$ can be made small is open, so this card recovers the hull saving only conditionally. That is a real loss against the root.

Clause 2 of S2826 stands (X4) and is not recarded: its three bullets are S2820(2) with S2821(1), S2824(1), and S2825(1) at $|T|=3$, and no live card uses it.

Since $E_{\mathrm{hi}}(D_*)\subseteq\Lambda_k$, the term $h_{E_{\mathrm{hi}}(D_*)}(k)$ equals $|E_{\mathrm{hi}}(D_*)|$.

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2826(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N100.md`): Minor. $h_Y\le h_{Y\cap\Lambda_k}+h_{Y_{\mathrm{off}}}$; layer points of $Y$ lie on a triple; each triple costs $\lvert A_T\cap\Lambda_k\rvert$, bounded by S2820(3), S2821(3). Same normalization slip as S4062. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
