---
id: S33923
aliases: [S33923]
kind: proposition
title: tau_3(3) is 5 or 6; a five-term family for h (x) C[F_2^2 minus 0] would have no P'-local X-stabilizers, no products, terms over five distinct points of P(V/U), and at least four maximally entangled terms (1 (x) C_j)|Phi>, any three with M_3 - a M_1 - b M_2 = h f^T
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0316, S0317, S0326, S33120, S33460, S33623, S33920, S34070]
related: [S33624, S33926, S33928, S33929, S32801]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: []
superseded_by: S34071
tags: [W-state, pencil, structure, exact-values]
lean:
statement_sha: 696eeb7aa2071ad6
---

## Statement

$\tau_3(3)=\chi_{\rm sub}(U)$ with $U=h\otimes\mathbb C[N]$ on two plus two qubits $L,P'$, $N=\mathbb F_2^2\setminus\{0\}$, $h=\mathbf 1_N$. Suppose $\tau_3(3)=5$ and $V\supseteq U$ is the span of five stabilizer states. Then: (F1) no stabilizer state of $V$ is an eigenvector of a Hermitian Pauli on $P'$ with nonzero $X$-part; (F2) none is supported in $P'$ inside a set $\{0,y\}$; (F3) each has $P'$-support a line not through $0$ (Schmidt rank $2$, non-proportional columns) or all of $\mathbb F_2^2$ (Schmidt rank $4$, of the form $(\mathbb 1\otimes C)|\Phi\rangle$ with $C$ a two-qubit Clifford), and $V$ contains no product state; (F4) two non-proportional stabilizer states of $V$ span a plane meeting $U$ only in $0$, so the five terms lie over five distinct points of $\mathbb P(V/U)$; (F5) every stabilizer bra on $P'$ other than $\langle00|$ kills at most one stabilizer ray of $V$, at most one term has a line as $P'$-support, and at least four have full $P'$-support. Any three full-support terms, viewed as $4\times4$ matrices $M_j$, satisfy $M_3-\alpha M_1-\beta M_2=hf^T$ with $\alpha\beta\ne0$ and $0\ne f\in\mathbb C[N]$.

## Description

Reduction: minimal families are supported on odd strings of the pencil register ([[S33920]]). The parity map of [[S0326]] and $X\otimes X$ on $L$ give the four-qubit form, with $\mathrm{GL}_2(\mathbb F_2)$ acting on each side. (F1), (F2): Pauli projections and restrictions on $P'$ map $U$ onto a pencil of rank $4$ ($\sigma(3)=\tau_3(2)=4$, [[S33460]], [[S33623]]) and kill a line of $U$, so they cannot also kill a stabilizer state of $V$. (F4): a common point would give a two-term decomposition of $h\otimes f$; by [[S0317]] and [[S33120]](4), $f$ is then a stabilizer state on at most two points, and [[S0316]] contradicts (F1) or (F2). The residue is the round's wall (maximally entangled terms) in its smallest instance. It is a finite question, recorded as [[S33926]] with reduction [[S33928]].

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Proposition 43.5.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34071 (referee).
