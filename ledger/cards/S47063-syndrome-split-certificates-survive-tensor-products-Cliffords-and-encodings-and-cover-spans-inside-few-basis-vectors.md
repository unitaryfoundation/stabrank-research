---
id: S47063
aliases: [S47063]
kind: proposition
title: Inheritance and covering for SYN_C - syndrome-split certificates survive tensor products with stabilizer spans and Clifford conjugation, and every span inside d^C vectors of one stabilizer basis, or inside an orthonormal stabilizer family of d + e common eigenstates, has one
status: proved
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S44060, S47062]
assumes: []
concludes: []
related: [S44061, S47061, S47064, S41605, S45940]
proofs: [attacks/auto-S44060-ill-conditioned-spans/01-agent-syn.md]
referees: []
superseded_by:
tags: [conditioning, capture, stabilizer-geometry, syndrome-split, barrier]
lean:
statement_sha: da3f4b7934cc8ee5
---

## Statement

Let $C\ge1$ and let $W$ be a $d$-dimensional span of stabilizer states.
1. If $A$ is a certificate of type (c) of [[S44060]] with degree $C$ for $W$, then $A\otimes I$ is one for $W\otimes V$, for every span $V$ of stabilizer states of dimension at least 1. Also $UAU^\dagger$ is one for $UW$, for every Clifford $U$.
2. If $d\ge2$, $A$ is a signed maximal abelian Pauli group with $-I\notin A$ and joint eigenbasis $\{b_\sigma\}$, and $W\subseteq\mathrm{span}\{b_\sigma:\sigma\in\Sigma\}$ with $|\Sigma|\le d^C$, then $A$ is such a certificate.
3. Suppose $O$ is an orthonormal family of $d+e$ stabilizer states with $W\subseteq\mathrm{span}O$, and $A$ is an abelian Pauli group with $-I\notin A$ such that every member of $O$ is an eigenstate of every element of $A$. If each syndrome class of $O$ has at most $d-1$ members and $(d-1)^C+(e+1)^C\le d^C$, then $A$ is such a certificate.

## Description

What it says. Natural ways of building larger ill-conditioned spans from small ones do not defeat SYN_C: certificate (c) passes to tensor products, Clifford images and encodings, and spans that sit inside few vectors of one stabilizer basis, or inside an orthonormal family of common eigenstates with little excess, always have one. With the defect criterion [[S47062]] this covers tensor, concatenation and Clifford variants of the span of [[S46340]] ([[S47061]]), the growth-gadget spans of [[S41605]] padded or spread over orthonormal frames, and the random CSS lists of [[S45940]] (with $C=4$, for independent lists). A counterexample to SYN_16 must therefore be built otherwise.

Proof sketch. (1) $P_\sigma(W\otimes V)=(P_\sigma W)\otimes V$, so dimensions scale by $\dim V$ and both conditions are homogeneous of degree $C$; Clifford conjugation maps syndrome projectors to syndrome projectors. (2) Each $P_\sigma W$ is $0$ or the line $\mathbb Cb_\sigma$, so $\sum_\sigma(\dim P_\sigma W)^C\le|\Sigma|\le d^C$ and every piece has dimension $1<d$. (3) $P_\sigma W\subseteq\mathrm{span}$ of the syndrome class $O_\sigma$, so pieces have dimension at most $d-1$ and the dimensions sum to at most $d+e$; convexity as in [[S47062]].

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/01-agent-syn.md`, Section 3 (Proposition 4).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
