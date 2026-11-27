---
id: S33402
aliases: [S33402]
kind: theorem
title: rigidity from the extra lossless bras - full-support two-qubit bras (any m) and generic three-qubit bras (even m) kill at most e terms; no GHZ factor on three qubits in optimal decompositions at even m
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33401]
related: [S33312, S33313, S33315]
proofs: [attacks/round52-first-rungs/24-referee-16.md]
referees: []
superseded_by:
tags: [W-state, structure, stability]
lean:
statement_sha: c2c6a020d8e62c7c
---

## Statement

Let $S$ be a set of stabilizer states on $m$ qubits with $\mathbf 1_{E_m}\in\operatorname{span}S$ and $e=|S|-\lceil m/2\rceil$, and for $s\in S$ and a set $B$ of qubits let $\operatorname{ran}_B(s)$ be the span of the columns of $s$ viewed as a map from the complement of $B$ to the qubits of $B$. (a) For every pair $B=\{i,k\}$ and every two-qubit stabilizer state $\beta$ with $\beta(x)\ne0$ for all $x$ and $\beta(01)\ne-\beta(10)$, at most $e$ elements $s\in S$ satisfy $\beta\perp\operatorname{ran}_B(s)$. (b) If $m$ is even, for every set $B$ of three qubits and every stabilizer state $\beta$ on $B$ with $\beta(000)\ne0$ and $\sum_{x\in E_3}\beta(x)/\beta(000)\notin\{0,\pm1,\pm i\}$, at most $e$ elements $s\in S$ satisfy $\beta\perp\operatorname{ran}_B(s)$. In particular, if $|S|=\lceil m/2\rceil$ and $m$ is even, no element of $S$ has a tensor factor $|000\rangle+|111\rangle$ or $|000\rangle-|111\rangle$ on any three qubits.

## Description

The kill bound $(\ast)$ applied to the lossless bras of [[S33401]] that [[S33311]] and [[S33312]] missed. A bra $\langle\beta|_B$ kills $s$ iff $\beta\perp\operatorname{ran}_B(s)$. The GHZ clause: $|{+}{+}{+}\rangle$ is orthogonal to $|000\rangle-|111\rangle$ and has sum $3$; $|{+}\rangle|{+i}\rangle|{+i}\rangle$ is orthogonal to $|000\rangle+|111\rangle$ and has sum $1+2i$. Theorem 4 of line 16 ([[S33313]]) is silent on these factors: their pair ranges contain $|00\rangle$ and their directions have weight $3$. Checked against the pairings, both optimal forms of $W_4$, and $W_6$ of [[S33000]]. These bras act on at most three qubits, so the barrier [[S33315]] still applies: the bounds are per site and give nothing linear at positive excess.

## Evidence

`attacks/round52-first-rungs/24-referee-16.md`, Section 3.4.

## History

- 2026-11-21 created in round 52 (wave 2b) by referee line 24.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
