---
id: S40600
aliases: [S40600]
kind: theorem
title: junk-aware local closure and tight-regime dichotomy (corrects S40408) - bounded junk excess beats 6/5 up to 16/13 and 32/25 up to 84/65; staying below 16/13 or 84/65 forces Omega(m^6 / gamma^4) resp. Omega(m^4 gamma^2 / chi^4) high-junk-excess terms (NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S2303, S35820, S35821, S36660, S36780, S37300, S37384, S37385, S37571, S37700, S37744, S37880]
assumes: []
concludes: []
related: [S37820, S40408, S40410, S40601]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md, attacks/round62-dicke-beyond-32-25/06-referee-01.md]
referees: []
superseded_by:
tags: [W-state, product, local-uncertainty, junk-excess, second-layer, third-layer, NORM-BASED]
lean:
statement_sha: 7a4b36430edd8564
---

## Statement

Let $\phi=W_a\otimes\Phi$ ($a\ge4$, $\Phi\ne0$, $g=\chi(\Phi)$) on disjoint blocks $A,R$ ($|A|=a$), and $(T,c)$ a zero-sum-free decomposition of $\phi$ with $K=|T|$ terms. For each $w\in T$, let $I_w=\{i\in A:e_i\in\pi_A(A_w)\}$, $s_w=|I_w|$, $S=\sum_{w\in T}s_w\ge ag$, and $\Delta_w=\pi_w^A-\max(s_w-1,0)\ge0$ (block-$A$ junk excess). Put $p_0=\frac{ag}{2K}-1$ and $N_{\mathrm{junk}}=|\{w\in T:\Delta_w>\max(p_0/8,0)\}|$.
(a) If $p_0\ge1$, there exist $B'\subseteq A$ of size $p\ge p_0$ and $u\in T$ with $\pi_{B'}(V_u)=\mathbb F_2^{B'}$ such that at every $x\in T$ with $\delta(u,x)\le p/2$, with $N_{\mathrm{loc}}=N_{\mathrm{junk}}+\lfloor 8S/a\rfloor$, $\rho_K=\lceil\sqrt{2\log_2(16K)}\rceil+1$, $s_{\mathrm{loc}}=4(N_{\mathrm{loc}}+1)2^{\rho_K-1}$, and $H_{\mathrm{loc}}=\lfloor 8+2\log_2K+12\sqrt{s_{\mathrm{loc}}\log_2(2s_{\mathrm{loc}})}\rfloor+1$, every integer $\rho\ge0$ with $\rho+H_{\mathrm{loc}}\le\frac p4-\log_2(4K^2)$ admits $v\in T$ with $\rho<\delta(x,v)\le\rho+H_{\mathrm{loc}}$.
(b) Assuming $p_0\ge1$ with $B',p,u$ from (a), for any integer $k\ge1$ with $k H_{\mathrm{loc}}(2+h_k)+H_{\mathrm{loc}}+\log_2(4K^2)+6\le p/4$, some Hermitian Pauli operator whose $X$-part has at least two ones in $A$ fixes $u$ and at least $\frac{25}{57}k$ further terms of $T$.
(c) There exist absolute constants $C_0,C>0$ such that for every integer $m\ge1$:
(1) if $\delta\in(0,1]$ and every $a\in[\lceil m/2\rceil,m]$ has an optimal decomposition $T$ of $W_a\otimes W_m$ with $N_{\mathrm{junk}}\le|T|^{1-\delta}$, then $\gamma(m,m)\ge m^{\min(16/13,\,6/(5-\delta))}2^{-C\sqrt{\log_2(2m)}}$;
(2) if $\delta\in(0,1]$ and every $a\in[\lceil m/2\rceil,m]$ has an optimal decomposition $T$ of $W_a\otimes W_m\otimes W_m$ with $N_{\mathrm{junk}}\le|T|^{1-\delta}$, then $\chi(W_m^{\otimes3})\ge m^{\min(84/65,\,32/(25-5\delta))}2^{-C\sqrt{\log_2(2m)}}$ (and if both $W_a\otimes W_m$ and $W_a\otimes W_m\otimes W_m$ satisfy this condition for all $a\in[\lceil m/2\rceil,m]$ with $\delta\ge1/8$, then $\chi(W_m^{\otimes3})\ge m^{220/169}2^{-C\sqrt{\log_2(2m)}}$);
(3) *(contrapositive pinning)* if $\gamma(m,m)\le m^{16/13}2^{-C_0\sqrt{\log_2(2m)}}$, then at some $a\in[\lceil m/2\rceil,m]$ every optimal decomposition $T$ of $W_a\otimes W_m$ has at least $\frac{m^6}{\gamma(m,m)^4}2^{-C\sqrt{\log_2(2m)}}$ (in particular $\ge1$) terms with $\Delta_w>\frac{a\lceil m/2\rceil}{16|T|}-\frac18$; hence for every $\epsilon\in[0,\frac{2}{65})$ there is $m_1(\epsilon)$ such that $m\ge m_1(\epsilon)$ and $\gamma(m,m)\le m^{6/5+\epsilon}$ force at least $m^{6/5-4\epsilon}2^{-C\sqrt{\log_2(2m)}}$ such terms at some $a\in[\lceil m/2\rceil,m]$. Likewise, if $\chi(W_m^{\otimes3})\le m^{84/65}2^{-C_0\sqrt{\log_2(2m)}}$, then at some $a\in[\lceil m/2\rceil,m]$ every optimal decomposition $T$ of $W_a\otimes W_m\otimes W_m$ has at least $\frac{m^4\gamma(m,m)^2}{\chi(W_m^{\otimes3})^4}2^{-C\sqrt{\log_2(2m)}}$ (in particular $\ge1$) terms with $\Delta_w>\frac{a\gamma(m,m)}{16|T|}-\frac18$; hence for every $\epsilon\in[0,\frac{4}{325})$ there is $m_2(\epsilon)$ such that $m\ge m_2(\epsilon)$ and $\chi(W_m^{\otimes3})\le m^{32/25+\epsilon}$ force at least $m^{32/25-4\epsilon}2^{-C\sqrt{\log_2(2m)}}$ such terms at some $a\in[\lceil m/2\rceil,m]$.

## Description

Corrected replacement for [[S40408]]. Parts (a), (b), (c.1), (c.2) of [[S40408]] are valid; part (c.3) of [[S40408]] omitted the upper cap $\gamma(m,m)\le m^{16/13}2^{-C_0\sqrt{\log_2(2m)}}$ (i.e. $\epsilon<\frac{2}{65}$ and $m\ge m_1(\epsilon)$ at layer 2, resp. $\chi(W_m^{\otimes3})\le m^{84/65}2^{-C_0\sqrt{\log_2(2m)}}$ / $\epsilon<\frac{4}{325}$ at layer 3), without which (c.3) is unproved (and fails if the true rank lies above $m^{16/13}$ or at small $m$ where $N_{\mathrm{junk}}=0$). Also makes $p_0\ge1$ explicit in (b), states the exact $X$-weight Pauli conclusion in (b), clarifies that both layer 2 and layer 3 must obey $\delta\ge1/8$ for the $220/169$ exponent in (c.2), sharpens the pinning threshold to $p_0/8=\frac{ag}{16|T|}-\frac18$, and fixes two minor proof slips in `01-signfree-directional-closure.md` §1.6 (the threshold for $(m^2g^{2/3})^{6/13}\le(mg)^{2/3}$ is $g\ge m^{5/7}$ rather than $m^{3/5}$, bypassed cleanly by $(m^2g)^{2/(5-\delta)}\le(mg)^{2/(3-\delta)}$ for $g\ge m^{1/2}$; and Move 2's $k=1$ trigger from (b) is $4H_{\mathrm{loc},i}+\log_2(4K_i^2)+6\le p_{0,i}/4$, implied by $5H_{\mathrm{loc},i}\le p_{0,i}/4$). NORM-BASED via [[S2303]](2) and [[S37744]].

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.6 (Theorem 1.9); referee audit and repaired proof of (c.3) in `attacks/round62-dicke-beyond-32-25/06-referee-01.md`.

## History

- 2026-11-25 created in round 62 by referee 06 as corrected replacement for S40408.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
