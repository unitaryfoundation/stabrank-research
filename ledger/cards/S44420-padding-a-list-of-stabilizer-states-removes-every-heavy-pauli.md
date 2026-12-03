---
id: S44420
aliases: [S44420]
kind: theorem
title: padding a list of stabilizer states removes every heavy Pauli - for M <= 2^(n/2) there are M stabilizer states with no Pauli fixing more than 4 of them, so every list of t states with ceil((t+4)/alpha) <= 2^(n/2) sits inside a list of t + ceil((t+4)/alpha) states in which no Pauli fixes a fraction alpha
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42216-heavy-pauli-padding
uses: [S0001]
assumes: []
concludes: []
related: [S4555, S43740, S40641, S43900, S42216, S42120]
proofs: [attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding]
referees: [attacks/auto-S42216-heavy-pauli-padding/referees.md#02-referee-s44420]
superseded_by:
tags: [barrier, heavy-pauli, random-construction, padding]
lean:
statement_sha: 3bc077822546f231
---

## Statement

Let $n\ge1$. A list is a finite sequence of $n$-qubit stabilizer states, repetitions allowed, and $|L|$ is its length. For a list $L$ let $h(L)$ be the largest number of members $s$ of $L$ with $Ps=\pm s$, the maximum taken over the Hermitian $n$-qubit Paulis $P\ne\pm I$.
1. (Flat lists.) For every integer $M$ with $1\le M\le2^{n/2}$ and every set $E$ of at most $M$ stabilizer states on $n$ qubits, there is a list $R$ of $M$ distinct $n$-qubit stabilizer states, none in $E$, with $h(R)\le4$.
2. (Padding.) Let $0<\alpha\le1$, $0<c\le1$ and $M_{\alpha,c}(t)=\lceil((t+4)/\alpha)^{1/c}\rceil$. Every list $L'$ of $t\ge1$ stabilizer states on $n$ qubits with $M_{\alpha,c}(t)\le2^{n/2}$ is an initial segment of a list $L$ of $t+M_{\alpha,c}(t)$ stabilizer states on the same $n$ qubits with $h(L)<\alpha|L|^c$.

## Description

What it says. A list can always be enlarged, by a number of states polynomial in its length and on the same qubits, to a list with no heavy Pauli, as long as $n\ge2\log_2M_{\alpha,c}(t)$. With $c=1$ the enlargement is by $\lceil(t+4)/\alpha\rceil\le6t/\alpha$ states and no Pauli fixes a fraction $\alpha$ of the result. So "the list has no heavy Pauli" is not a restriction on the span: every span of $t$ stabilizer states is a subspace of the span of such a list of length at most $7t/\alpha$. The consequences for dichotomy conjectures are in [[S44421]].

Proof (`01-padding.md`, Lemmas 1 and 2, Theorem 3). A Hermitian Pauli $P\ne\pm I$ fixes up to sign exactly a fraction $1/(2^n+1)$ of the $n$-qubit stabilizer states (count the Lagrangian subspaces through its symplectic vector). For $M$ independent uniform stabilizer states, a union bound over the $4^n-1$ Paulis and the $\binom M5$ sets of five members gives probability below $2^{-n/2}/120$ that some Pauli fixes five; coincidences have probability at most $\frac32\,2^{-n(n+1)/2}$. Padding: a Pauli fixes at most $t$ members of $L'$ and $4$ of $R$, and $\alpha(t+M)^c>\alpha M^c\ge t+4$.

Comparison. [[S4555]] gives a list that is one connected cluster at overlap $\frac12$, for $t\le2^{n-4}$, with at most $1+\frac89(n+1+\log_2t)$ members fixed. Part 1 has no cluster structure and a shorter range $M\le2^{n/2}$, but its bound $4$ does not grow with $n$, which is what the padding needs. [[S43740]] and [[S40641]] are explicit ill-conditioned lists with no heavy Pauli. By [[S43900]], a list with $h(L)<|L|/(2\cdot4^\ell)$ has a member of block entanglement above $n/2$ for every partition into blocks of at most $\ell$ qubits; the random members of $R$ are such states.

## Evidence

`attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding`.

## History

- 2026-12-03 created in the owner's session (claim S42216, pull request 138; ids S44420 to S44459), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S42216-heavy-pauli-padding/referees.md#02-referee-s44420`): Correct, no required fixes. The referee recomputed the fraction $1/(2^n+1)$ (also by hand at $n=1,2$), the counts of stabilizer states, both probability bounds and the strict inequality. Its three optional wording changes to the proof were applied ("initial segment" in place of "sublist", the worst case $n=5$, $M\ge5$ in Theorem 3). It did not check the comparisons in the Description. Status refereed.
