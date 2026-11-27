---
id: S3878
aliases: [S3878]
kind: theorem
title: zero-crosstalk web correcting deep 3-cells on high parity hulls
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0420, S2240, S2260, S2343, S3870, S4080]
related: [S2802, S3000, S3879]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md#thm-31]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [project-b, zero-crosstalk, smith-normal-form, ov3]
statement_sha: e71d8fbda051d6df
---

## Statement

In the setting of [[S3870]], with $n\ge k\ge2$ and $T_*\ge k$, for $T\in\binom{H_{\mathrm{deep}}}3$ with $\Omega_T^\circ\ne\emptyset$ and $a\in\{0,1\}$ with $\Omega_{T,a}^\circ\ne\emptyset$ let $F_*(T,a):=\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ)$, and let $\mathrm{Ov}_3^{\mathrm{lo}}$ be the union of the slices $\Omega_{T,a}^\circ$ with $\dim F_*(T,a)\le T_*$. Let $\widetilde G_H^{(2)}=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}$ be the web of [[S2343]]. Then for every $(T,a)$ with $\dim F_*(T,a)>T_*$ there are $f_{l,T,a}\in\varpi^{-(e_{\mathrm{sh}}+2)}R$, $l\in T$, such that
$$\widetilde G:=\widetilde G_H^{(2)}+\sum_{(T,a):\ \dim F_*(T,a)>T_*}\ \sum_{l\in T}(f_{l,T,a}-\tilde c_l)\,\tau_l\mathbf 1_{F_*(T,a)}$$
has all flats of dimension $>T_*$, all coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)}R$, and $\widetilde G(x)=\mathbf 1_{\Lambda_k}(x)$ for every $x\in\mathbb F_2^n\setminus(U_{\le T_*}\cup\mathrm{Ov}_3^{\mathrm{lo}}\cup\mathrm{Ov}_4(H_{\mathrm{deep}}))$.

## Description

Route 26 Theorem 3.1(1), in the route's setting. Successor of S2802(1). The sealed S2802 is a different statement; see W2-E-note section 9.

The sealed clause 1 takes a web of the form $\sum_e\tilde g_e\mathbf 1_{A_e}$, which is not S2343's, says that it equals $c_{l_1}\phi_{l_1}+c_{l_2}\phi_{l_2}$ on the cell (S2343 replaces these coefficients: in a component of depth $\ge e_{\mathrm{sh}}+3$ the root coefficient is $0$), and has a shallow term $G_{\mathrm{sh}}^{\mathrm{trunc}}$ that no card defines. Its statements on disjoint supports are the case split below and hold.

The corrections cancel the web on the slice, not the slice itself: no point leaves $\Omega_{T,a}^\circ$. Eliminated means that $\widetilde G$ agrees with $\mathbf 1_{\Lambda_k}$ there, so the slice need not be covered in the closure argument. [[S3000]](2) is the same statement with flats $A_{T,a}\supseteq F_*(T,a)$, hence a larger set of eliminated slices.

Proof. Fix $(T,a)$. By [[S2401]] the two parities $\lambda_{l_1}\oplus\lambda_{l_2}$, $\lambda_{l_1}\oplus\lambda_{l_3}$ are constant on $\Omega_{T,a}^\circ$, so on $F_*(T,a)$; thus $\tau_l=\eta_l\tau_{l_1}\epsilon_l$ there, with $\eta_l\in\mu_4$ and $\epsilon_l$ a sign. By [[S2240]](1), $\sum_{l\in T}c_l\tau_l=t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $\Omega_{T,a}^\circ$. The sign matrix has 3 columns, so [[S0420]], [[S2260]] ($s_{\mathbb R}(3)=2$: invariant factors divide $(1,2,2)$) solve this system in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. Pointwise, for $x$ off the excluded set, $|T_{\mathrm{deep}}(x)|\in\{0,2,3\}$. If it is $0$ or $2$, no $F_*(T,a)$ contains $x$ and [[S2343]](1) applies. If it is $3$, $x\in\Omega_{T_0,a_0}^\circ$ with $\dim F_*(T_0,a_0)>T_*$, the hulls at the two values of $a$ are disjoint, every other $T$ has $x\notin A_T$, and the single correction gives $t_{\mathrm{sh}}^H(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$.

## Evidence

`attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Theorem 3.1(1), proof lines 187-196. R11, last paragraph: the route passes because its $\Omega_T^\circ$ is the full cell.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2802(1).
- 2026-10-30 attacks/round36-referee/Z1-report.md: leader parity is S4080(5); the second parity is fixed by the slice.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. Sign matrix with 3 columns has invariant factors dividing $(1,2,2)$, so $f_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$; hulls of the two slices are disjoint; pointwise case split at $|T_{\mathrm{deep}}(x)|\in\{0,2,3\}$ holds. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
