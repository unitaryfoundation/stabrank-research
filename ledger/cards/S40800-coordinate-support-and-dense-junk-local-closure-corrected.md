---
id: S40800
aliases: [S40800]
kind: theorem
title: coordinate-support and dense-junk local closure (corrects S40685) - sublinear average support beats 6/5 and 32/25 with no 16/13 cap; tight regime pins linear average support m^(1-5eps-o(1)) (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S2303, S35820, S35821, S36660, S36780, S37300, S37384, S37385, S37571, S37700, S37744, S37880]
assumes: []
concludes: []
related: [S37820, S40408, S40410, S40600, S40685, S40686, S40801, S40803, S40804]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md, attacks/round62-dicke-beyond-32-25/11-referee-08.md]
referees: [attacks/auto-S40800-referee-coordinate-support/referees.md#01-referee-s40800]
superseded_by:
tags: [W-state, product, local-uncertainty, coordinate-support, junk-excess, second-layer, third-layer, NORM-BASED, round62]
lean:
statement_sha: e21da5401eb7ade7
---

## Statement

Let $\phi=W_a\otimes\Phi$ ($a\ge 4$, $\Phi\ne 0$, $g=\chi(\Phi)$) on disjoint blocks $A,R$ ($|A|=a$), and $(T,c)$ a zero-sum-free decomposition of $\phi$ with $K=|T|$ terms. For each $w\in T$, let $I_w=\{i\in A:e_i\in\pi_A(A_w)\}$, $s_w=|I_w|$, $S=\sum_{w\in T}s_w\ge ag$, and choose any subset $C_w\subseteq A$; put $\widetilde\Delta_w:=\dim\pi_{A\setminus C_w}(\pi_A(V_w))\ge 0$, $S_C:=\sum_{w\in T}|C_w|$, $p_0:=\frac{ag}{2K}-1$, and $\widetilde N_{\mathrm{junk}}:=|\{w\in T:\widetilde\Delta_w>\max(p_0/8,0)\}|$.
- (a) If $p_0\ge 1$, there exist $B'\subseteq A$ of size $p\ge p_0$ and $u\in T$ with $\pi_{B'}(V_u)=\mathbb F_2^{B'}$ such that at every $x\in T$ with $\delta(u,x)\le p/2$, with $N_{\mathrm{loc}}=\widetilde N_{\mathrm{junk}}+\lfloor 8 S_C/a\rfloor$, $\rho_K=\lceil\sqrt{2\log_2(16K)}\rceil+1$, $s_{\mathrm{loc}}=4(N_{\mathrm{loc}}+1)2^{\rho_K-1}$, and $H_{\mathrm{loc}}=\lfloor 8+2\log_2 K+12\sqrt{s_{\mathrm{loc}}\log_2(2 s_{\mathrm{loc}})}\rfloor+1$: every integer $\rho\ge 0$ with $\rho+H_{\mathrm{loc}}\le\frac p4-\log_2(4K^2)$ admits $v\in T$ with $\rho<\delta(x,v)\le\rho+H_{\mathrm{loc}}$; and for every integer $k\ge 1$ with $k H_{\mathrm{loc}}(2+h_k)+H_{\mathrm{loc}}+\log_2(4K^2)+6\le p/4$, some Hermitian Pauli operator on $A\cup R$ whose $X$-part has at least two ones in $A$ fixes $u$ and at least $\frac{25}{57}k$ further terms of $T$.
- (b) Taking $C_w=C(\pi_A(V_w)):=\{i\in A:\exists v\in\pi_A(V_w),\,v_i=1\}$ (so $\widetilde\Delta_w=0$ identically), there exist absolute constants $C,C'>0$ such that for all integers $m\ge 8$ and every nonzero $\Phi$ with $g=\chi(\Phi)\ge\sqrt m$, letting $T_i$ be any optimal decomposition of $W_{m-2i}\otimes\Phi$ ($0\le i<\lfloor m/4\rfloor$), $\bar c_i:=\frac{1}{|T_i|}\sum_{w\in T_i}|C(\pi_A(V_w))|$, and $\rho:=\max_i(\bar c_i/m)\in(0,1]$,
  $$\chi(W_m\otimes\Phi)\ \ge\ \min\left\{\frac{mg}{4},\ \big(m^2 g\,\rho^{-1/2}\big)^{2/5}\right\}\,2^{-C\sqrt{\log_2(2mg)}}.$$
  In particular, $\gamma(m,m)\ge m^{6/5}\rho^{-1/5}2^{-C\sqrt{\log_2(2m)}}$ and $\chi(W_m^{\otimes 3})\ge m^{32/25}\rho^{-1/5}2^{-C\sqrt{\log_2(2m)}}$; contrapositively, for every $\epsilon\in\mathbb R$, $\gamma(m,m)\le m^{6/5+\epsilon}$ (resp. $\chi(W_m^{\otimes 3})\le m^{32/25+\epsilon}$) forces some stage $a\in[\lceil m/2\rceil,m]$ where every optimal decomposition of $W_a\otimes W_m$ (resp. $W_a\otimes W_m^{\otimes 2}$) has average block-$A$ coordinate support $\ge m^{1-5\epsilon}2^{-C'\sqrt{\log_2(2m)}}$.
- (c) For every integer $m\ge 1$, every nonzero $\Phi$ with $g=\chi(\Phi)\ge\sqrt m$, $1\le\lambda\le g^2/\sqrt m$, and $\delta\in(0,1]$, if every $a\in[\lceil m/2\rceil,m]$ has an optimal decomposition $T$ of $W_a\otimes\Phi$ with covers $C_w\subseteq A$ satisfying $\sum_{w\in T}|C_w|\le\lambda S$ and $\widetilde N_{\mathrm{junk}}\le|T|^{1-\delta}$, then $\chi(W_m\otimes\Phi)\ge\min\{(m^2 g^{2/3}\lambda^{-1/3})^{6/13},\,(m^2 g)^{2/(5-\delta)}\}2^{-C\sqrt{\log_2(2mg)}}$.

## Description

Corrected replacement for [[S40685]]. All core mathematics of [[S40685]] stands; two Statement precision fixes are applied: (1) in (a), "block-$A$ Hermitian Pauli" is corrected to "Hermitian Pauli operator on $A\cup R$ whose $X$-part has at least two ones in $A$" (matching [[S37880]] and [[S40600]](b), since the certified Pauli may act nontrivially on $R$ and requires $X$-weight $\ge 2$ in $A$ for R5 [[S35821]]); (2) in (c), the quantification over $m\ge 1$ and $\Phi\ne 0$ is made explicit (with $1\le m\le 7$ absorbed by $C\ge 3$), and `S0314`, `S37571` are added to `uses`. Referee 11 also verifies unconditionally that $\bar c_i\ge 2/3$ ($\rho\ge \frac{2}{3m}$) for every optimal decomposition of $W_{a_i}\otimes\Phi$ ($a_i\ge 5$), so at both layers 2 and 3 the ratio $(m^2 g\rho^{-1/2})^{2/5}/(mg/4)\le 4(3/2)^{1/5}g^{-3/5}\ll 1$ drops the $\min$ for arbitrary $g=\gamma(m,m)$ without assuming $g=m^{6/5}$, and repairs the $3 H_{\mathrm{loc},i}\to 4 H_{\mathrm{loc},i}$ trigger slip in the proof of (c). NORM-BASED via [[S2303]](2) and [[S37744]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Theorem 1.6).
- `attacks/round62-dicke-beyond-32-25/11-referee-08.md`, Section 2.3.

## History

- 2026-11-25 created in round 62 by referee 11 as corrected replacement for S40685.
- 2026-12-02 fresh referee (agent C, PR 65; `attacks/auto-S40800-referee-coordinate-support/referees.md#01-referee-s40800`): Correct, clauses (a), (b), (c), every named step re-derived. Citation scope noted, none affecting the Statement: slice service is in the Description of [[S37700]], not its Statement; the R5 move of [[S35821]] is stated for $W_a\otimes W_b$ but its proof works for $W_a\otimes\Phi$; step (a.2) uses the Prim argument of the Description of [[S37384]]; the layer-2 step "$\rho\ge1/m$" of file 08 is circular as written and is replaced by referee 11's unconditional $\rho\ge\frac2{3m}$. Status set to refereed.
