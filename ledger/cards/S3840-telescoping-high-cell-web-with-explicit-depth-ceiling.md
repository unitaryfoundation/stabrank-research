---
id: S3840
aliases: [S3840]
kind: theorem
title: Telescoping zero-crosstalk high-cell web with explicit depth ceiling, m=3 to mu0=8
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0041, S0047, S0620, S2100, S2240, S2260, S2342, S2343, S2940, S4170, S4243]
assumes: []
concludes: []
related: [S2942, S2949, S2950, S2952, S2906, S3000, S3620]
proofs: [attacks/round35-repair/W2-D-note.md#sec-1, attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-22]
referees: [attacks/round36-referee/referee-N26.md]
superseded_by:
tags: [zero-crosstalk, telescoping, high-cell-elimination, layer-slicing, successor]
lean:
statement_sha: 00f528224c979a15
---

## Statement

Let $k\ge2$, $n\ge k$, $a_N:=\lceil\log_2\binom nk\rceil$, and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)\setminus\{0\}$, the deep phases normalized as in `S2342`(1). Fix $\mu_0\in\{3,\dots,8\}$, $e_{\mathrm{sh}}\ge0$ and an integer $\bar e\ge2$, and put
$$e_*:=e_{\mathrm{sh}}+\bar e,\qquad T_*:=a_N-1+\Big\lceil\frac k2(e_*+3)\Big\rceil.$$
Define $L,H,U_{\le T_*},H_{\mathrm{sh}},H_{\mathrm{deep}}$ at cutoff $T_*$ as in `S2240`, and $W_T,A_{T,a},\Omega_{T,a}^\circ,F_*(T,a)$ as in `S2940`, with $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ the full cell. For $3\le m\le\mu_0$ let
$$\mathcal H_m:=\big\{(T,a):T\in\tbinom{H_{\mathrm{deep}}}m,\ a\in W_T,\ \Omega_{T,a}^\circ\ne\emptyset,\ \dim F_*(T,a)>T_*\big\},$$
and let $\mathrm{Ov}_m^{\mathrm{lo}}\subseteq\mathbb F_2^n$ be the union of the fibres $\Omega_{T,a}^\circ$ with $|T|=m$, $\dim F_*(T,a)\le T_*$. Assume

(R) for every $3\le m\le\mu_0$ and $(T,a)\in\mathcal H_m$ there are $f_{l,T,a}\in\varpi^{-e_*}R$ $(l\in T)$ with $\sum_{l\in T}f_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$.

(R) holds unconditionally when $\bar e=s_{\mathbb R}(\mu_0)$, that is, $\bar e=2,4,4,6,8,10$ for $\mu_0=3,4,5,6,7,8$.

Let $\widetilde G_H^{(2)}=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}$ with $\tilde c_l$ from `S2343` or from `S2952`(1). For every $(T,a)$ with $3\le|T|\le\mu_0$, $a\in W_T$, and $l\in T$ define recursively on $|T|$
$$\widehat c_{l,T,a}:=\tilde c_l+\sum_{j=3}^{|T|-1}\ \sum_{\substack{S\subset T,\ |S|=j,\ l\in S\\(S,a|_S)\in\mathcal H_j}}\big(f_{l,S,a|_S}-\widehat c_{l,S,a|_S}\big),$$
and for $(T,a)\in\mathcal H_m$ let $\tilde h_{T,a}:=\sum_{l\in T}(f_{l,T,a}-\widehat c_{l,T,a})\tau_l\mathbf 1_{B}$ with $B=A_{T,a}$ if $m<\mu_0$ and $B=F_*(T,a)$ if $m=\mu_0$. Then:

1. $\widehat c_{l,T,a}$ and, on $\mathcal H_m$, $f_{l,T,a}-\widehat c_{l,T,a}$ lie in $\varpi^{-e_*}R$.

2. The web $G:=\widetilde G_H^{(2)}+\sum_{m=3}^{\mu_0}\sum_{(T,a)\in\mathcal H_m}\tilde h_{T,a}$ has all pieces of dimension $\ge T_*+1$ and depth $\le e_*$, and $G(x)=\mathbf 1_{\Lambda_k}(x)$ for every $x\in\mathbb F_2^n\setminus\big(U_{\le T_*}\cup\bigcup_{m=3}^{\mu_0}\mathrm{Ov}_m^{\mathrm{lo}}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\big)$.

3. Let $\mathcal F$ be the set of inclusion-maximal hulls $F_*(T,a)$ with $3\le|T|\le\mu_0$, $\Omega_{T,a}^\circ\ne\emptyset$, $\dim F_*(T,a)\le T_*$. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
$$\binom nk\le\big(|L|+|\mathcal F|\big)D_k(T_*)+h_E(k),$$
with $D_k$ as in `S0041` and $h_E$ as in `S0047`.

## Description

Corrected form of S2942. The root sets the ceiling to $6$ at $\mu_0\in\{7,8\}$ and calls clause 3 unconditional, but there is no multiplicity bound here: $\mu_0$-cells are punctured by $\mathrm{Ov}_{\mu_0+1}$, so only $s_{\mathbb R}(7)=8$ and $s_{\mathbb R}(8)=10$ are available (R08). What changed: the ceiling is a parameter, the one property the proof uses is the hypothesis (R), and (R) is proved at $s_{\mathbb R}(\mu_0)$. For $\mu_0\le6$ this is S2942 verbatim. The ceiling $6$ at $\mu_0\in\{7,8\}$ survives exactly when (R) is verified at $\bar e=6$ (the S2902/S2904/S2905 regime), and then with the smaller $T_*$. Whether (R) holds at $\bar e=6$ in general is open, and S2107 is its single-flat core.

Also added: $\widehat c$ is defined on low fibres (used by S3846), $\tilde c_l$ may come from S2952(1), $\Omega^\circ$ is the full cell, $E$ is a subset of $\mathbb F_2^n$. The last two are what the S0052 pairing needs. Stated once with all clauses so that users of S2942 re-point to one id.

## Evidence

Proof: `attacks/round35-repair/W2-D-note.md#sec-1`, which rests on route 33 Theorem 2.2 (checked line by line by R08 for $\mu_0\le6$, `attacks/round35-repair/referee-R08.md`).

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of S2942.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N26.md`): Minor. (R), the $s_{\mathbb R}$ table and clauses 1-3 re-derived. One slip: $T_*$ misses sealed S0052's threshold; clause 3 rests on route 04 Theorem 4.2, which is S4060. |
- 2026-10-30 $k\ge2$: clause 3 is S4170(3) at $e=e_*$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Uses $s_{\mathbb R}(8)=10$ for (R), clause 1 of S4243; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
