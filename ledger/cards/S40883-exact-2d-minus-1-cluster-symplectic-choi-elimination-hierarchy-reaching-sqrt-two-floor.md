---
id: S40883
aliases: [S40883]
kind: theorem
title: Exact (2d - 1)-cluster symplectic-Choi elimination hierarchy reaching branching factor 2^(d/(2d - 1)) -> sqrt(2) per state
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S40644, S40882]
assumes: []
concludes: []
related: [S40760, S40761, S40881, S40884]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [block-elimination, multi-cluster, symplectic, non-abelian, extent, Sinha-Lovitz, NORM-BASED, round62]
lean:
statement_sha: 26712255fc949bf1
---

## Statement

Let $d\ge2$, $m=2d-1$, $L_d=\binom d2$, and let $\mathcal C_1,\dots,\mathcal C_m$ be stabilizer codes on $n$ qubits with signed Pauli groups $H_1,\dots,H_m$ ($-I\notin H_j$). Define
$$V_0:=\Big\{(g_1,\dots,g_d)\in\prod_{i=1}^d H_i:\sum_{i=1}^k\overline{g_i}\in\overline{H_{d+k-1}}\ \forall2\le k\le d\Big\},\qquad V_1:=\Big\{x\in V_0:\Big[\prod_{i=1}^{k-1}g_i,g_k\Big]=0\ \forall2\le k\le d\Big\}.$$

1. $V_1\le V_0$ has index $\le2^{d-1}$, and on $V_1$ unique homomorphisms $h_{d+k-1}:V_1\to H_{d+k-1}$ and quadratic forms $Q_k:V_1\to\mathbb F_2$ ($2\le k\le d$) satisfy $h_{d+k-2}(x)g_k(x)=(-1)^{Q_k(x)}h_{d+k-1}(x)$ ($h_d:=g_1$). Together with $R_{ij}(x):=\langle\overline{g_i(x)},\overline{g_j(x)}\rangle_s$ ($1\le i\le j-2\le d-2$) they form $L_d$ quadratic forms $\mathcal Q=(Q^{(1)},\dots,Q^{(L_d)})$ on $V_1$. Set $S:=\{x\in V_1:R_{ij}(x)=0,\ Q_k(x)=1\}$ and $\mu_S=|S|/|V_1|$. If every nonzero combination $Q_\alpha=\sum_{l=1}^{L_d}\alpha_lQ^{(l)}$ has polar rank $\ge2r_{\min}$ with $r_{\min}\ge L_d+1$ and $\ker(\pi_j|_{V_1})\subseteq\mathrm{rad}(B_{Q_\alpha})$ for all $j\le m,\alpha\in\mathbb F_2^{L_d}$, then $\mu_S\ge2^{-L_d}(1-2^{L_d-r_{\min}})>0$, every $Q_{g_1(x)}\cdots Q_{g_d(x)}$ ($x\in S$) is $0$ or a codimension-$d$ stabilizer code projector annihilating $\mathcal C_1+\dots+\mathcal C_m$, and
   $$2^d\,\mathbb E_{x\in S}\big[Q_{g_1(x)}\cdots Q_{g_d(x)}\big]\ =\ I-\frac1{2^{L_d}\mu_S}\sum_{j=1}^m P_{\widetilde{\mathcal C}_j}+\mathcal E,$$
   where $\|\mathcal E\|_{\mathrm{op}}\le\varepsilon:=\frac{2^{d+L_d}2^{-r_{\min}/2}}{1-2^{L_d-r_{\min}}}$ and $\Lambda_S(\mathcal E|v\rangle)\le\frac{2^{d+L_d}\sqrt{D_{\max}}}{1-2^{L_d-r_{\min}}}\||v\rangle\|$ ($D_{\max}:=\max(\max_{j\le m}\widetilde D_j,\max_{I\text{ non-prefix}}D_{\mathrm{eff}}(I))$). Consequently, if a $t$-term decomposition of $|v\rangle$ has $q_1+\dots+q_m$ distinct summands in $\mathcal C_1,\dots,\mathcal C_m$ and every $(t-\sum q_j)$-term state obeys $\Lambda_S(|w\rangle)^2\le b\||w\rangle\|^2$, then for every $\eta>0$,
   $$\Lambda_S(|v\rangle)^2\le\Big[2^d(1+\varepsilon)(1+\eta)\,b+(1+\varepsilon)(1+\eta)\frac{mD_{\max}}{1-2^{L_d-r_{\min}}}+(1+1/\eta)\frac{4^{d+L_d}D_{\max}}{(1-2^{L_d-r_{\min}})^2}\Big]\||v\rangle\|^2.$$
2. *(Explicit $d=3,m=5$ family beating [[S40760]]'s $4^{1/3}\approx1.587$ to $8^{1/5}\approx1.5157$):* On $n_0=4$ qubits, the five real full-support graph states with zero-diagonal adjacency matrices $B_1=0$, $B_2=\bigl(\begin{smallmatrix}0&0&1&0\\0&0&0&1\\1&0&0&0\\0&1&0&0\end{smallmatrix}\bigr)$, $B_3=\bigl(\begin{smallmatrix}0&1&1&1\\1&0&0&0\\1&0&0&1\\1&0&1&0\end{smallmatrix}\bigr)$, $B_4=\bigl(\begin{smallmatrix}0&0&0&1\\0&0&1&1\\0&1&0&1\\1&1&1&0\end{smallmatrix}\bigr)$, $B_5=\bigl(\begin{smallmatrix}0&1&1&0\\1&0&1&1\\1&1&0&0\\0&1&0&0\end{smallmatrix}\bigr)$ have $t$-fold tensor powers on $n=4t$ qubits ($t\ge4$) obeying $V_1=V_0=\mathbb F_2^{4t}$, $\widetilde D_j=D_{\mathrm{eff}}=1$, and $r_{\min}\ge t$, eliminating all $5$ states at branching factor $8+O(2^{-t/4})$, i.e. $8^{1/5}+o(1)=2^{3/5}+o(1)\approx1.5157$ per state.
3. *(All $d\ge2$ reaching the $\sqrt2$ floor):* For every integer $d\ge2$ and every even $n\ge2(d+3)8^{d-2}$, there exist $2d-1$ stabilizer states on $n$ qubits with $V_1=V_0=\mathbb F_2^n$, $\widetilde D_j=1$, $D_{\mathrm{eff}}(I)\le2^{d+1}$ for every non-prefix $I\subseteq[d]$, and $r_{\min}\ge\lfloor n/(2\cdot8^{d-2})\rfloor-1$, achieving branching factor $2^d+O_d(2^{-c_dn})$ — i.e., $2^{d/(2d-1)}+o_{n\to\infty}(1)\searrow\sqrt2$ per state as $d\to\infty$.

## Description

NORM-BASED. Breaks [[S40760]]'s $4^{1/3}=2^{2/3}$ factor to the complete hierarchy $2^{d/(2d-1)}$ ($d=1:2$, $d=2:1.587$, $d=3:1.516$, $d=4:1.486$, $\dots\searrow\sqrt2$), asymptotically matching the unconditional $\sqrt2$ per-cluster symplectic floor of [[S40761]] and [[S40881]] to zero gap! For $d\ge3$, the $2^d-2d$ non-prefix words in $Q_{g_1}\cdots Q_{g_d}$ sweep non-abelian Pauli subspaces whose antisymmetrized bilinear forms $B_{R_I}$ are automatically nonzero combinations of $\{R_{ij}\}$; [[S40882]] bounds every non-abelian error term in operator norm by $2^{-r_{\min}/2}$ and in stabilizer extent by $\sqrt{D_{\mathrm{eff}}}\|v\|$. Existence for all $d\ge2$ is proved inductively in symplectic coordinates via random invertible alternating $Q_k$ and random symmetric $S_k$ paired with a disjoint-image subspace lemma.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.4 (Theorem 4).

## History

- 2026-11-25 created in round 62 by line 13.
