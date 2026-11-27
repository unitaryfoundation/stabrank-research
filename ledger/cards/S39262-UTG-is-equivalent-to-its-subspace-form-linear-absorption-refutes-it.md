---
id: S39262
aliases: [S39262]
kind: theorem
title: UTG is equivalent to its subspace form S(W_m (x) Q) >= min((1+delta) S(Q), m^(2+eps)); a stabilizer set T with W_m (x) Q in span T and |T| < min((1+delta) dim Q, m^(2+eps)) refutes it
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0300, S0335]
assumes: []
concludes: []
related: [S39261, S39267, S39268, S38190]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-tower, uniformity, spanning-number, generic]
lean:
statement_sha: 4d378dc19874b0bd
---

## Statement

Fix $\delta>0$, $\epsilon\in(0,1]$ and $m_0$. The following are equivalent:
- (i) the inequality of [[S39261]] holds with these constants;
- (ii) for every integer $m\ge m_0$, every finite qubit set $R$ and every subspace $Q\subseteq\mathbb C^{\mathbb F_2^R}$ with $0<\mathcal S(Q)<m^{2+\epsilon}$, we have $\mathcal S(W_m\otimes Q)\ge\min\{(1+\delta)\mathcal S(Q),m^{2+\epsilon}\}$.

Moreover, if for some $m\ge m_0$ a finite set $T$ of stabilizer states and a subspace $Q$ satisfy $W_m\otimes Q\subseteq\mathrm{span}\,T$ and $|T|<\min\{(1+\delta)\dim Q,\ m^{2+\epsilon}\}$, then (ii), and hence (i), fails.

## Description

Proof.
- (ii) $\Rightarrow$ (i): take $Q=\mathbb C\Psi$.
- (i) $\Rightarrow$ (ii): by [[S0335]], $\chi(\psi)=\mathcal S(Q)$ off a finite union of proper subspaces of $Q$. Applied to $W_m\otimes Q$ and pulled back through the isomorphism $\psi\mapsto W_m\otimes\psi$, we also get $\chi(W_m\otimes\psi)=\mathcal S(W_m\otimes Q)$ off another such union. A common point exists; apply (i) to it.
- Moreover part: $\mathcal S(Q)\ge\dim Q>\frac{|T|}{1+\delta}\ge\frac{\mathcal S(W_m\otimes Q)}{1+\delta}$, and $\mathcal S(Q)\le\mathcal S(W_m\otimes Q)\le|T|<m^{2+\epsilon}$, the first inequality by contracting with $\langle e_1|$.

This generalizes line 04 §1.5(c), the case $Q=\mathbb C^{2^n}$, which gives Question GTG ([[S39268]]).

Reading.
- A refutation of UTG is a pair $(T,Q_T)$ with $Q_T=\{\psi:W_m\otimes\psi\in\mathrm{span}\,T\}$ and $|T|<(1+\delta)\mathcal S(Q_T)$.
- It needs no rank lower bound beyond dimension exactly when it is a *linear absorption*, $|T|<(1+\delta)\dim Q_T$.
- Equivalently, $V=\mathrm{span}\,T$ meets $W_m\otimes\mathbb C^{2^n}$ in more than $\frac{\dim V}{1+\delta}$ dimensions. This forces the non-unit slices of all terms to span fewer than $\frac{\delta\dim V}{1+\delta}$ dimensions.
- The $T\otimes T$ skeleton is not of this kind: it has linear ratio $2$, and its absorption is certified by $\chi(T)=2$.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.3 (Theorem 2, Corollaries 2a, 2b) and §1.6(d).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
