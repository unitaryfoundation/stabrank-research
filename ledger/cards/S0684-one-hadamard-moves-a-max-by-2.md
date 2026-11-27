---
id: S0684
aliases: [S0684]
kind: proposition
title: one Hadamard moves a_max by at most 2; a_max(V) <= 2 h_0(V), h_0 the Hadamard count of a trivialising Clifford
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100]
assumes: []
concludes: []
related: [S0685, S0686, S0546, S0681]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md, "literature: Bravyi-Maslov, Hadamard-free circuits expose the structure of the Clifford group, arXiv:2003.09412"]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, 2-adic, qubits, Clifford, hadamard]
lean:
statement_sha: b3cfed3ae507e5b9
---

## Statement

For every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ and every qubit $j$, with $H_j$ the unnormalised Hadamard on qubit $j$ (entries $\pm1$): $|a_{\max}(H_jV)-a_{\max}(V)|\le2$. Monomial Cliffords (affine permutations times diagonal Clifford phases) preserve $a_{\max}$. Hence for a Clifford $C$ written with $h(C)$ single-qubit Hadamards and monomial Cliffords, $|a_{\max}(CV)-a_{\max}(V)|\le2h(C)$, and with $h_0(V)=\min\{h(C):a_{\max}(CV)=0\}$ ($\infty$ if no Clifford makes $V$ lattice-trivial): $a_{\max}(V)\le2h_0(V)$. Every Clifford has $h(C)\le n$ (Bravyi-Maslov normal form), so $h_0(V)<\infty$ implies $a_{\max}(V)\le2n$.

## Description

$H_j$ maps $R^{2^n}$ into itself and $H_j^2=2$. A stabilizer state goes to $c\hat s$ with $c\in R$ ($\hat s$ has unit entries), so $H_jL_S(V)\subseteq L_S(H_jV)$; for $t'\in L_{H_jV}$, $2H_j^{-1}t'\in L_V$, giving $\varpi^{a_{\max}(V)+2}t'\in L_S(H_jV)$. Tight: one Hadamard on $V_4$ gives exactly $2$, two give $0$, so $h_0(V_4)=2$ and $a_{\max}=2h_0$; $h_0(R_3)=2$, $h_0$ of route 03's two-strand chain at $L=1$ is $2$. This is the one bound in this project in which qubits and depth meet at a fixed exchange rate (two units of depth per Hadamard). Bravyi-Maslov: arXiv:2003.09412, every Clifford is $F_1HSF_2$ with $F_i$ Hadamard-free and $H$ one layer of Hadamards.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Proposition 3.1, Definition 3.2, Corollary 3.3, Computation 3.4 (`scripts/r29_04_hadamard.py`, `scripts/r29_04_hcount.py`). Exact recheck (route 14): `uv run --with numpy python scripts/r29_14_check.py had` (Gaussian-integer Hadamards, every image asserted to be a ray): single Hadamards give $2$ on $V_4$ and $R_3$; $H_{\{0,3\}}V_4$, $H_{\{2,3\}}V_4$, $H_{\{0,2\}}R_3$, $H_{\{1,2\}}R_3$ are lattice-trivial.

Referee note (route 14) on normalisation: no $\sqrt2$ or $(1+i)^{-1}$ is needed. $H_js=c\hat s$ with $c\in\mathbb Z[i]$, $v(c)\in\{0,1,2\}$ (always one ray, never a sum), so $H_jL_S(V)\subseteq L_S(H_jV)$; the only loss is $H_j^{-1}=\frac12H_j$, i.e. $2L_{H_jV}\subseteq H_jL_V$, and $v(2)=2$ is the whole constant. It is sharp on $V_4$.

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct after fixes by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0684: lattice transport under $H_j$, valuation bookkeeping, monomial invariance and the Bravyi-Maslov count re-derived; literature pointer added to `proofs`). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
