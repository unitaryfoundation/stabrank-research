---
id: S1302
aliases: [S1302]
kind: proposition
title: T-state depth versus layer depth - layers give T-depth at most twice their depth; a T decomposition gives the mod-8 layer classes in a 4M+4 span with varpi-depth at most d/2 + 6
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0101, S0221, S1300, S1301]
assumes: []
concludes: []
related: [S0302, S0303, S0620, S0726]
proofs: [attacks/round29-depth/35-tstate-depth.md]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, Dicke, transfer]
lean:
statement_sha: 32e4eb2d41785bc6
---

## Statement

(i) If $V_k$ are stabilizer spans with $\mathbf 1_{\Lambda_k}\in V_k$ and $e^{\min}(V_k,\mathbf 1_{\Lambda_k})\le e$ for all $k$, then $V=\sum_kV_k$ satisfies $e^{\min}_\pi(V,t_n)\le2e$. (ii) Let $L_j=\sum_{k\equiv j\ (\mathrm{mod}\ 8)}\mathbf 1_{\Lambda_k}$ and $p_c=(|0\rangle+i^c|1\rangle)^{\otimes n}$. Then
$$L_j=\tfrac18\Big(\sum_{b\in\{1,3,5,7\}}\omega^{-bj}(S^{(b-1)/2})^{\otimes n}t_n+\sum_{c=0}^3\omega^{-2cj}p_c\Big),$$
so if $t_n\in V\otimes K$ with $e^{\min}_\pi(V,t_n)=d$, the span $V'=\sum_{a=0}^3S^{\otimes a}V+\langle p_0,\dots,p_3\rangle$ has $\dim V'\le4\dim V+4$ and $e^{\min}(V',L_j)\le\lfloor d/2\rfloor+6$ for every $j$. For $n\le7$, $L_j=\mathbf 1_{\Lambda_j}$.

## Description

The exact form of the relation between the $\pi$-adic depth of $T^{\otimes n}$ (S1300) and the $\varpi$-adic depth of the Dicke layers. (i) is the depth version of the trivial direction of [[S0221]] ($t_n=\sum_k\omega^k\mathbf 1_{\Lambda_k}$, $\omega^k$ units; use lattice-maximal bases and [[S0101]]). (ii) is the Z-type symmetrisation over the mod-8 weight classes: $(S^{(b-1)/2})^{\otimes n}t_n=\sum_x\omega^{b|x|}e_x$ for odd $b$ (diagonal Cliffords, no Galois action needed) and the even-$b$ characters are the product states $p_c$; character orthogonality on $\mathbb Z/8$ isolates $L_j$ at the price $v_\pi(1/8)=-12$. $L_j$ is $\mathbb Q(i)$-rational, so its $\pi$-order modulo $L_S(V')\otimes\mathcal O$ is twice its $\varpi$-order. The converse is lossy in rank (factor 4) and depth (additive 6), and for $n\ge8$ produces class sums, not single layers: depth flows cleanly from layers to $T$, not back, which is why the exchange route must run on layers (via [[S0302]]/[[S0303]]) rather than on $T$ directly (S1307).

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Proposition 1.3.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1302): (i) via $L_S(V_k)\subseteq L_S(V)$ and $\varpi^e=\pi^{2e}\cdot$unit; (ii) the characters $\omega^{b|x|}$, $b\in\mathbb Z/8$, are $(S^{(b-1)/2})^{\otimes n}t_n$ ($b$ odd) and $p_{b/2}$ ($b$ even), orthogonality gives the formula, $\dim V'\le4M+4$, $\pi^{d+12}L_j\in L_S(V')\otimes\mathcal O$ and the $\pi$-order of the integral $\mathbb Q(i)$-rational $L_j$ is twice its $\varpi$-order, so $+6=v_\varpi(8)$. Status set to refereed.
