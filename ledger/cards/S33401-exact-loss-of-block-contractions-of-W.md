---
id: S33401
aliases: [S33401]
kind: lemma
title: exact loss of block contractions of W_m - lossless block bras are one-qubit bras, full-support two-qubit bras, and at even m line bras on two qubits and generic three-qubit bras
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33400]
related: [S33311, S33402, S33315]
proofs: [attacks/round52-first-rungs/24-referee-16.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, technique]
lean:
statement_sha: f165d728cbb6e86f
---

## Statement

Let $m\ge t\ge1$, $B$ a set of $t$ of the $m$ qubits, $\beta$ a stabilizer state on $B$ with $\beta(0)\ne0$, and $\gamma=\langle\beta|W_B\rangle/\overline{\beta(0)}$ (with $W_B=\mathbf 1_{E_B}$). Then $\chi\big((\langle\beta|_B\otimes\mathbb 1)\mathbf 1_{E_m}\big)=\chi(\psi_{m-t,\gamma})$, so the loss $\ell^*=\lceil m/2\rceil-\chi(\psi_{m-t,\gamma})$ equals $\lceil\frac m2\rceil-\lceil\frac{m-t}2\rceil$ if $\gamma=0$, $\lceil\frac m2\rceil-\lfloor\frac{m-t}2\rfloor-1$ if $\gamma\in\{\pm1,\pm i\}$, and $\lceil\frac m2\rceil-\lceil\frac{m-t}2\rceil-1$ otherwise. In particular $\ell^*\le0$ exactly in the cases: $t=1$ with $\beta\ne|0\rangle$; $t=1$, $\beta=|0\rangle$, $m$ even; $t=2$, $\beta$ of full support with $\beta(01)\ne-\beta(10)$; $t=2$, $\beta$ supported on $\{00,01\}$ or $\{00,10\}$, $m$ even; $t=3$, $m$ even, $\gamma\notin\{0,\pm1,\pm i\}$. In all other cases $\ell^*\ge1$.

## Description

Corrects the reading of [[S33311]]: its $\ell$ is an upper bound on the loss, sharp only when $\gamma\in\{0,\pm1,\pm i\}$ or $m-t$ is even, because the rank formula of [[S33400]] jumps by one for other $\gamma$ at odd $m-t$. So the title of [[S33311]] ("only blocks of size 1, or 2 at even m, are lossless") and its Description ("blocks of size 3 lose one term each") are false. Smallest counterexamples: $m=4$, $\beta=|{+}{+}{+}\rangle$ ($\gamma=3$, image $\propto3|0\rangle+|1\rangle$ of rank $2$); $m=3$, $\beta=|{+}{+}\rangle$ ($\gamma=2$). The image of $W_m$ is $\overline{\beta(0)}W_{\bar B}+\langle\beta|W_B\rangle|0_{\bar B}\rangle$. By $(\ast)$, a lossless bra kills at most $e$ terms of a decomposition of excess $e$ ([[S33402]]). All these bras act on at most $3$ qubits, so the barrier [[S33315]] still applies to them. For $t\ge4$, $\ell^*\ge\lfloor t/2\rfloor-1$.

## Evidence

`attacks/round52-first-rungs/24-referee-16.md`, Section 3.3.

## History

- 2026-11-21 created in round 52 (wave 2b) by referee line 24, as a fix to [[S33311]].
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
