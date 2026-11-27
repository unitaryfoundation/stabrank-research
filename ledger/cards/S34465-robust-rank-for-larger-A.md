---
id: S34465
aliases: [S34465]
kind: proposition
title: robust rank for larger A - subadditive in A, lambda^(A) <= (5A + [A odd])/12, chi^(A) < 2A + N_n on n qubits, chi^(3)(W_3) = 5
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33862, S33440, S34460, S34463]
related: [S33863, S33864, S33375]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [robust-rank, upper-bound, barrier, W-state]
lean:
statement_sha: c4dc3575d4e76793
---

## Statement

For every vector $\psi$ on $n$ qubits and all $A,A'\ge1$:
- (a) $\chi^{(A+A')}(\psi)\le\chi^{(A)}(\psi)+\chi^{(A')}(\psi)$;
- (b) $\lambda^{(A)}\le\lfloor A/2\rfloor\lambda^{(2)}+\frac12[A\text{ odd}]\le\frac{5A+[A\text{ odd}]}{12}$;
- (c) $\chi^{(A)}(\psi)<\frac{2^{n+1}}{2^n+1}A+N_n$, where $N_n$ is the number of $n$-qubit stabilizer states;
- (d) $\chi^{(3)}(W_3)=5$, and $\chi^{(3)}(W_b)\ge\lceil b/2\rceil+3$ for $b\ge3$.

## Description

Line 59, Proposition 11 and Lemma 12.
- (a) Disjoint union of admissible families.
- (b) Combine (a) with $\lambda^{(2)}\le\frac56$. In particular Q4 ([[S33863]]) is false at $A=2$, and the trivial bound $\frac A2b$ is off by the factor $\frac56$ for even $A$.
- (c) Take copies of all stabilizer states and use the second-moment count of [[S33440]] (2). Consequence: the uniform statement "$\chi^{(A)}(W_b)\ge cAb$ for all $A,b$", which line 41 noted would give Q18 ([[S33375]]) at $j=0$, is false (take $A=N_b$). Since $P_0(a,b)=P_0(b,a)$, Q18 only needs it for $A\le n/2$, which (c) does not touch.
- (d) Upper bound: $\{u,w,\delta_{111},\pi_{12},\delta_{e_3}\}$. Lower bound: a plane through $W_3$ holds at most three stabilizer states.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 1.6.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
