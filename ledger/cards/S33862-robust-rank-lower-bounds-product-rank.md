---
id: S33862
aliases: [S33862]
kind: proposition
title: A-robust rank - P_0(a,b) >= chi^(ceil(a/2))(W_b), where chi^(A)(psi) is the least size of a multiset of stabilizer states whose span keeps psi after deleting any A-1 members; basic bounds and chi^(2)(W_3) = 3, chi^(2)(W_4) = 4
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0373, S33865]
related: [S33596, S33375, S33440, S33373, S33861, S33863]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, lower-bound, product-class, robust-rank]
lean:
statement_sha: c911812f4337620e
---

## Statement

For a vector $\psi$ and an integer $A\ge1$ let $\chi^{(A)}(\psi)$ be the least size of a multiset $M$ of stabilizer states such that $\psi\in\operatorname{span}(M\setminus X)$ for every sub-multiset $X$ of $M$ with $|X|\le A-1$. Then:
- (a) $M$ qualifies iff every linear functional $\eta$ with $\eta(\psi)\ne0$ is nonzero on at least $A$ members of $M$.
- (b) The $R$-factors of every decomposition of $W_a\otimes W_b$ into products $u_j\otimes v_j$ of stabilizer states qualify for $W_b$ with $A=\lceil a/2\rceil$, so $P_0(a,b)\ge\chi^{(\lceil a/2\rceil)}(W_b)$.
- (c) $\chi(\psi)+A-1\le\chi^{(A)}(\psi)\le A\chi(\psi)$ and $\chi^{(A)}(W_b)\le P_0(2A-1,b)$. Some optimal $M$ for $W_b$ consists of $Z^{\otimes b}$-odd states, and for such an $M$ every weight-one string lies in the support of at least $A$ members.
- (d) $\chi^{(2)}(W_3)=3$ and $\chi^{(2)}(W_4)=4$.

## Description

Line 41, Proposition 3. This is hyperplane counting on the $R$-side, the side whose dimension grows. The fakes behind the caps [[S33440]] and [[S33373]] cost about $N_{b-1}$ states there, so they say nothing. The barrier [[S33861]] does not apply either, because the bound uses the individual $R$-factors.

Known growth:
- Upper bounds come only from product decompositions: $\chi^{(2)}(W_b)\le\frac56b$ and $\chi^{(3)}(W_b)\le\frac43b$ for $6\mid b$ ([[S0319]]).
- Lower bounds: only (c).
- A block-local admissible family (blocks of size $t$) costs at least $\frac bt(\lceil t/2\rceil+A-1)$, which is more than $b$ when $t<2A-2$.

Whether $\chi^{(A)}(W_b)>(1+\delta)b$ for some $A$ is the question [[S33863]], which implies [[S33596]].

Proof of (d): $\{u,w,|111\rangle\}$ shows $\chi^{(2)}(W_3)\le3$. The pairs $\{\pi_{12},\pi_{34},\pi_{13},\pi_{24}\}$ show $\chi^{(2)}(W_4)\le4$. Three states with $W_4$ in the span of any two would lie in one plane through $W_4$, against [[S33865]].

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.2 (Proposition 3 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
