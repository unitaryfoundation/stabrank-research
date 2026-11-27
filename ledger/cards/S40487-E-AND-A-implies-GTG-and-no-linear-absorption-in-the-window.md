---
id: S40487
aliases: [S40487]
kind: theorem
title: reduction - E-AND_A (S39784) implies GTG (S39268) and excludes all linear absorptions of W_m below m^(2+eps)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S39561, S40485]
assumes: [S39784]
concludes: [S39268]
related: [S39261, S39262, S39330, S40486, S40488, S40489]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [reduction, W-tower, spanning-number, linear-absorption, generic, AND, support-dimension, round62]
lean:
statement_sha: cc562c0d5272ca07
---

## Statement

Assume E-AND$_A$ ([[S39784]]): there exist $A>2$, $c_0>0$ and $d_0\ge1$ such that $E_\infty(d)\ge c_0d^A$ for all $d\ge d_0$. Then for every $\delta\in(0,\frac12)$ and every $\epsilon\in(0,\min(1,A-2))$, there exists $m_0$ such that for all $m\ge m_0$, every finite qubit set $R$, and every subspace $Q\subseteq\mathbb C^{\mathbb F_2^R}$ with $1\le\dim Q<m^{2+\epsilon}$,
$$\mathcal S(W_m\otimes Q)\ \ge\ (1+\delta)\dim Q.$$
In particular, E-AND$_A$ ([[S39784]]) implies GTG ([[S39268]]) (taking $Q=\mathbb C^{2^n}$), and rules out every linear-absorption refutation of UTG ([[S39262]]) in the window $\dim Q<m^{2+\epsilon}$.

## Description

Non-NORM-BASED reduction settling Question GTG ([[S39268]]) conditionally on E-AND$_A$ ([[S39784]]). Whereas single-vector tower-step transfer ([[S39567]], [[S39720]], [[S39780]]) is blocked from transferring E-AND$_A$ to $W_m\otimes W_m^{\otimes j}$ by thin terms, fat-kernel extraction ([[S40485]]) completely removes thin terms whenever the base is a subspace $Q$ of dimension $D\approx|T|$, and [[S39720]] removes twists without any restriction on $|R|$. Setting $\eta=\delta/(1-\delta)$ in [[S40485]](b) forces $\Delta+1\ge E_\infty(\frac{1-2\delta}{1-\delta}m-3\log_2 m-3)\ge c_0(\frac{\alpha}{2}m)^A>m^{2+\epsilon}>\Delta+1$, a contradiction. Contrapositively, any linear absorption of $W_m$ below $m^{2+\epsilon}$ (in particular a negative answer to GTG) refutes E-AND$_A$ for all $A>2+\epsilon$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.5 (Theorem 8).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
