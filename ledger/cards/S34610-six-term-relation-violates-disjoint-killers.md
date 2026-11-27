---
id: S34610
aliases: [S34610]
kind: lemma
title: the six-Clifford relation of S34436 for h delta_y^T has two terms with a common stabilizer of nonzero P-X-part, so it violates the disjoint-killer property S34435(e)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34071, S34436]
related: [S34435, S34431, S34072, S34438]
proofs: [attacks/round52-first-rungs/64-referee-58.md]
referees: []
superseded_by:
tags: [pencil, calibration, entangled-terms, Clifford]
lean:
statement_sha: a73d951635856b7e
---

## Statement

On two qubits $L'$ and two qubits $P'$, with $h=\mathbf 1_{\mathbb F_2^2\setminus0}$, $T_2=(H\otimes H)\mathrm{CNOT}_{1\to2}$, $T_3=D(H\otimes H)D\,\mathrm{CNOT}_{2\to1}$, $D=\mathrm{diag}(-1,1,1,1)$, and every $y\in\mathbb F_2^2$,
$$h\,\delta_y^T=(H\otimes H)X^y+\mathrm{CNOT}_{1\to2}X^y+(H\otimes H)T_3X^y-\tfrac12\big(X^y+T_2X^y+T_3X^y\big),$$
the six matrices on the right are pairwise non-proportional Clifford unitaries, and the stabilizer states $\sum_{x,y'}M(x,y')|x\rangle_{L'}|y'\rangle_{P'}$ with $M=X^y$ and $M=\mathrm{CNOT}_{1\to2}X^y$ are both fixed by $X_2\otimes X_2$ (the Pauli $X$ on the second qubit of $L'$ and of $P'$).

## Description

This is the explicit form of the six-term relation of [[S34436]], built from line 54's identity $\mathbb 1+T_2+T_3=2|00\rangle\langle00|$ with $h=2|{+}{+}\rangle-|00\rangle$, $|00\rangle\langle y|=|00\rangle\langle00|X^y$ and $|{+}{+}\rangle\langle y|=(H\otimes H)|00\rangle\langle y|$, using $(H\otimes H)T_2=\mathrm{CNOT}_{1\to2}$. The states with matrices $X^y$ and $\mathrm{CNOT}_{1\to2}X^y$ are $\sum_{y'}|y'+y\rangle|y'\rangle$ and $\sum_{y'}|A(y'+y)\rangle|y'\rangle$ with $A$ the CNOT map on $\mathbb F_2^2$; $A$ fixes $u=(0,1)$, so $X^u\otimes X^u$ fixes both. Lifted to $W_3\otimes\mathbb C^\ell_{(1)}$ by the reduction of [[S34071]] (Cliffords and constant qubits), $X_2$ on $P'$ becomes $X_1X_3$ on $P$ restricted to the odd strings ($e_1\leftrightarrow e_3$, $e_2\leftrightarrow111$). So the two lifted terms share a stabilizer element with nonzero $P$-$X$-part, and the drop-2 map $\Phi_g$ of [[S34431]] kills both. By [[S34435]](e) this relation cannot occur among the terms of a minimal family at a $+1$ step of $\tau_3$.

Meaning: [[S34436]] refutes only relation statements that ignore the disjointness of drop-2 killers. Whether some relation of at most $\dim V/U+1$ hard terms compatible with (b)-(e) of [[S34435]] exists is open; that is the form a relation-based proof of the $+2$ step (or of [[S34437]]) would have to exclude. Only this one natural choice of Cliffords in the construction is checked here.

## Evidence

`attacks/round52-first-rungs/64-referee-58.md`, Section 4 (S34436). Column check of the identity at $y=00$ there; general $y$ by right multiplication with $X^y$.

## History

- 2026-11-22 created in round 52 by referee line 64 (check of line 58).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
