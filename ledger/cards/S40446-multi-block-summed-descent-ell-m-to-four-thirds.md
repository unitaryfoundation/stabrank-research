---
id: S40446
aliases: [S40446]
kind: theorem
title: multi-block summed descent (NORM-BASED) - chi(Psi tensor W_m^(x)ell) >= g + ell^2 m^2 / (800 D_(ell,m)(K)) when K < 2g, doubling up to (ell m)^(4/3 - o(1)) and refuting S38471
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0373, S35500, S35821, S36660, S40445]
assumes: []
concludes: []
related: [S38296, S38297, S38299, S38471, S40447, S40450]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40523
tags: [W-state, tower, product-descent, cross-height, lower-bound, NORM-BASED]
lean:
statement_sha: 1b00a49e8ef9f9ce
---

## Statement

Let $\Lambda$ be the function of [[S36660]], and for integers $\ell\ge2$ and $m\ge3$ put $D_{\ell,m}(N)=2(\Lambda(N)+\log_2(\ell m+1)+1)(2+\ln(\ell m+1))+2$. Let $\Psi\ne0$ be a vector on a finite qubit set $R$, $g=\chi(\Psi)$, and $K=\chi(\Psi\otimes W_m^{\otimes\ell})$.
(a) If $K<2g$, then
$$K\ \ge\ g+\frac{\ell^2 m^2}{800\,D_{\ell,m}(K)}.$$
(b) Consequently, $\chi(\Psi\otimes W_m^{\otimes\ell})\ge2\chi(\Psi)$ whenever $\chi(\Psi)\le(\ell m)^{4/3}\,2^{-15\sqrt{\log_2(2\ell m)}}$.

## Description

Simultaneous multi-block upgrade of the summed descent [[S38296]], improving the additive increment from $\Omega(\ell m^2/D)$ to $\Omega(\ell^2 m^2/D)$ and the doubling threshold from $(\ell m^2)^{2/3-o(1)}=\ell^{2/3}m^{4/3-o(1)}$ to $(\ell m)^{4/3-o(1)}=\ell^{4/3}m^{4/3-o(1)}$ (a full factor of $\ell^{2/3}$ gain, and holding down to $m=3$ and $\ell=2$). Proof: maintain $r$ active blocks $B_1,\dots,B_r$ of sizes $a_j\ge m_0=\max(3,\lceil m/2\rceil)$ until $r$ drops to $r_{\rm stop}=\max(1,\lceil\ell/2\rceil-1)$. Whenever $K<2g$, multi-block projection reach (via [[S35500]](a) on $\pi_B(A_u)$) forces $\pi_{\max}^B-r>r(m_0 2^{-1/r}-2)>\ell m/100$ and $\pi_{\max}^B\ge r+1$. Multi-block Theorem CC ([[S40445]]) (or a single-term $Q\in\mathrm{Stab}(u)$ when $s=0$) gives a Pauli fixing $s+1>\ell m/(100 D_{\ell,m}(K))$ terms with $|X(Q)\cap B_{j^*}|\ge2$ for some active block $j^*$, and R5 ([[S35821]]) drops $a_{j^*}$ by $2$; whenever $a_{j^*}<m_0$, contract block $j^*$ with $\langle e_1|$ and delete it. Removing $\ge\ell/2$ blocks requires $\ge\ell m/8$ R5 moves, and contracting the final $r_{\rm stop}$ blocks yields $\Psi$ of rank $g$. Consequences: doubles the $\theta$-exponent for TG$''$ ([[S38297]]), shrinking its open window to $[m^{4/3+4\theta/3-o(1)},m^{2+\epsilon})$, and refutes the stagnating profile barrier [[S38471]] once $\theta>\frac34\kappa$. NORM-BASED through [[S40445]] / [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.6 (Lemma 1.7, Theorem 1.8).

## History

- 2026-11-25 created in round 62 by line 02.
