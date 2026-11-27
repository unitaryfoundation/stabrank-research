---
id: S4422
aliases: [S4422]
kind: theorem
title: Subflat slicing with the full sector paid at isolating dimension k, and the hub-tree bounds up to a_full <= 2 a_N / k
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S0100, S2880, S3620, S3797, S4041, S4160, S4043]
assumes: []
concludes: []
related: [S2890, S3225, S2107, S3621, S3631, S4043, S4044, S4045, S3885]
proofs: [attacks/round38-prove/P11-note.md#s2890]
referees: [attacks/round38-prove/referee-Q20.md]
superseded_by:
tags: [Dicke, subflat-closure, full-support-absorption, hub-tree, fixed-k, round38]
lean:
statement_sha: c2c82320b18622a7
---

## Statement

In the notation of [[S3797]], let $k\ge2$ with $a_N\ge k$. Call an affine flat $F$ *admissible at $A$*, for an integer $A\ge0$, if $\dim F>T_*$, $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$, and $a_{\mathrm{full}}(F)\le A$, with $V$, $\rho$, $a_{\mathrm{full}}(F)$ as in [[S4041]]. Put $\Delta(F)=\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$, $\tau^\sharp_A=k+\lceil\frac k2(e_{\mathrm{sh}}+A+3)\rceil$ and $T^\sharp_A=\max(T_*,\tau^\sharp_A-1)$. Then $T^\sharp_A=T_*$ whenever $A\le\frac2ka_N$, and:

1. If $F$ is admissible at $A$, then
$$|F\cap\Lambda_k|\le|L(F)|\,D_k(T_*)+\rho\,D_k(\tau^\sharp_A-1)+h_{\Delta(F)}(k)\le M\,D_k(T^\sharp_A)+h_{\Delta(F)}(k).$$
2. Let $\mathcal T$ be a tree as in [[S4043]] whose regular leaves are admissible at $A$. If $\sum_{v\in\mathcal L_{\mathrm{reg}}}h_{\Delta(F_v)}(k)\le(1-\delta)\binom nk$, $\delta\in(0,1]$, then $M\ge\delta\binom nk/\big(|\mathcal L_{\mathrm{term}}|\,D_k(T^\sharp_A)\big)$.
3. In the setting of [[S2880]], with $\varpi^3$-normalized coefficients, let $F_1,\dots,F_B$ be admissible at $A$, $\Delta^{\mathrm{in}}=\Delta_3(H_{\mathrm{deep}})\cap\Lambda_k$, $\Delta^{\mathrm{out}}=\Delta_3(H_{\mathrm{deep}})\setminus\Lambda_k$, $\Delta^{\mathrm{in}}_{\mathrm{rem}}=\Delta^{\mathrm{in}}\setminus\bigcup_bF_b$. If $|\Delta^{\mathrm{in}}_{\mathrm{rem}}|+\sum_bh_{\Delta(F_b)}(k)+h_{\Delta^{\mathrm{out}}}(k)\le(1-\delta)\binom nk$, then $M\ge\delta\binom nk/\big((B+1)D_k(T^\sharp_A)\big)$.
4. If a coordinate subcube $\mathcal Q=\mathbb F_2^S\times\{0\}$ is admissible at $A$ and $h_{\Delta(\mathcal Q)}(k)\le(1-\delta)\binom{|S|}k$, then $M\ge\delta\binom{|S|}k/D_k(T^\sharp_A)$.

## Description

[[S4041]] with $a_N$ replaced by $k$ in its threshold for rays, by the isolating subcube of [[S3620]], [[S3621]], [[S3631]]. Clause 1 at $A\le\frac2ka_N$ has cost $(|L(F)|+\rho)D_k(T_*)$, so the regime $a_{\mathrm{full}}\le2$ of [[S4041]](2), [[S4043]], [[S4044]], [[S4045]] grows to about $a_{\mathrm{full}}\le2\log_2(n/k)$.

Consequence for [[S2890]]. Its missing step was a node bound at $a_{\mathrm{full}}\ge3$. Clauses 2, 3, 4 at $A\le\frac2ka_N$ are its displays, without the term $\sum r_i$ in (3). At $A=O_k(\log n)$, $D_k(T^\sharp_A)=O_k((\log n)^k)$, so they give its rates. And [[S2107]] supplies such an $A$ for every rank-attaining decomposition: $a_{\mathrm{full}}(F)\le2\lceil\log_2\rho\rceil$ and $\rho\le M\le\binom nk$, so $A=2a_N$. Thus **[[S2107]] implies the rates of S2890 and Routes C, D of [[S3225]]**, and it gives $A\le\frac2ka_N$ on flats with $\rho\le n/(2k)$. The single-flat log law is what those routes need.

Proof of clause 1: expand $g$ in an $R$-basis of $\rho$ rays of $L_S(V)$, as in [[S4041]]. Rays of dimension $\ge\tau^\sharp_A$ stay, the others go to the exceptional set $E'$. For $y\in(F\cap\Lambda_k)\setminus E'$ apply [[S3620]] on $W=F\cap\{x\supseteq y\}$, of codimension $\le k$ in $F$. Shallow and exchanged pieces clear it by $T_*+1\ge k+\frac k2(e_{\mathrm{sh}}+5)$, which is where $a_N\ge k$ enters. Clauses 2, 3, 4 sum as in [[S4043]] and [[S4045]]; clause 3 uses [[S2880]](3) at the root. If $a_N<k$, [[S4041]] is at least as strong.

The hypothesis of admissibility does not ask $\dim F\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a_{\mathrm{full}}(F)+3)\rceil$: the rays, not $F$, carry the depth.

## Evidence

`attacks/round38-prove/P11-note.md`, section S2890. Template: `attacks/round35-repair/W3-B-note.md`, sections 1 to 3.

## History

- 2026-10-31 created in round 38 by agent P11, partial result for S2890 and S3225.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q20.md`): Correct. S3620 on $W=F\cap W_y$: $T_*+1-k\ge\frac k2(e_{\mathrm{sh}}+5)$ by $a_N\ge k$, rays by $\tau^\sharp_A$. $G=\mathbf 1_S$ off $E'$ as in S4041's proof. Clauses 2 to 4 sum correctly; $T^\sharp_A=T_*$ claim checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
