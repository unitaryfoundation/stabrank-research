---
id: S40480
aliases: [S40480]
kind: theorem
title: refutation of free-list compression S4582 and its uniform B-form for both complex and real quadratic phases
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S4451, S4460, S4464]
assumes: []
concludes: []
related: [S4582, S4561, S4564, S40481]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [free-lists, peak-kernel, refutation, counterexample, quadratic-phases, round62]
lean:
statement_sha: 3f0c45c686a84a77
---

## Statement

Let $p_1,\dots,p_m$ be nonconstant $\mathbb Z_4$-quadratic phases on independent blocks $Y_1,\dots,Y_m$, normalised at $x_0$ ($p_i(x_{0,i})=1$), $S\subseteq\{0,1\}^m$, $\phi_t=\prod_{i=1}^m p_i^{t_i}$, $K_S(x)=K_{\mathrm{span}(\phi_t:t\in S)}(x)$ ([[S4460]]), $\mathcal B(S)=\max_x K_S(x)$ ([[S4451]]), and $S_b=\{t'\in\{0,1\}^{m-1}:(t',b)\in S\}$ ($b\in\{0,1\}$), with $K_\emptyset=\mathcal B(\emptyset)=0$. The compression inequality $K_S(x_0)\le K_{S_0\cup S_1}(x_0)+3K_{S_0\cap S_1}(x_0)$ and its uniform form $\mathcal B(S)\le\mathcal B(S_0\cup S_1)+3\mathcal B(S_0\cap S_1)$ are both false, already with $S_0\cap S_1=\emptyset$:
- (a) For $m=2$, $Y_1=Y_2=\mathbb F_2$, $p_1(u)=i^u$, $p_2(v)=i^v$, $x_0=(0,0)$, and $S=\{(0,0),(1,1)\}$, one has $S_0\cap S_1=\emptyset$ and $K_S(0,0)=\mathcal B(S)=\frac83>2=K_{S_0\cup S_1}(0)=\mathcal B(S_0\cup S_1)$. For the $r$-fold tensor power $S^{\otimes r}$ ($s=2^r$), $K_{S^{\otimes r}}(0)=\mathcal B(S^{\otimes r})=(8/3)^r=s^{\log_2(8/3)}$ against $2^r=s$ for its full down-compression.
- (b) For identical rank-$2$ real quadratic phases $p_j(u_j,v_j)=(-1)^{u_jv_j}$ on independent $2$-bit blocks: at $m=2$, $x_0=0$ ($\mathbb Ep_j=\frac12$), $S=\{(0,0),(1,1)\}$ gives $K_S(0)=\frac85>\frac43=K_{S_0\cup S_1}(0)$; and normalised at the minority value $p_j(1,1)=-1$ ($\tilde p_j=-p_j$, $\mathbb E\tilde p_j=-\frac12$, $\kappa(\tilde p_j)=3$), at $m=3$ the pair $S=\{(1,0,0),(0,1,1)\}$ gives $K_S(x_0)=\frac{16}{7}>\frac85=K_{S_0\cup S_1}(x_0)$.
- (c) For $m=4$ with $p_1,p_2,p_3$ identical rank-$2$ real quadratic phases $(-1)^{u_jv_j}$ and $p_4$ any mean-zero real quadratic phase on an independent block, the $5$-element set $S=\{(1,1,1,0)\}\cup(\{000,100,010,001\}\times\{1\})$ has $S_0\cap S_1=\emptyset$ and $\mathcal B(S)=11>10=\mathcal B(S_0\cup S_1)$.

## Description

Refutes the open high-priority question [[S4582]] ("Does $K_S\le K_{S_0\cup S_1}+3K_{S_0\cap S_1}$ hold for every $S\subseteq\{0,1\}^m$?") as well as its location-free strengthening for $\mathcal B(S)=\max_x K_S(x)$, for both $\mathbb Z_4$-phases and real quadratic phases. All counterexamples have $S_0\cap S_1=\emptyset$ and are verified explicitly by hand.

Why it fails: unlike $L(G)=1/\lambda_{\min}(G)$ (which is nonincreasing under dropping a coordinate block by Schur's Hadamard-product inequality, [[S4561]]), the peak kernel $K_S(x_0)=\mathbf 1^T G^{-1}\mathbf 1$ can strictly increase when an independent coordinate is added without collisions ($S_0\cap S_1=\emptyset$), because shrinking positive off-diagonal Gram entries lowers the top eigenvalue near $\mathbf 1$ and raises $\mathbf 1^T G^{-1}\mathbf 1$ (see also [[S40481]]). Note that whether $K_S\le s^C$ holds polynomially for all free lists (beating the quasipolynomial bound $s^{O(\log s)}$ of [[S4564]]) remains open, though any proof cannot pass through single-coordinate down-compression.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.1 (Theorem 1).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
