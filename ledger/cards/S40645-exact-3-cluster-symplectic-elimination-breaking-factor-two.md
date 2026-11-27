---
id: S40645
aliases: [S40645]
kind: theorem
title: Exact 3-cluster symplectic elimination identity breaking the Sinha-Lovitz factor-2 barrier to 4^(1/3) = 2^(2/3) per state
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S4270, S4271, S40644]
assumes: []
concludes: []
related: [S39481, S39690, S39692, S4391, S4394, S40646]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: []
superseded_by: S40760
tags: [block-elimination, multi-cluster, symplectic, extent, sinha-lovitz, NORM-BASED, round62]
lean:
statement_sha: 7b60c58ac2e6276b
---

## Statement

Let $\mathcal C_1,\mathcal C_2,\mathcal C_3$ be three stabilizer codes on $n$ qubits with signed Pauli stabilizer groups $H_1,H_2,H_3$ ($|H_j|=2^n/D_j$, $-I\notin H_j$), and let $a_{ij}=\dim_{\mathbb F_2}(\overline{H_i}\cap\overline{H_j})$ be their phase-free pairwise intersection dimensions. Put $V_0=\{(g_1,g_2)\in H_1\times H_2:g_1g_2\in\pm H_3\}$, $V_1=\{(g_1,g_2)\in V_0:[g_1,g_2]=0\}$, and for $x=(g_1,g_2)\in V_1$ let $h_3(x)\in H_3$ and $Q(x)\in\mathbb F_2$ satisfy $g_1g_2=(-1)^{Q(x)}h_3(x)$. Let $\pi_1(x)=g_1$, $\pi_2(x)=g_2$, $\pi_3(x)=h_3(x)$, $K_j=\pi_j(V_1)\le H_j$, $\widetilde{\mathcal C}_j=\mathcal C(K_j)$ of dimension $\widetilde D_j=2^{n-\dim K_j}$, $T_j=\mathbb E_{x\in V_1}[(-1)^{Q(x)}\pi_j(x)]$ ($j=1,2,3$), $S_-=\{x\in V_1:Q(x)=1\}$, and $\mu_1=|S_-|/|V_1|$. Then:

1. $(g_1,g_2)\mapsto\langle\overline{g_1},\overline{g_2}\rangle_s$ is $\mathbb F_2$-linear on $V_0$ (so $[V_0:V_1]\le2$), $\pi_1,\pi_2,\pi_3$ are homomorphisms on $V_1$, $Q$ is a quadratic form on $V_1$ with alternating polar form $B_Q((g_1,g_2),(g'_1,g'_2))=\langle\overline{g'_1},\overline{g_2}\rangle_s$ satisfying $\ker(\pi_j|_{V_1})\subseteq\mathrm{rad}(B_Q)$, and with $2r=\mathrm{rank}(B_Q)$,
   $$\widetilde D_j\le2D_1D_2D_3\,2^{a_{kl}}\quad(\{j,k,l\}=\{1,2,3\}),\qquad 2r\ge n-2\log_2(D_1D_2D_3)-\min_j\log_2 D_j-(a_{12}+a_{13}+a_{23})-2.$$
2. Whenever $\mu_1>0$ (automatic for $r\ge1$, where $\mu_1\ge\frac{1-2^{-r}}2$), every $Q_{g_1(x)}Q_{g_2(x)}$ ($x\in S_-$) is either $0$ or a codimension-$2$ stabilizer code projector annihilating $\mathcal C_1+\mathcal C_2+\mathcal C_3$, and
   $$4\,\mathbb E_{x\in S_-}Q_{g_1(x)}Q_{g_2(x)}\ =\ I-\frac1{2\mu_1}\sum_{j=1}^3P_{\widetilde{\mathcal C}_j}+\frac1{2\mu_1}\sum_{j=1}^3T_j.$$
3. For $r\ge1$ and $\varepsilon_r=\frac{3\cdot2^{-r}}{1-2^{-r}}$, if a $t$-term stabilizer decomposition of $|v\rangle$ has $q_1+q_2+q_3$ distinct summands distributed among $\mathcal C_1,\mathcal C_2,\mathcal C_3$ and every vector with $\le t-(q_1+q_2+q_3)$ summands obeys $\Lambda_S(|w\rangle)^2\le b\||w\rangle\|^2$, then for every $\eta>0$,
   $$\Lambda_S(|v\rangle)^2\le\Big[4(1+\varepsilon_r)(1+\eta)\,b+\Big(\frac{(1+\varepsilon_r)(1+\eta)}{1-2^{-r}}+\frac{3(1+1/\eta)}{(1-2^{-r})^2}\Big)\sum_{j=1}^3\widetilde D_j\Big]\||v\rangle\|^2,$$
   and analogously for $\Lambda_{\mathrm{fs}}(|v\rangle)^2$ when each $\mathcal C_j$ contains a full-support phase.
4. For any three stabilizer states in general position ($D_j=1$, $a_{ij}=0$, e.g. $|+^n\rangle,|0^n\rangle,|+i\rangle^{\otimes n}$ for $n\ge8$, or $|+^n\rangle,|0^n\rangle,|\psi_A\rangle$ for even $n\ge8$ and invertible symmetric zero-diagonal $A$), $\widetilde D_j\le2$ and $r\ge\lfloor(n-1)/2\rfloor$, eliminating all three states at branching factor $4+O(2^{-r/2})$ — i.e. $4^{1/3}+o(1)=2^{2/3}+o(1)\approx1.587<2$ per state (and $16+O(2^{-r/2})$ vs $4^3=64$ in $\Lambda_{\mathrm{fs}}$).

## Description

NORM-BASED. Proves that multi-cluster code-valued identities genuinely break the single-step factor-2 barriers [[S39481]], [[S39690]], [[S39692]] (and Line 03's Z-type extension), achieving the sharp symplectic floor $2^{\lceil3/2\rceil}=4$ of [[S40646]] at $m=3$ ($4^{1/3}=2^{2/3}$ per cluster instead of $2$). The algebraic miracle unique to $d=2$ ($2^d-1=2d-1=3$) is that all three non-identity Paulis in $Q_{g_1}Q_{g_2}=\frac14(I-g_1-g_2-h_3)$ land in the three abelian groups $H_1,H_2,H_3$, $[g_1,g_2]=0$ is linear on $V_0$, the sign mismatch $g_1g_2=(-1)^Qh_3$ is a quadratic form $Q$ on $V_1$, and the resulting quadratic-phase Pauli error operators $T_j$ satisfy $\|T_j\|_{\mathrm{op}}\le2^{-r}$ and $\Lambda_S(T_j|v\rangle)\le\sqrt{\widetilde D_j}\||v\rangle\|$ by [[S40644]].

Limits: for codes of dimension $D>1$, $\widetilde D_j$ scales as $D^3$, so plugging $\widetilde D_j\approx(2t)^{6r}$ against $4^{t/(3r)}$ into the clustering DP [[S4391]] yields exponent product $6\cdot\frac23=4>2$; together with [[S40646]], multi-cluster code-valued elimination still cannot move the universal exponent $\gamma=\frac12$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.5 (Theorem 6).

## History

- 2026-11-25 created in round 62 by line 07.
