---
id: S41572
aliases: [S41572]
kind: proposition
title: spectral points are at most the three-party asymptotic rank - the bound S41568 needs asymptotic rank above 2^(n/3), and S41565 gives a d x d x d tensor of asymptotic rank above d
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41568]
related: [S41565, S41573]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md]
referees: [attacks/auto-S41572-referee-spectral-barriers/referees.md#01-referee-s41572]
superseded_by:
tags: [asymptotic-spectrum, tensor, barrier, asymptotic-rank, round64]
lean:
statement_sha: a453b3053c829c5d
---

## Statement

Let $\phi$ be a spectral point on a finite party set $S\supseteq\{A,B,C\}$ ([[S41561]]) and let $U$ be a tensor on $S$ with one-dimensional factors outside $A,B,C$. Then $\phi(U)\le\tilde R(U)$, the asymptotic rank of $U$ as a three-party tensor. Consequently: (i) the lower bound $2^{-n/3}\phi(\psi)$ of [[S41568]] exceeds $1$ only if $\tilde R(\psi)>2^{n/3}$; (ii) if [[S41565]] holds with $\Psi\in V_j$, then $\Psi$ is a tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, with $\tilde R(\Psi)>d$.

## Description

Proof. If $U^{\otimes N}$ is a sum of $R$ product vectors over $A,B,C$, each of them is a product vector on $S$, so $\phi(U)^N=\phi(U^{\otimes N})\le R$ by subadditivity and $\phi=1$ on product vectors. Take $N$-th roots and the limit. (i) and (ii) are immediate.

Why it matters. Clause (ii) says the inputs of Liu and Zhou are stronger than their paper says: [[S41565]], hence the three OpenAI statements together ([[S41566]]), refute the asymptotic rank conjecture in its extended form, "every tensor in $(\mathbb C^d)^{\otimes3}$ has asymptotic rank at most $d$" (Strassen stated the conjecture for tight tensors; the attribution of the extended form is from memory). Whether generic tensors have asymptotic rank $d$ is a central open problem, with algorithmic consequences (Björklund and Kaski, STOC 2024). The Liu–Zhou paper does not mention this consequence. It is a reason to referee the OpenAI manuscript before relying on [[S41570]].

It does not contradict $\omega=2$: the general bound $\tilde R\le d^{2\omega/3}$ allows values in $(d,d^{4/3}]$. It caps the rate of [[S41569]]: $2^{-j}\phi(\Psi)\le2^{(2\omega/3-1)j}$.

Clause (i) is the barrier form: the method of [[S41568]] certifies stabilizer rank only through tensors that are themselves counterexamples to that conjecture at the scale $2^{n/3}$.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 5.

## History

- 2026-11-26 created; the carding agent's own observation, not in the paper, not refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 agent B (pull request 71): fresh-context referee (`attacks/auto-S41572-referee-spectral-barriers/referees.md#01-referee-s41572`), given the Statement, Section 5 of the proof file, [[S41561]], [[S41568]] and [[S41565]]: Correct. Every nonzero product vector has $\phi=1$ whatever its norm (restriction both ways with the scalar tensor $1$); $\phi\le R$ by subadditivity or because a sum of $R$ product vectors is a restriction of $\langle R\rangle$; $\phi(U)\le R(U^{\otimes N})^{1/N}$ and Fekete give $\tilde R$, with no border rank needed. Clause (ii) is conditional on [[S41565]], kept in `related` as a hypothesis of the Statement. Status set to refereed.
- 2026-12-02 priority set back from archived to normal, as the entry of 2026-11-27 provides: [[S43104]] uses the first sentence of the Statement, and [[S43103]], the current best bound on $c_T$, is read through it.
