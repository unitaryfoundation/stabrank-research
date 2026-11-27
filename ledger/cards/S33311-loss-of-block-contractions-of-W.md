---
id: S33311
aliases: [S33311]
kind: lemma
title: loss of block contractions of W_m - a t-qubit block bra loses about t/2 - 1 terms; only blocks of size 1, or 2 at even m, are lossless
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0311, S0373, S33310]
related: [S32800, S32802, S33312]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, lower-bound, technique]
lean:
statement_sha: a3686d828b055859
---

## Statement

Let $S$ be a set of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$, $e=|S|-\lceil m/2\rceil$, $B$ a block of $t$ qubits and $\beta$ a stabilizer state on $B$ with $\beta(0)\ne0$. Then $\langle\beta|_B\otimes\mathbb 1$ annihilates at most $e+\ell$ elements of $S$, where $\ell=\lceil\frac m2\rceil-\lfloor\frac{m-t}2\rfloor-1$ if $\langle\beta|W_B\rangle\ne0$ and $\ell=\lceil\frac m2\rceil-\lceil\frac{m-t}2\rceil$ otherwise. Moreover, for a qubit $i$, $\omega\in\{\pm1,\pm i\}$ and $c\in\mathbb F_2^{[m]\setminus i}$, the map $F_{i,\omega,0,c}(s)=s_0+\omega Z^cs_1$ (slices at $x_i$) annihilates at most $e$ elements of $S$, and for $m$ even and $\omega\ne-1$ so does $F_{i,\omega,e_k,c}(s)=s_0+\omega X^{e_k}Z^cs_1$, $k\ne i$.

## Description

Lemma 2 and the list (L1)–(L3) of the route file. The image of $W_m$ under a block bra is $\overline{\beta(0)}W_{\bar B}+\langle\beta|W_B\rangle|0\rangle$, a multiple of $\psi_{m-t,\gamma}$, so [[S33310]] and [[S0030]] give its rank; the twisted maps are a Pauli projection followed by a restriction ([[S0373]]) with images $\psi_{m-1,\omega}$ and a weighted $W_{m-1}$ ([[S0311]]). Lossless cases: one-qubit bras $|\pm\rangle$, $|\pm i\rangle$; two-qubit bras with $\beta(00)\ne0\ne\langle\beta|01+10\rangle$ (32 states) at even $m$; the twisted maps above. Blocks of size $3$, the analogue of the bras of [[S32800]], lose one term each, so the bra counting of line 01 does not transfer profitably to $W_m$, which is a direct sum, not a product, across every block.

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Sections 1.1, 1.3, 1.4.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
