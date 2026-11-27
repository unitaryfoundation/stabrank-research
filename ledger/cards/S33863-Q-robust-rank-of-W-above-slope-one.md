---
id: S33863
aliases: [S33863]
kind: question
title: is liminf_b chi^(A)(W_b)/b > 1 for some A (A-robust rank of W_b above slope one)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33862]
related: [S33596, S33375, S33864, S33122]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, product-class, robust-rank]
lean:
statement_sha: f7a4de1a5774e4ee
---

## Statement

With $\chi^{(A)}$ the $A$-robust rank of [[S33862]]: is there an integer $A$ with $\liminf_{b\to\infty}\chi^{(A)}(W_b)/b>1$?

## Description

Line 41, Question 4. A yes for some $A$ gives $\lambda_0(2A-1)>1$, the milestone [[S33596]] ([[S33864]]). The first case $A=3$ would give $\lambda_0(5)>1$. A bound $\chi^{(A)}(W_b)\ge cAb$ for all $A,b$ would give Q18 ([[S33375]]) at Schmidt rank $1$ with constant $c/2$.

It is a one-sided question about $W_b$ alone. Every multiset of stabilizer states in which $W_b$ survives the deletion of any $A-1$ members must have, on average, at least $A\frac b{|M|}$ weight-one strings in each support. No construction of size $\le b$ is known for any $A\ge3$, and no cap is known. Known values: $\frac12+o(1)\le\chi^{(3)}(W_b)/b\le\frac43+o(1)$, $\chi^{(2)}(W_3)=3$, $\chi^{(2)}(W_4)=4$.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Sections 1.2 and 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: Robust Shell-E_infinity theorem ([[S40680]]) proves the first superlinear lower bound chi^(g)(W_a) >= (1/32) a^(2/5) g^(4/5) / (log2(2a))^(1/5) for all a,g >= 1 (beating a/2 once g >> a^(3/4) log^(1/4) a), but for fixed constant A = g as b = a -> infinity this gives only O_A(b^(2/5)), short of > b.

## History

- 2026-11-22 created in round 52 (wave 4) by line 41.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
