---
id: S33312
aliases: [S33312]
kind: theorem
title: local counting for decompositions of W_m - one-qubit factors, coordinate directions and pair directions are charged O(e) per site
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0373, S33310, S33311]
related: [S32802, S32865, S33313]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, structure, stability]
lean:
statement_sha: 89c8b430e01b6b7d
---

## Statement

Let $S$ be a set of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$, $e=|S|-\lceil m/2\rceil$; for $s\in S$ let $A_s$ be its support, $V_s$ the direction space, $d_s=\dim V_s$, and $\operatorname{ran}_B(s)$ the span of the columns of $s$ viewed as a map from the complement of $B$ to the qubits of $B$. Call a direction $e_i+e_k\in V_s$ good if $e_i,e_k\in A_s$ and $s(e_i)=s(e_k)$. For every qubit $i$: (a) for each $\lambda\in\{|+\rangle,|-\rangle,|{+i}\rangle,|{-i}\rangle\}$ at most $e$ elements have $\operatorname{ran}_{\{i\}}(s)=\mathbb C\lambda$, and at most $e+[m\text{ odd}]$ have $\operatorname{ran}_{\{i\}}(s)=\mathbb C|1\rangle$; (b) $\sum_{s:\,e_i\in V_s}2^{-d_s}\le2e$. If $m$ is even, for every pair $i\ne k$: (c) at most $8e$ elements have $\operatorname{ran}_{\{i,k\}}(s)$ a proper subspace containing neither $|00\rangle$ nor $|01\rangle+|10\rangle$; (d) $\sum_{s:\,e_i+e_k\in V_s\text{ not good}}2^{-d_s}\le3e$.

## Description

Theorem 3 of the route file. Each item averages the lossless functionals of [[S33311]] and counts kills: (a) one-qubit bras; (b) $s_0+\omega Z^cs_1$, which kills a term with $e_i\in V_s$ with probability exactly $2^{-d_s-1}$; (c) the 32 two-qubit bras with $\beta(00)\ne0\ne\langle\beta|01+10\rangle$, at least four of which kill each such term; (d) $s_0+\omega X^{e_k}Z^cs_1$, $\omega\ne-1$, which kills a term with a bad pair direction with probability at least $\frac13 2^{-d_s}$ and never kills one with a good direction. The $W$-side analogue of [[S32802]], with the same $2^{-d_s}$ charge; the bounds are per site, so they control nothing linear in $m$ at positive excess. At $e=0$ they become the rigidity theorem [[S33313]].

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Sections 1.4 (Lemma 3) and 1.5.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
