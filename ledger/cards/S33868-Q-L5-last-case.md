---
id: S33868
aliases: [S33868]
kind: question
title: L5, last case - can a 3-dim subspace of the 4-qubit odd sector through W_4, meeting the weight-one span only in C W_4, hold five stabilizer states in general position, at least three of full support
status: refuted
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33865, S33867]
related: [S33866, S33869, S33870]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, product-class, exact-values]
lean:
statement_sha: a5c7c397cf468662
---

## Statement

Is there a $3$-dimensional subspace $V$ of the span of the odd-weight basis states of $4$ qubits that satisfies all of the following?
- $W_4\in V$ and $V\cap\operatorname{span}\{|e_1\rangle,\dots,|e_4\rangle\}=\mathbb CW_4$.
- For every odd string $x$, some $v\in V$ has $v(x)\ne0$.
- $V$ contains five stabilizer states, any three of them linearly independent, and at least three of them are supported on all eight odd strings.

## Description

Line 41, Section 1.5 and Section 2: the case of the finite lemma L5 that [[S33867]] leaves open. A no answer gives L5 in full, hence $P_0(4,5)=P_0(4,6)=6$ ([[S33870]], [[S33869]]).

What [[S33867]] adds about a counterexample:
- the non-full states (at most two) have disjoint weight-three zero sets;
- the only two-term decompositions of $W_4$ among the five are of type (D2) of [[S33865]];
- if one is present, it can be taken to be $\{\mathbf 1_{O_4},\mathbf 1_E-\mathbf 1_{\bar E}\}$ (by the diagonal Clifford that fixes $W_4$), and then the other three states are $g+a_k\mathbf 1_E+b_k\mathbf 1_{\bar E}$ for non-collinear points $(a_k,b_k)$.

So the question is a finite planar problem.

Evidence for no: the subspace $\{(p,p,q,q;r,r,s,s):p-q+i(r-s)=0\}$ (frame values; weight-three values) lies in this case. It holds exactly six stabilizer states, three on each of four lines (a complete quadrilateral), so every five of them contain a dependent triple.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Sections 1.5 and 2.

## History

- 2026-11-22 created in round 52 (wave 4) by line 41.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refuted: see S34160.
