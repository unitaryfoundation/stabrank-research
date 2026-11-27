---
id: S40486
aliases: [S40486]
kind: theorem
title: unconditional no-linear-absorption and GTG up to m squared over log m for every subspace Q on any number of qubits
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S40484, S40485]
assumes: []
concludes: []
related: [S39260, S39261, S39262, S39268, S39330, S40487, S40488, S40489]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [W-tower, spanning-number, linear-absorption, generic, lower-bound, NORM-BASED, round62]
lean:
statement_sha: f99fc9d0d8129c72
---

## Statement

Fix any $\delta\in(0,\frac12)$, put $\alpha:=\frac{1-2\delta}{1-\delta}\in(0,1)$, and let $m\ge4$, $R$ be any finite qubit set, and $Q\subseteq\mathbb C^{\mathbb F_2^R}$ any nonzero subspace of dimension $D=\dim Q\ge1$.
- (a) (Elementary, non-NORM-BASED.) Whenever $\alpha m-\log_2 m-3\ge1$,
  $$\mathcal S(W_m\otimes Q)\ \ge\ D+\min\left\{\lceil\delta D\rceil,\ \left\lceil\frac{\alpha m-\log_2 m-3}{2}\right\rceil\right\}.$$
  In particular, $\mathcal S(W_m\otimes Q)\ge(1+\delta)D$ for all $D\le(\alpha m-\log_2 m-3)/(2\delta)$.
- (b) (NORM-BASED.) Whenever $\alpha m-2\log_2 m-3\ge1$,
  $$\mathcal S(W_m\otimes Q)\ \ge\ D+\min\left\{\lceil\delta D\rceil,\ \left\lceil\frac{(\alpha m-2\log_2 m-3)^2}{32\log_2(2m)}\right\rceil-1\right\}.$$
  In particular, for every $\delta\in(0,\frac12)$ there are $c(\delta)>0$ and $m_0(\delta)$ such that $\mathcal S(W_m\otimes Q)\ge(1+\delta)\dim Q$ for all $m\ge m_0(\delta)$ and every subspace $Q$ (on any number of qubits) with $1\le\dim Q\le c(\delta)m^2/\log_2(2m)$; taking $Q=\mathbb C^{2^n}$ proves GTG ([[S39268]]) unconditionally for all $2^n\le c(\delta)m^2/\log_2(2m)$, and at $D=m^2$ yields $\mathcal S(W_m\otimes\mathbb C^{m^2})\ge m^2+\Omega(m^2/\log m)$.

## Description

Shatters the $m^{4/3}2^{-C\sqrt{\log m}}$ ceiling of [[S39260]] for generic tower growth GTG ([[S39268]]) and for **every** linear-absorption candidate against UTG ([[S39262]]), pushing the unconditional threshold all the way to $c(\delta)m^2/\log_2(2m)$ with only a single $\log m$ factor (and no $2^{-C\sqrt{\log m}}$ loss), while also giving a purely elementary non-NORM-BASED linear threshold in (a). Combines fat-kernel extraction [[S40485]](b) at $\eta=\delta/(1-\delta)$ with the linear and quadratic $E_\infty$ bounds of [[S40484]]. Clause (a) uses only [[S40484]](a) and is non-NORM-BASED; clause (b) uses [[S40484]](b) (via [[S4394]](A)) and is NORM-BASED. By [[S39330]](d), this also excludes linear absorption on every dimension-tight subspace $Q$ compressing onto $\mathbb C^{2^n}$ in this range (such as $W$-supported spaces $\mathcal W_j$).

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.5 (Theorem 7).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
