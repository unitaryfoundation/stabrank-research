---
id: S38296
aliases: [S38296]
kind: theorem
title: summed descent over l added W blocks - chi(Psi tensor W_m^(x)l) >= 2 chi(Psi) whenever chi(Psi) <= (l m^2)^(2/3) 2^(-C sqrt(log(m l))); hence chi(W_m^(x)J) >= (J m^2)^(2/3 - o(1)) for 3 log2 m < J <= m^3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S37700, S36660]
assumes: []
concludes: []
related: [S38297, S38298, S38299, S38294, S37701, S38190]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, product-descent, cross-height, NORM-BASED]
lean:
statement_sha: c1518ad748e6943d
---

## Statement

Let $\Lambda$ be the function of [[S36660]] and $D_m(N)=2(\Lambda(N)+\log_2(2m)+1)(2+\ln(2m))+2$. Let $\Psi\ne0$, $m\ge16$, $\ell\ge1$, $g=\chi(\Psi)$ and $K=\chi(\Psi\otimes W_m^{\otimes\ell})$. If $K<2g$ then $K\ge g+\ell\,m^2/(32D_m(K))$. Consequently there is an absolute constant $C$ such that $\chi(\Psi\otimes W_m^{\otimes\ell})\ge2\chi(\Psi)$ whenever $\chi(\Psi)\le(\ell m^2)^{2/3}2^{-C\sqrt{\log_2(2m\ell)}}$, and for $1+3\log_2m\le J\le m^3$,
$$\chi(W_m^{\otimes J})\ \ge\ (Jm^2)^{2/3}\,2^{-C\sqrt{\log_2(2mJ)}}.$$

## Description

Proof. $g_i=\chi(\Psi\otimes W_m^{\otimes i})$ is nondecreasing; if $K<2g$ every ratio $g_{i+1}/g_i$ is $<2$. The proof of Theorem D ([[S37700]], file `attacks/round57-layer-three/02-increment-law.md` §1.1) telescopes to $g_{i+1}\ge\lfloor m/4\rfloor(k_i+1)+\chi(\Psi\otimes W_m^{\otimes i}\otimes W_c)\ge g_i+\lfloor m/4\rfloor(k_i+1)$ ($c=m-2\lfloor m/4\rfloor$; the card's statement drops the second term), and its asymptotics give $k_i+1\ge\pi_i/D_m(g_{i+1})$ with $\pi_i=\frac{mg_i}{2g_{i+1}}-1>\frac m4-1$. Since $D_m$ increases, each step adds $\ge\lfloor\frac m4\rfloor(\frac m4-1)/D_m(K)\ge m^2/(32D_m(K))$. The formula of [[S36660]] gives $\Lambda(N)\le N^{1/2}2^{C_1\sqrt{\log_2 2N}}$, which yields the threshold. The tower bound: chain $r_{1+i\ell}\ge\min\{2^i\lceil m/2\rceil,(\ell m^2)^{2/3}2^{-C\sqrt{\cdot}}\}$ with $\ell=\lfloor\frac{J-1}{3\log_2m}\rfloor$, start [[S0030]].

Meaning. At $\ell=1$ this is the known growth below $m^{4/3-o(1)}$; the gains of consecutive steps add, so $\ell$ added blocks double the rank up to $(\ell m^2)^{2/3}$. It proves the multi-step target [[S38297]] and the polynomial-gain law [[S38299]] below $m^{4/3+2\theta/3-o(1)}$ ($\ell=m^\theta$), shrinking their open window to $[m^{4/3+2\theta/3-o(1)},m^{2+\epsilon})$, $\theta<\frac\epsilon2$; it cannot close it (quadratic barrier in the qubit count; [[S38294]] is a profile satisfying it that stagnates). As a Dicke bound through the cut it gives only $(n^2/J)^{2/3}$, below [[S37701]]. NORM-BASED through [[S37700]].

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.6 (Theorem 1.6, Corollary 1.6a).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
