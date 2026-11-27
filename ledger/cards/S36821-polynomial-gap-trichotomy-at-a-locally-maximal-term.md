---
id: S36821
aliases: [S36821]
kind: theorem
title: polynomial gap trichotomy - in S36473 the loss (p-1)/3^k can be replaced by (p-1)/(k(k+1)); if k(k+1)(Lambda(K)+log2 k) < p-1, a block-directed Pauli fixes k+1 terms or the top term is padded by fewer than k terms sharing one; rate (p/K^(1/2+o(1)))^(1/2)/2 unless padded
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36473, S36820, S35820, S36660, S35821, S36474]
assumes: []
concludes: []
related: [S36475, S36476, S36661, S36822, S36823, S36371, S36331, S36091]
proofs: [attacks/round55-beyond-linear/11-polynomial-gap.md]
referees: [attacks/round55-beyond-linear/13-referee-11.md]
superseded_by:
tags: [W-state, product, alignment, G1, gap, move, rate, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 998327633c1963db
---

## Statement

Use the setting and notation of S36473 ($T$, $c_u$, $B$, $t$, $d$, $p\ge6$, $I_B$, $Y$, $R=\{u_1,\dots,u_N\}$ with $\sigma_{u_1}\le\dots\le\sigma_{u_N}$, $\Sigma_r$, $F_u$, $\psi_u$, $g_u$, $\iota_u=\dim I_u$, $\sigma_u$). Write $\sigma_j=\sigma_{u_j}$, $\sigma_0=0$, $f_r=c_t+\sum_{j\le r}c_{u_j}g_{u_j}$ (a function on $A_t$), $W_{ab}=\{x\in A_t:x_a=x_b=1\}$ for $a\ne b\in I_B$, $K=|T|$, $H_k=\frac{p-1}{k(k+1)}$, and let $\Lambda$ be as in S36660. (a) For every integer $k\ge1$, one of the following holds. (A) Some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t,u_1,\dots,u_k$. (B) For some $2\le r\le k-1$ with $2\Sigma_r\le p-2$, $c_tt+\sum_{j\le r}c_{u_j}u_j$ vanishes on $A_t$, and some Hermitian Pauli whose $X$-part has two ones in $B$ fixes $t,u_1,\dots,u_r$. (C') For some $0\le r\le k-1$ with $2\Sigma_r\le p-2$ and $\sigma_{r+1}-\sigma_r\ge H_k$, and some $a\ne b\in I_B$, with $W=W_{ab}$, all of the following hold: $f_r$ does not vanish identically on $W$; $f_r|_W$ is a sum of $r+1$ functions, each invariant under translation by a subspace of $V_W$ of codimension $\le\sigma_r$; $f_r+\sum_{j>r}c_{u_j}g_{u_j}=0$ on $W$; and $\dim\{v:\psi_{u_j}(x+v)=\psi_{u_j}(x)\ \forall x\in F_{u_j}\cap W\}\le\dim W-\sigma_r-H_k+4$ for every $j>r$ with $F_{u_j}\cap W\ne\emptyset$. (b) If $p-1>k(k+1)(\Lambda(K)+\log_2k)$, then (A) or (B) holds.

## Description

Removes the exponential loss of the gap trichotomy S36473. There, the aligned prefix sum $f_r$ was restricted to a coset of its invariance space, which costs $2\Sigma_r$ in invariance and forces multiplicative gaps $\sigma_{r+1}\ge2\Sigma_r+G$ (factor 3 per level). Here $f_r$ is kept whole on a face and treated as a Fourier-sparse function (S36820), so an additive gap $\sigma_{r+1}-\sigma_r\ge H_k$ suffices. If every additive gap below $k_0=\min\{r:2\Sigma_r\ge p-1\}$ were $<H_k$, then $2\Sigma_{k_0}<H_kk(k+1)=p-1$. At the gap, $f_r$ either vanishes on all faces, which means padding (B) because every coset of $\bigcap_{j\le r}I_{u_j}$ meets $Y$, or (C') holds. (a) is purely combinatorial. (b) is NORM-BASED: S36820 on the face, with $\tau=\sigma_r$ and $G=\sigma_{r+1}-\sigma_r-4$.

Corollary: with $k^*$ the largest $k$ allowed by (b), $k^*+2\ge\sqrt{(p-1)/(\Lambda(K)+\log_2p)}$. In a decomposition of $W_a\otimes W_b$ a top term therefore gives a move of rate $\frac{k^*+1}2\approx\frac12(p/K^{1/2+o(1)})^{1/2}$ (S35821), or it is padded by $r\in[3,k^*-1]$ terms sharing a block Pauli (S36474). (b) strictly strengthens S36660(b): its hypothesis $\lfloor(p-1)/3^k\rfloor>\Lambda(K)$ implies that of (b). Tests: staircase, bent padding, 4-term padding and layer-1 giant web, all consistent. The remaining polynomial loss $k^2$ comes from the sum $\Sigma_k$ in the cokernel bound S36091. It feeds S36823, which shows that polynomial NP implies S1125.

## Evidence

`attacks/round55-beyond-linear/11-polynomial-gap.md`, Sections 1.1 (diagnosis), 1.3 (Theorem P, Corollary P1, comparison), 1.6 (tests).

## History

- 2026-11-22 created in round 55 by line 11.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
