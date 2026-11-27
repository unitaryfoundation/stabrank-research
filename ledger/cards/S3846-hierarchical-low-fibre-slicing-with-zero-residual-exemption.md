---
id: S3846
aliases: [S3846]
kind: theorem
title: Hierarchical low-fibre slicing inequality with zero-residual exemption, mu0 at most 8
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2940, S3840, S3844, S4170]
assumes: []
concludes: []
related: [S2949, S2954, S2955, S2956, S2952, S3625]
proofs: [attacks/round35-repair/W2-D-note.md#sec-3, attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-53]
referees: [attacks/round36-referee/referee-N26.md]
superseded_by:
tags: [hierarchical-absorption, jump-cells, layer-slicing, general-mu0, successor]
lean:
statement_sha: 9d7647eb07c5667e
---

## Statement

In the setting of `S3840` (with hypothesis (R), and writing $T_*$ for its cutoff), call a fibre $(T,a)$ with $3\le|T|\le\mu_0$, $\Omega_{T,a}^\circ\ne\emptyset$, $\dim F_*(T,a)\le T_*$ a low fibre, and call a low fibre zero-residual if $\sum_{l\in T}\widehat c_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$. Let $\mathcal L_m$ be the set of low fibres with $|T|=m$ that are not zero-residual.

Fix integers $d_2^*\ge d_3^*\ge\dots\ge d_{\mu_0-1}^*\ge T_*$. For $2\le j\le\mu_0-1$ let $\mathcal P_j$ be the set of inclusion-maximal flats among the non-empty $A_S$ with $S\in\binom{H_{\mathrm{deep}}}j$, $\dim A_S\le d_j^*$. For $3\le m\le\mu_0$ let $\mathcal J_m$ be the set of inclusion-maximal hulls $F_*(T,a)$ with $(T,a)\in\mathcal L_m$ such that every $S\subset T$ with $2\le|S|\le m-1$ has $\dim A_S>d_{|S|}^*$. Then for every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
$$\binom nk\le|L|\,D_k(T_*)+\sum_{j=2}^{\mu_0-1}|\mathcal P_j|\,D_k(d_j^*)+\sum_{m=3}^{\mu_0}|\mathcal J_m|\,D_k(T_*)+h_E(k),$$
with $D_k$ as in `S0041`.

## Description

Corrected form of clause 1 of S2949, and the common form of the inequalities of S2954(1), S2955(2) and S2956. Three changes.

1. It sits on S3840, so at $\mu_0\in\{7,8\}$ the cutoff is the one (R) allows, and nothing is unconditional at ceiling 6. R08: the sealed inequality is proved for $\mu_0\le6$ only.
2. $D_k$ is the S0041 function. S2954 to S2956 used a smaller formula which is no capacity.
3. The word "unpaired" of S2954 to S2956 is replaced by "not zero-residual". S2952 absorbs a paired fibre into $\widetilde G_H^{(2)}$ alone, but the web also carries high 3-cell corrections supported on all of $A_{S,b}$, and those need not vanish on a paired $\delta=2$ fibre (R09). Zero-residual is the exact condition: the web at $x\in\Omega_{T,a}^\circ$ low equals $t^H_{\mathrm{sh}}(x)+\sum_{l\in T}\widehat c_{l,T,a}\tau_l(x)$.

The families shrink as zero-residual fibres leave, so the inequality with all low fibres counted is a weakening. A low fibre with no $(S,a|_S)$ in any $\mathcal H_j$, $S\subset T$, has $\widehat c=\tilde c$. So with $\tilde c$ from S2952 the following are zero-residual: paired Type (4) fibres of S2952(3) (no realized 3-subcell, S2344(2)); Type (2+2) fibres of S2952(2) with $\delta\ge3$ (S2682(2), S2344(1)); domino fibres of S3848 when no compatible high sub-fibre exists. Type (2+2) at $\delta=2$ can have a realized 3-subcell, and then it is not exempt automatically.

The step gaps $c_j^*\ge1$ of the root are not used and are dropped. Its dichotomy is the definition of $\mathcal P_j$, $\mathcal J_m$ above.

## Evidence

Proof: `attacks/round35-repair/W2-D-note.md#sec-3`. Route 33 Theorem 5.3(1) for the partition.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2949.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N26.md`): Minor. Pointwise formula and the absorb/jump partition re-derived, so $G=\mathbf 1_{\Lambda_k}$ off $E'$. Same single repair: the closure step is S4060, not sealed S0052. |
- 2026-10-30 $k\ge2$: the closure step is S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
