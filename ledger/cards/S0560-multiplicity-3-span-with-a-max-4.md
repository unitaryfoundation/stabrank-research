---
id: S0560
aliases: [S0560]
kind: computation
title: a multiplicity-3 basis of dimension 6 on 6 qubits spans a rigid V with a_max(V) = 4; the K <= 3 lattice lemma needs C >= 4
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0101, S0120, S0392, S0562]
related: [S0388, S0385, S0387, S0421, S0561]
proofs: [attacks/round28-amax/02-bounds.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [exact, 2-adic, lattice, multiplicity, chain, computer-assisted]
statement_sha: 1a4aa72c25ccb89c
---

## Statement

There is a stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^6}$ of dimension $6$ with a basis of stabilizer states of multiplicity $3$ (every point of $\mathbb F_2^6$ lies in at most three of the six supports) such that $V$ is rigid ([[S0120]], $|\Sigma(V)|=6$) and $a_{\max}(V)=4$; also one of dimension $8$ on $5$ qubits with multiplicity $3$, $|\Sigma(V)|=8$, $a_{\max}(V)=4$. Consequently the constant $C$ of the $K\le3$ lattice lemma [[S0388]], if it exists, satisfies $C\ge4$, and $A(6)\ge4$ ([[S0392]]) is attained with multiplicity $3$.

## Description

A two-level sign chain ([[S0562]]): a top pair $u,u'=(-1)^{q}\mathbf 1_{G}$ on $G=\mathbb F_2^4$ whose quadric $Z=\{q=0\}$ is partitioned into two $2$-flats $F_1,F_2$, pieces $B_j=\mathbf 1_{F_j\times0}+e_j\mathbf 1_{(F_j+c_j)\times1}$ with signs $e_j$, and last-level pieces $(-1)^{q_a}\mathbf 1_{(F_a+c_a)\times1}$. The virtual protrusion $w=\sum_jB_j-\mathbf 1_{Z\times0}$ lies in $V$ but is not a stabilizer state, which is exactly the hypothesis that fails in Prop 4.4 of round 26 route 02 ([[S0387]]). The target $t=\tfrac14(u+u')-\tfrac12(\sum_jB_j+\sum_au'_a)$ is integral of presented depth $4$, and since $V$ is rigid, $e^{\min}(V,t)=4$. The dimension-$8$ example is the explicit five-qubit construction of Computation 2.2 (Example 4.3 of round 26 with its last flat split into two points and a sign flip on one protruding point). Both values are exact ($\Sigma(V)$ enumerated completely, elementary divisors over $R$). Random searches over multiplicity-$3$ tuples (Computation 2.1) never see $a_{\max}\ge3$: the deep multiplicity-$3$ spans are chains.

## Evidence

`attacks/round28-amax/02-bounds.md` Computations 2.2 and 2.4; `scripts/r28_02_genchain.py 1` (variant 1: $M=8$, $|\Sigma|=8$, exponents $[0,\dots,0,4]$), `scripts/r28_02_chain.py 1 40 1 9 3` (two-level chains with $M=6$: $|\Sigma|=6$, exponents $[0,0,0,0,0,4]$, nine of the fifteen $M=6$ trials). Exact routines `scripts/r26_04_amax.py` and `scripts/r28_02_exact_support.py` (agree on all tests).

## History

- 2026-10-06 created and computed in round 28 by route 02.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): both examples recomputed with independent $\Sigma(V)$ and lattice code (`scripts/r28_06_route02.py`, logs `attacks/round28-amax/data/r28_06_scan_L1.log`). Correction: the two-level chains of `r28_02_chain.py 1 40 1 9 3` live on $5$ qubits ($m=4$, one level qubit), not $6$; the Statement on $6$ qubits holds by the trivial embedding $V\otimes\delta_0$ (same rays, multiplicity and lattices). Of the $24$ chains with $M=6$ in that run, $12$ (not $9$ of $15$) have $a_{\max}=4$; histogram identical to the route's.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
