---
id: S34461
aliases: [S34461]
kind: lemma
title: linear-algebra form of 2-robustness - avoidable coordinates, two decompositions with different shared coefficients, excess one iff a circuit through an optimal decomposition
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33862]
related: [S34460, S34462]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [robust-rank, structure]
lean:
statement_sha: 937dfd5042a0e9f2
---

## Statement

Let $M$ be a finite multiset of stabilizer states with $\psi\in\operatorname{span}M$.
- (a) $M$ is $2$-admissible for $\psi$ ([[S33862]]) iff for every member there is a representation $\psi=\sum_sc_ss$ with that member's coefficient $0$. In a $2$-admissible family of least size every member lies in a circuit.
- (b) If $\psi=\sum_{t\in T_1}a_tt=\sum_{t\in T_2}a'_tt$ with $a_t\ne a'_t$ for every $t\in T_1\cap T_2$, then $T_1\cup T_2$ is $2$-admissible.
- (c) $\chi^{(2)}(\psi)=\chi(\psi)+1$ iff some optimal decomposition $T$ of $\psi$ has a stabilizer state $s_0=\sum_{t\in T}\kappa_tt$ with all $\kappa_t\ne0$; equivalently, some subspace of dimension $r=\chi(\psi)$ containing $\psi$ holds $r+1$ stabilizer states any $r$ of which are independent. Then every $r$-subset of the family is an optimal decomposition with all coefficients nonzero.

## Description

Line 59, Lemma 4. (b) takes the affine combination of the two representations that kills a shared term; $W_3=u-|111\rangle=w+|111\rangle$ gives $\chi^{(2)}(W_3)=3$. (c) is what [[S34462]] excludes for $W_b$, $b\ge4$.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
