---
id: S40485
aliases: [S40485]
kind: theorem
title: fat-kernel extraction for W_m tensor a subspace Q reduces linear absorption on any number of qubits to E_infinity
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S39561, S39720]
assumes: []
concludes: []
related: [S39262, S39268, S39784, S40484, S40486, S40487, S40488, S40489]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [W-tower, spanning-number, linear-absorption, slice, transfer, support-dimension, round62]
lean:
statement_sha: fc874eabd23e9e22
---

## Statement

Let $C$ be a block of $m\ge4$ qubits, $R$ any finite qubit set disjoint from $C$, $Q\subseteq\mathbb C^{\mathbb F_2^R}$ a subspace of dimension $D=\dim Q\ge1$, and $\mathcal S(W_m\otimes Q)=D+\Delta$ ($\Delta\ge0$). Fix any $\eta\in(0,1)$ with $(1+1/\eta)\Delta<D$ (equivalently $\Delta<\frac{\eta}{1+\eta}D$).
- (a) There exist a nonzero vector $\Psi\in\mathbb C^{\mathbb F_2^R}$ and a set $S$ of at most $\Delta+1$ stabilizer states on $C\cup R$, each supported in $O_C\times\mathbb F_2^R$ with $n_t:=|\{i\in[m]:e_i\in\pi_C(\mathrm{supp}\,t)\}|>(1-\eta)m$ (hence $O_C$-marginal codimension $c_t\le m-n_t\le\lfloor\eta m\rfloor$), such that $W_m\otimes\Psi\in\mathrm{span}(S)$.
- (b) If in addition $\lfloor\eta m\rfloor+\lfloor\log_2(\Delta+1)\rfloor+1<m-2$, then
  $$\Delta+1\ \ge\ E'\big(m-2,\ \lfloor\eta m\rfloor+\lfloor\log_2(\Delta+1)\rfloor+1\big)\ \ge\ E_\infty\big(m-3-\lfloor\eta m\rfloor-\lfloor\log_2(\Delta+1)\rfloor\big).$$

## Description

Purely linear-algebraic + twist-free frame extraction (non-NORM-BASED). Projecting an optimal spanning set $T$ of size $D+\Delta$ onto $O_C\times\mathbb F_2^R$ leaves at most $\Delta$ terms missing each unit $e_i$ (as $\langle e_i|_C$ maps $W_m\otimes Q$ onto $Q$ of dimension $D$), so Markov's inequality leaves $\dim\mathrm{span}(T_{\mathrm{fat}})\ge D-\Delta/\eta$ for the fat terms $n_t>(1-\eta)m$. Because $W_m\otimes Q$ lies in the kernel of the non-unit/unit-difference map $\Phi$, $\dim\Phi(\mathrm{span}(T_{\mathrm{fat}}))\le\Delta<\dim\mathrm{span}(T_{\mathrm{fat}})$. Selecting a basis $S_0\subseteq T_{\mathrm{fat}}$ of $\Phi(\mathrm{span}(T_{\mathrm{fat}}))$ ($|S_0|\le\Delta$) and one element $t_*\in T_{\mathrm{fat}}\setminus\mathrm{span}(S_0)$ produces a nonzero $W_m\otimes\Psi\in\mathrm{span}(S_0\cup\{t_*\})$ using at most $\Delta+1$ exclusively fat terms, completely eliminating thin terms. Applying [[S39720]] (twist-free slice transfer) eliminates twists as well, independent of $|R|$.

This is the engine behind the unconditional $m^2/\log m$ bound on GTG and linear absorption ([[S40486]]), the reduction E-AND$_A\Rightarrow$ GTG ([[S40487]]), and the exponential bound from $c_Q>0$ ([[S40488]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.5 (Theorem 6).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
