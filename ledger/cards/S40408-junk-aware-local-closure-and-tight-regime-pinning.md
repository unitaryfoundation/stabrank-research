---
id: S40408
aliases: [S40408]
kind: theorem
title: junk-aware local closure and tight-regime dichotomy - bounded junk excess beats 6/5 up to 16/13 and 32/25 up to 84/65; staying at 6/5 or 32/25 forces K m^(-o(1)) high-junk-excess terms (NORM-BASED)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S2303, S35820, S35821, S36660, S36780, S37300, S37384, S37385, S37700, S37744, S37880]
assumes: []
concludes: []
related: [S37820, S40410, S40411]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: []
superseded_by: S40600
tags: [W-state, product, local-uncertainty, junk-excess, second-layer, third-layer, NORM-BASED]
lean:
statement_sha: 70a738a46d4ab97c
---

## Statement

Let $\phi=W_a\otimes\Phi$ ($a\ge4$, $\Phi\ne0$, $g=\chi(\Phi)$) on disjoint blocks $A,R$ ($|A|=a$), and $(T,c)$ a zero-sum-free decomposition of $\phi$ with $K=|T|$ terms. For each $w\in T$, let $I_w=\{i\in A:e_i\in\pi_A(A_w)\}$, $s_w=|I_w|$, $S=\sum_{w\in T}s_w\ge ag$, and $\Delta_w=\pi_w^A-\max(s_w-1,0)\ge0$ (block-$A$ junk excess). Put $p_0=\frac{ag}{2K}-1$ and $N_{\mathrm{junk}}=|\{w\in T:\Delta_w>\max(p_0/8,0)\}|$.
(a) If $p_0\ge1$, there exist $B'\subseteq A$ of size $p\ge p_0$ and $u\in T$ with $\pi_{B'}(V_u)=\mathbb F_2^{B'}$ such that at every $x\in T$ with $\delta(u,x)\le p/2$, with $N_{\mathrm{loc}}=N_{\mathrm{junk}}+\lfloor 8S/a\rfloor$, $\rho_K=\lceil\sqrt{2\log_2(16K)}\rceil+1$, $s_{\mathrm{loc}}=4(N_{\mathrm{loc}}+1)2^{\rho_K-1}$, and $H_{\mathrm{loc}}=\lfloor 8+2\log_2K+12\sqrt{s_{\mathrm{loc}}\log_2(2s_{\mathrm{loc}})}\rfloor+1$, every integer $\rho\ge0$ with $\rho+H_{\mathrm{loc}}\le\frac p4-\log_2(4K^2)$ admits $v\in T$ with $\rho<\delta(x,v)\le\rho+H_{\mathrm{loc}}$.
(b) For any integer $k\ge1$ with $k H_{\mathrm{loc}}(2+h_k)+H_{\mathrm{loc}}+\log_2(4K^2)+6\le p/4$, some block-$A$ Hermitian Pauli fixes $u$ and at least $\frac{25}{57}k$ further terms of $T$.
(c) There is an absolute constant $C>0$ such that: (1) if $\delta\in(0,1]$ and every $a\in[\lceil m/2\rceil,m]$ has an optimal decomposition of $W_a\otimes W_m$ with $N_{\mathrm{junk}}\le|T|^{1-\delta}$, then $\gamma(m,m)\ge m^{\min(16/13,\,6/(5-\delta))}2^{-C\sqrt{\log_2(2m)}}$; (2) if the same holds for $W_a\otimes W_m\otimes W_m$, then $\chi(W_m^{\otimes3})\ge m^{\min(84/65,\,32/(25-5\delta))}2^{-C\sqrt{\log_2(2m)}}$ (and $m^{220/169-o(1)}$ if layer 2 also obeys $\delta\ge1/8$); (3) contrapositively, if $\gamma(m,m)\le m^{6/5+\epsilon}$ (resp. $\chi(W_m^{\otimes3})\le m^{32/25+\epsilon}$), then at some $a\in[\lceil m/2\rceil,m]$ every optimal decomposition of $W_a\otimes W_m$ (resp. $W_a\otimes W_m\otimes W_m$) has at least $m^{6/5-4\epsilon}2^{-C\sqrt{\log_2(2m)}}$ (resp. $m^{32/25-4\epsilon}2^{-C\sqrt{\log_2(2m)}}$) terms with $\Delta_w>\frac{ag}{16|T|}-1$.

## Description

Exploits Local Lemma Q ([[S37744]]) in a light-slice full frame to isolate the exact structural obstruction keeping layer 2 at $m^{6/5}$ and layer 3 at $m^{32/25}$. Picking $A_{\mathrm{light}}\subseteq A$ of $\lceil a/2\rceil$ slices of smallest multiplicity ($d_i<2S/a$) and $B'\subseteq I_u\cap A_{\mathrm{light}}$ of size $p\ge p_0$, every $x$ with $\delta(u,x)\le p/2$ has an information set $B'_x\subseteq B'\subseteq A_{\mathrm{light}}$ of size $p_x\ge p/2$; in $x$'s full frame ([[S37300]]), every term $w$ satisfies $\mathrm{codim}(A_{gw})\ge p_x-|B'_x\cap I_w|-\Delta_w$. Thus all terms outside $T_{\mathrm{junk}}$ (large $\Delta_w$) and $T_{\mathrm{ov}}(x)$ ($|B'_x\cap I_w|>p_x/4$, count $<8S/a$ by Markov) have support codimension $\ge p/4$! Split-far Local Lemma Q kills $f$ on $Y_{B'_x}\setminus Z$ ($|Z|/2^{N_q}\le K 2^{-p/4}$) with local threshold $\sqrt{N_{\mathrm{junk}}+8S/a}\cdot K^{o(1)}$, and Donoho–Stark on $\mathbb F_2^{N_q}$ extends $f\equiv0$ everywhere. Balancing local closure against Theorem CC ([[S37384]]) eliminates $S$ and yields $m^{16/13-o(1)}$ at layer 2 (and $m^{84/65-o(1)}$ / $m^{220/169-o(1)}$ at layer 3) under bounded junk excess — a property satisfied with $N_{\mathrm{junk}}=0$ by every known $W$-product construction (pairs, spread, box, padded squares, junk-code identities). NORM-BASED via [[S2303]](2) and [[S37744]].

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.6 (Theorem 1.9).

## History

- 2026-11-25 created in round 62 by line 01.
