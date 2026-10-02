---
id: S0121
aliases: [S0121]
kind: definition
title: stabilizer distance k(s,t) between two stabilizer states
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001]
related: [S0120, S0122, S0205]
proofs: []
referees: []
superseded_by:
tags: [stabilizer, overlap, rigid]
statement_sha: 1289dece70a3fdb1
---

## Statement

For stabilizer states $s,t$ on $n$ qubits with signed stabilizer groups $S_s,S_t$, the *stabilizer distance* is
$$k(s,t):=n-\log_2\big|\{P\in S_s:\ \pm P\in S_t\}\big|\in\{0,\dots,n\}.$$
Standard facts: for normalised states $|\langle s,t\rangle|^2=2^{-k(s,t)}$ when the common unsigned Paulis carry the same signs in $S_s$ and $S_t$, and $\langle s,t\rangle=0$ otherwise; $k(s,t)=0$ with $s\not\propto t$ iff $t\propto Ps$ for a Pauli $P$; $k$ is invariant under global Cliffords.

## Description

The parameter that governs how many stabilizer rays the span of two stabilizer states contains ([[S0122]]): the overlap lemma of round 24 (05 Lemma 2.1) is the non-orthogonal case $|\langle s,t\rangle|=2^{-k/2}$, and $k$ extends it to orthogonal pairs, where $k=0$ is the Pauli pair / logical qubit of [[S0205]]. Under a Clifford with $Cs=|0^n\rangle$, a non-orthogonal pair becomes $(|0^n\rangle,|+^k\rangle|0^{n-k}\rangle)$ and an orthogonal pair becomes $(|0^n\rangle,|+^k\rangle|1\rangle|0^{n-k-1}\rangle)$.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` §0 and Thm 2.1.

## History

- 2026-10-02 created in round 25 by agent 02.
