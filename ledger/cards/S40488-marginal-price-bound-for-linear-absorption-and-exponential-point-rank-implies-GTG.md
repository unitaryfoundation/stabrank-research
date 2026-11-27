---
id: S40488
aliases: [S40488]
kind: theorem
title: marginal-price lower bound on linear absorption and exponential point rank c_Q > 0 implies GTG up to exponential dimension
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S4483, S39601, S39750, S40485]
assumes: []
concludes: []
related: [S39262, S39268, S39562, S39784, S40486, S40487]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [W-tower, spanning-number, linear-absorption, generic, full-support, price, round62]
lean:
statement_sha: c7709d932b052511
---

## Statement

Let $m\ge4$, $R$ any finite qubit set, $Q\subseteq\mathbb C^{\mathbb F_2^R}$ a subspace of dimension $D=\dim Q\ge1$, $\mathcal S(W_m\otimes Q)=D+\Delta$, and $Q(c)=\mathrm{fs}(|0^c\rangle)$.
- (a) For every $\eta\in(0,1)$ with $(1+1/\eta)\Delta<D$,
  $$\Delta+1\ \ge\ \frac{\mathrm{fs}(W_m)}{4\,Q(\lfloor\eta m\rfloor)}\ \ge\ \frac{Q(m-1)}{4\,Q(\lfloor\eta m\rfloor)};$$
  moreover, if $(m+1)\Delta<D$, then $\Delta+1\ge\frac14\mathrm{fs}(W_m)$.
- (b) Let $c_Q:=\lim_{n\to\infty}n^{-1}\log_2 Q(n)=\inf_{n\ge1}n^{-1}\log_2 Q(n)$. If $c_Q>0$, then for every $\delta\in(0,\frac12)$ and every $0<c'<\frac{1-2\delta}{1-\delta}c_Q$, there exists $m_0$ such that for all $m\ge m_0$, every finite qubit set $R$, and every subspace $Q\subseteq\mathbb C^{\mathbb F_2^R}$ with $1\le\dim Q\le 2^{c'm}$, $\mathcal S(W_m\otimes Q)\ge(1+\delta)\dim Q$. In particular, $c_Q>0$ implies GTG ([[S39268]]).

## Description

Non-NORM-BASED companion to [[S40487]] combining fat-kernel extraction [[S40485]](a) with the twist-free marginal pricing lemma [[S39750]] and $\mathrm{fs}(W_m)\ge Q(m-1)$ ([[S39601]]). Even without any support-dimension hypothesis E-AND$_A$, the standard exponential quadratic uncertainty conjecture $c_Q>0$ (submultiplicativity of $Q$ gives existence of the limit $c_Q$) excludes every linear absorption of $W_m$ up to exponential subspace dimension $2^{c'm}$ and settles GTG ([[S39268]]) with exponential margin. Contrapositively, a negative answer to GTG (or any subexponential-dimension linear absorption of $W_m$) forces $c_Q=0$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.5 (Theorem 9).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
