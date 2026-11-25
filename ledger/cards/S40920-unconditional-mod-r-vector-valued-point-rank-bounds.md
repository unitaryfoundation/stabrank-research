---
id: S40920
aliases: [S40920]
kind: theorem
title: unconditional mod-r vector-valued point-rank bounds - elementary linear, S37384 d^(4/3), and support-gap quadratic (NORM-BASED in b and c)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2306, S2321, S36660, S36820, S37384, S39720, S4394]
assumes: []
concludes: []
related: [S40484, S40680, S40689, S40921, S40925, S40926, S40927]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
superseded_by:
tags: [point-rank, support-dimension, entangled-terms, lower-bound, uncertainty-principle, NORM-BASED, round62]
lean:
statement_sha: 222b670d840d6453
---

## Statement

Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge 1$, $|R|=n_R\ge 0$), $r\ge 0$ an integer, $\Psi\in\mathbb C^{\mathbb F_2^{n_R}}$ a nonzero vector with $\chi(\Psi)>r$, and suppose
$$\delta_{0^w}\otimes\Psi\ =\ \sum_{j=1}^r a_j\,s_j\ +\ \sum_{t\in S_F}c_t\,t$$
where $s_1,\dots,s_r$ and all $t\in S_F$ are (arbitrarily entangled) stabilizer states on $F\cup R$ satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$ ($0\le d\le w$). Put $M:=|S_F|$ and $d_j:=\dim\pi_F(\mathrm{supp}\,s_j)$ ($1\le j\le r$). Then:
- (a) (Elementary, non-NORM-BASED.) For every $0\le d\le w$,
  $$M\ \ge\ \big(\chi(\Psi)-r\big)\ +\ \left\lceil\frac{d}{2}\right\rceil.$$
- (b) (Superlinear bound, NORM-BASED.) There exists an absolute constant $C>0$ such that for every $1\le d\le w$,
  $$r+M\ \ge\ d^{4/3}\,2^{-C\sqrt{\log_2(2d)}}.$$
- (c) (Dimension-gap and small-$r$ quadratic bound, NORM-BASED.) For every $1\le d\le w$, $M\ge 1$ and
  $$1+\sum_{j=1}^r 2^{d_j}\ \ge\ 2^{\,d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}.$$
  Consequently: (1) if $r=0$ (set $\Delta_s:=0$) or $r\ge 1$ with $\Delta_s:=\max_{1\le j\le r}d_j$ and $D_{\mathrm{eff}}:=d-\Delta_s-\lceil\log_2(r+1)\rceil\ge 1$, then $M\ge D_{\mathrm{eff}}^2/(50\log_2(2D_{\mathrm{eff}}))$; (2) unconditionally (with no hypothesis on $d_1,\dots,d_r$), setting $D_r:=\frac{d-r}{r+1}-\lceil\log_2(r+1)\rceil$, whenever $D_r\ge 1$ one has $r+M\ge D_r^2/(50\log_2(2D_r))$.

## Description

First unconditional lower bounds on the Mod-$r$ Vector-Valued Point-Rank problem isolated as the sole obstruction to transferring the Robust Shell-$E_\infty$ engine ([[S40680]]) to general arbitrarily entangled decompositions of $W_a\otimes\Phi$ and $D^n_k$.

Proof ideas:
- (a) Extends [[S40484]](a) verbatim across arbitrary entanglement and arbitrary $r$: pick $t_1\in S_F$ (nonempty since $\chi(\Psi)>r$), take a signed Hermitian Pauli $P\in G_{t_1}$ with $X_F(P)\ne 0^w$, apply $\Pi_P=\frac{I-P}{2}$ (killing $t_1$ and dropping every surviving $\dim_F$ by at most $1$ via $L_{v'}=\mathrm{span}\{L_P\}\oplus(L_v\cap L_P^\perp)$), and restrict $F$ to a linear hyperplane missing $X_F(P)$ (fixing $\delta_{0^w}\otimes\Psi$ up to $\frac12$ and dropping $\dim_F$ by at most $1$ more); induct on $d$.
- (b) Replaces single-term killing by [[S37384]] (Theorem CC) on a minimum-cardinality (zero-sum-free) spanning subset at $u\in\widetilde T^{(i)}\cap S_F^{(i)}$: each step kills $k+1\gtrsim d/(\Lambda(r+M)\log(r+M))$ terms at cost $\Delta d\le 2$, and repeating $\lfloor d/4\rfloor$ times yields $r+M\ge d^2/(56\Lambda(r+M)(3+\ln(r+M)))\implies r+M\ge d^{4/3}2^{-O(\sqrt{\log d})}$. NORM-BASED via [[S37384]]/[[S36660]]/[[S36820]].
- (c) Applies [[S39720]]'s frame $U_B=H_R D_B$ (which acts unitarily on each $x$-fiber independently, so $\pi_F(\mathrm{supp}\,U_B s_j)=\pi_F(\mathrm{supp}\,s_j)$ identically), slices at $y_0\in\mathbb F_2^{n_R}$ where $H'(0^w,y_0)\ne 0$ (guaranteed since $\chi(\Psi')>r$), and compares [[S4394]](A)'s support lower bound $|\mathrm{supp}(h)|\ge 2^{d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}$ against $\mathrm{supp}(h)\subseteq\{0^w\}\cup\bigcup_{j=1}^r\pi_F(\mathrm{supp}\,s_j)$. Clause (c.2) follows by pigeonholing a maximal empty dimension gap inside $[-1,d]$, beating $d^{4/3}$ whenever $r=o(d^{1/3}/\sqrt{\log d})$ and matching $\Omega(d^2/\log d)$ for $r=O(1)$. NORM-BASED via [[S4394]](A).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
