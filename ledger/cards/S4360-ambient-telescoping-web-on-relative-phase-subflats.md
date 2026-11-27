---
id: S4360
aliases: [S4360]
kind: theorem
title: Ambient telescoping high-cell web on relative-phase subflats and its slicing inequality
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S2100, S2240, S2260, S2342, S2343, S2940, S4170, S4243]
assumes: []
concludes: []
related: [S3560, S3000, S3840, S2941, S2942, S3561]
proofs: [attacks/round38-prove/P05-note.md#s4360]
referees: [attacks/round38-prove/referee-Q09.md]
superseded_by:
tags: [Dicke, fixed-k, ambient-subflat, zero-crosstalk, telescoping, successor, round38]
lean:
statement_sha: ff46b1c73db8db59
---

## Statement

Let $k\ge2$, $n\ge k$, and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)\setminus\{0\}$, the deep phases normalized as in [[S2342]](1). Fix integers $\mu_0\ge3$, $e_{\mathrm{sh}}\ge0$, $\bar e\ge2$, $T_*\ge k$, and put $e_*:=e_{\mathrm{sh}}+\bar e$. Define $L,H,U_{\le T_*},H_{\mathrm{sh}},H_{\mathrm{deep}}$ as in [[S2240]] and $W_T,A_{T,a},\Omega_{T,a}^\circ$ as in [[S2940]], with $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ the full cell. For $3\le m\le\mu_0$ let
$$\mathcal H_m^{\mathrm{amb}}:=\big\{(T,a):T\in\tbinom{H_{\mathrm{deep}}}m,\ a\in W_T,\ \Omega_{T,a}^\circ\ne\emptyset,\ \dim A_{T,a}>T_*\big\},$$
and let $\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}$ be the union of the fibres $\Omega_{T,a}^\circ$ with $|T|=m$, $\dim A_{T,a}\le T_*$.

1. For every $m\ge2$, $T\in\binom{H_{\mathrm{deep}}}m$ with $A_T\ne\emptyset$ and $a\in W_T$: $A_{T,a}\setminus(U_{\le T_*}\cup\mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))=\Omega_{T,a}^\circ$. The fibres $\Omega_{T,a}^\circ$ are pairwise disjoint, and $\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}$ lies in the union of the fibres with $\dim F_*(T,a)\le T_*$.
2. Consider the hypothesis $(\mathrm R^{\mathrm{amb}})$: for every $3\le m\le\mu_0$ and $(T,a)\in\mathcal H_m^{\mathrm{amb}}$ there are $f_{l,T,a}\in\varpi^{-e_*}R$ $(l\in T)$ with $\sum_{l\in T}f_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$. It holds whenever $\bar e\ge s_{\mathbb R}(\rho)$ for all $\rho\le\mu_0$, with $s_{\mathbb R}$ as in [[S2100]](ii); in particular for $\mu_0\le8$ and $\bar e=s_{\mathbb R}(\mu_0)$, that is, $\bar e=2,4,4,6,8,10$ for $\mu_0=3,\dots,8$.

Assume $(\mathrm R^{\mathrm{amb}})$. Let $\widetilde G_H^{(2)}=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}$ with $\tilde c_l$ from [[S2343]]. For $3\le|T|\le\mu_0$, $a\in W_T$, $l\in T$ define recursively on $|T|$
$$\widehat c_{l,T,a}:=\tilde c_l+\sum_{j=3}^{|T|-1}\ \sum_{\substack{S\subset T,\ |S|=j,\ l\in S\\(S,a|_S)\in\mathcal H_j^{\mathrm{amb}}}}\big(f_{l,S,a|_S}-\widehat c_{l,S,a|_S}\big),$$
for $(T,a)\in\mathcal H_{|T|}^{\mathrm{amb}}$ let $\tilde h_{T,a}^{\mathrm{amb}}:=\sum_{l\in T}(f_{l,T,a}-\widehat c_{l,T,a})\tau_l\mathbf 1_{A_{T,a}}$, and put $G:=\widetilde G_H^{(2)}+\sum_{m=3}^{\mu_0}\sum_{(T,a)\in\mathcal H_m^{\mathrm{amb}}}\tilde h_{T,a}^{\mathrm{amb}}$.

3. All $\widehat c_{l,T,a}$ and, on $\mathcal H^{\mathrm{amb}}$, all $f_{l,T,a}-\widehat c_{l,T,a}$ lie in $\varpi^{-e_*}R$, and every piece of $G$ has dimension $\ge T_*+1$ and depth $\le e_*$.
4. $G(x)=\mathbf 1_{\Lambda_k}(x)$ for every $x\in\mathbb F_2^n\setminus\big(U_{\le T_*}\cup\bigcup_{m=3}^{\mu_0}\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\big)$.
5. Let $T_*\ge a_N-1+\lceil\frac k2(e_*+3)\rceil$ with $a_N=\lceil\log_2\binom nk\rceil$, and let $\mathcal A_{\mathrm{lo}}$ be the set of flats $A_{T,a}$ with $3\le|T|\le\mu_0$, $\Omega_{T,a}^\circ\ne\emptyset$, $\dim A_{T,a}\le T_*$. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
$$\binom nk\le\big(|L|+|\mathcal A_{\mathrm{lo}}|\big)D_k(T_*)+h_E(k).$$

## Description

Successor of S3560. Clauses 1, 2 of S3560 are clause 1 here. Its clause 3 had no parameter fixing the closure, and it named corrections that exist only for $3\le m\le8$. Here the ceiling is a parameter, the one property used is $(\mathrm R^{\mathrm{amb}})$, and the closure threshold is explicit. This is S3840 with every level, top level included, supported on $A_{T,a}$ and with $\mathcal H_m$ defined by $\dim A_{T,a}$. So a fibre punctured by $\mathrm{Ov}_{m+1}$ down to a low hull stays eliminated when its ambient flat is high. At $\mu_0=3$, $\bar e=2$ it is S3000(2),(3).

Proof: the pointwise computation of S3840, with the recursion for $\widehat c$ collapsing the coefficient of $\tau_l(x)$ to $f_{l,T_0,a_0}$; then S4170(3).

## Evidence

`attacks/round38-prove/P05-note.md`, sections S3560 and S4360.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3560.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q09.md`): Correct. Set identity, Smith step on $N_J$, recursion collapse to $f_{l,T_0,a_0}$ and S4170(3) all rederived; $s_{\mathbb R}$ list $2,4,4,6,8,10$ matches S2100(ii), S2260(b), S4243(1). |
- 2026-10-31 Created as successor of S3560; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
