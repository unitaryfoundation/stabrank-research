---
id: S33315
aliases: [S33315]
kind: proposition
title: barrier - t-local functionals never kill t-locally generic terms; such terms have dimension >= t and exist explicitly (Reed-Muller cosets) for t about sqrt(m)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0373, S32800]
related: [S32865, S32869, S33311, S33312, S33037]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, barrier, technique]
lean:
statement_sha: 5c87588db3b627b7
---

## Statement

Call a stabilizer state $s$ on $m$ qubits $t$-locally generic if its direction space $V_s$ has no nonzero vector of weight $\le t$ and $V_s^\perp$ has no nonzero vector of weight $\le t$ other than possibly $\mathbf 1$. If $s$ is $t$-locally generic and $t<m$, then (a) for every set $B$ of at most $t$ qubits and every nonzero linear map $\Phi_B$ on the qubits of $B$, $(\Phi_B\otimes\mathbb 1)s\ne0$; (b) for every qubit $i$, every $a\in\mathbb F_2^{[m]\setminus i}$ of weight $\le t-1$, every $c$ and every $\omega$, $s_0+\omega X^aZ^cs_1\ne0$ (slices at $x_i$); (c) $\dim V_s\ge t$. For $m=2^\mu$, $r=\lfloor(\mu-1)/2\rfloor$ and $V$ the Reed-Muller code $\mathrm{RM}(r,\mu)$, the state $\mathbf 1_{e_1+V}$ is $Z$-odd and $t$-locally generic for $t=\lceil\sqrt m\rceil-1$.

## Description

Proposition 6 of the route file. (a): no $B$-local stabilizer, so the reduced state on $B$ has full rank (Lemma 1 of [[S32800]], any block). (b): a kill needs $e_i+a\in V_s$. (c): $V_s^\perp$ has dimension $m-\dim V_s$ and meets every coordinate subspace of dimension $\dim V_s+1$. Reed-Muller: minimum distances $2^{\mu-r}$ and $2^{r+1}$ of the code and its dual are both $\ge\sqrt m$. Consequence: every counting inequality for local functionals (block bras of any size $\le t$, the one- and two-qubit functionals of [[S33311]], [[S33312]]) holds with zero kills on a set of $t$-locally generic terms, so local counting alone cannot prove [[S32865]] or [[S32869]] for any $w<t$; a proof needs a non-local map (the peel) or an input excluding decompositions by such terms. The barrier is basis-dependent: the Reed-Muller term has dimension $0$ in its own eigenbasis, so it says nothing against the basis-free form [[S33037]].

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
