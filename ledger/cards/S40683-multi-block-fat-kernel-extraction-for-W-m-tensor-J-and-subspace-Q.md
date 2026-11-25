---
id: S40683
aliases: [S40683]
kind: theorem
title: multi-block fat-kernel extraction for W_m^(x)J tensor Q reduces linear absorption to E_infinity(J(m-2) - tau_1) with J-independent codimension
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S2306, S2321, S39561, S39720]
assumes: []
concludes: []
related: [S39268, S39784, S40485, S40486, S40684]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-tower, spanning-number, linear-absorption, slice, transfer, support-dimension, round62]
lean:
statement_sha: c40b079d3c694cb7
---

## Statement

Let $C_1,\dots,C_J$ ($J\ge 1$) be pairwise disjoint blocks of $m\ge 4$ qubits, $C=\bigsqcup_{r=1}^J C_r$, $R$ any finite qubit set disjoint from $C$, $Q\subseteq\mathbb C^{\mathbb F_2^R}$ a subspace of dimension $D=\dim Q\ge 1$, and $\mathcal S(W_m^{\otimes J}\otimes Q)=D+\Delta$ ($\Delta\ge 0$). Fix any $\eta\in(0,1)$ with $(1+1/\eta)\Delta<D$, and put $c_{\max}(\eta,m):=\left\lceil m\ln\frac{1}{1-\eta}\right\rceil-1$.
- (a) There exist a nonzero vector $\Psi\in\mathbb C^{\mathbb F_2^R}$ and a set $S$ of at most $\Delta+1$ stabilizer states on $C\cup R$, each supported in $O_C^{(J)}\times\mathbb F_2^R$ ($O_C^{(J)}:=O_{C_1}\times\cdots\times O_{C_J}$) with $C$-marginal codimension $c_t:=\mathrm{codim}_{O_C^{(J)}}(\pi_C(\mathrm{supp}\,t))\le c_{\max}(\eta,m)$, such that $W_m^{\otimes J}\otimes\Psi\in\mathrm{span}(S)$.
- (b) If in addition $\tau_1:=c_{\max}(\eta,m)+\lfloor\log_2(\Delta+1)\rfloor+1<J(m-2)$, then
  $$\Delta+1\ \ge\ E'\big(J(m-2),\,\tau_1\big)\ \ge\ E_\infty\big(J(m-2)-\tau_1\big).$$

## Description

Purely linear-algebraic + twist-free frame-averaging (non-NORM-BASED) multi-block extension of fat-kernel extraction ([[S40485]]). Projecting an optimal spanning set $T$ of size $D+\Delta$ onto $O_C^{(J)}\times\mathbb F_2^R$ leaves at most $\Delta$ terms missing each of the $m^J$ weight-$(1,\dots,1)$ points, so Markov's inequality leaves $\dim\mathrm{span}(T_{\mathrm{fat}})\ge D-\Delta/\eta$ for fat terms meeting $>(1-\eta)m^J$ points of $\Lambda_1^{(J)}$. Filtering each fat term's $C$-marginal direction space across $C_1,\dots,C_J$ with step codimensions $c_{t,r}=(m-1)-d_{t,r}\ge 0$ yields $(1-\eta)m^J<M_t\le m^J\prod_{r=1}^J(1-c_{t,r}/m)\le m^J e^{-c_t/m}$, forcing $c_t\le\lceil m\ln\frac{1}{1-\eta}\rceil-1$ — **completely independent of $J$**, while the $J$-block slice $\Gamma=\Gamma_1^{(1)}\times\cdots\times\Gamma_1^{(J)}$ has dimension $J(m-2)$! Kernel extraction produces $W_m^{\otimes J}\otimes\Psi\in\mathrm{span}(S)$ ($|S|\le\Delta+1$), and twist-free frame averaging (Steps 2–6 of [[S39720]]) on $\Gamma\times\mathbb F_2^R$ yields (b). This drives [[S40684]], breaking the $m^2$ wall for linear absorption to $\Omega((Jm)^2/\log(Jm))$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.2 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
