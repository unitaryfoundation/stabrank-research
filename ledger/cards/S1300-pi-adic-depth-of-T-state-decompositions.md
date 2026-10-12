---
id: S1300
aliases: [S1300]
kind: definition
title: pi-adic depth d_pi and e_min_pi of decompositions of the unnormalised T state t_n over Z[zeta_8]
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0101]
assumes: []
concludes: []
related: [S0002, S0221, S0157]
proofs: []
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [definition, exact, 2-adic, T-state, exchange]
lean:
statement_sha: 71c991fd934f6077
---

## Statement

Let $\omega=e^{i\pi/4}$, $K=\mathbb Q(\omega)$, $\pi=1-\omega$, $v_\pi$ the $\pi$-adic valuation with $v_\pi(\pi)=1$ (so $v_\pi(2)=4$, $v_\pi|_{\mathbb Q(i)}=2v_\varpi$, and $v_\pi(x)=v_2(N_{K/\mathbb Q}(x))$). Let $t_n=\sum_{x\in\mathbb F_2^n}\omega^{|x|}e_x$ ($=2^{n/2}T^{\otimes n}$). Stabilizer states are unnormalised, $s=\tau\mathbf 1_A$ with $\tau$ a $\mu_4$-valued Clifford phase, as in [[S0100]]. For a linearly independent set $B$ of stabilizer states with $t_n=\sum_{s\in B}c_ss$ ($c_s\in K$) put $d_\pi(B)=\max(0,-\min_sv_\pi(c_s))$. For a stabilizer-spanned $\mathbb Q(i)$-space $V$ with $t_n\in V\otimes_{\mathbb Q(i)}K$ put $e^{\min}_\pi(V,t_n)=\min_Bd_\pi(B)$ over stabilizer bases $B$ of $V$, and $e^{\min}_\pi(t_n)=\min\{e^{\min}_\pi(V,t_n):\dim V=\chi(T^{\otimes n})\}$. Write $t_n=t^+_n+\omega t^-_n$ with $t^+_n=\sum_{|x|\ \mathrm{even}}i^{|x|/2}e_x$ (unnormalised $\mathrm{cat}_n$) and $t^-_n=\sum_{|x|\ \mathrm{odd}}i^{(|x|-1)/2}e_x$, both in $\mathbb Z[i]^{2^n}$.

## Description

The $T$-state analogue of the exchange-minimal depth of [[S0100]]. Stabilizer spans are defined over $\mathbb Q(i)$, the target over $\mathbb Q(\zeta_8)$, where $2$ is totally ramified; the valuation is normalised by the uniformiser $\pi$ above $2$, so that $\varpi=1+i$ has valuation $2$ and depths of $\mathbb Q(i)$-rational targets (layers, cat states) are twice their $\varpi$-depths. The unnormalised $t_n$ is the only sensible scale (normalising shifts every depth by $2n$). Representatives of a ray with entries in $\{0\}\cup\mathcal O^\times$ differ by units, so $d_\pi$ is well defined. By the $\mathcal O_{(\pi)}$-version of [[S0101]] (S1301(c)), $e^{\min}_\pi(V,t_n)=\min\{d:\pi^dt_n\in L_S(V)\otimes\mathcal O_{(\pi)}\}$.

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Section 0, Definition 0.1.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 checked by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1300): $N(1-\omega)=\Phi_8(1)=2$, $v_\pi(2)=4$, $v_\pi(1+i)=2$, $v_\pi|_{\mathbb Q(i)}=2v_\varpi$; consistent with S0100 (same states, same min over bases and over rank-attaining spans; every optimal decomposition is a stabilizer basis of a $\mathbb Q(i)$-span $V$ with $t_n\in V\otimes K$). Well-formed; a definition, so status stays stated.
