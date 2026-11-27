---
id: S36475
aliases: [S36475]
kind: theorem
title: Conj UC unaligned cleaning - cancelling a nonzero constant on a flat at all points with two ones in I by stabilizer pieces of invariance codimension at least G needs omega(G) pieces
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36660]
assumes: []
concludes: []
related: [S36473, S36477, S36093, S36371, S36372, S36373, S35822, S36750]
proofs: [attacks/round55-beyond-linear/06-referee-01.md]
referees: [attacks/round55-beyond-linear/09-referee-UC.md]
superseded_by:
tags: [W-state, product, cleaning, alignment, G1, G2, second-layer]
lean:
statement_sha: 52442e79b20931dd
---

## Statement

There is a function $\nu:\mathbb N\to\mathbb N$ with $\nu(G)/G\to\infty$ such that the following holds. Let $C\subseteq\mathbb F_2^n$ be an affine subspace of dimension $D$, $I$ a set of coordinates with $\dim\pi_I(C)\ge\max(|I|/2,G)$, $\lambda\in\mathbb C\setminus\{0\}$, and $g_1,\dots,g_N$ functions $g_j=\psi_j\mathbf 1_{P_j}$ with $P_j\subseteq C$ affine subspaces and $\psi_j$ stabilizer phase functions on $P_j$ whose invariance spaces $\{v:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}$ have dimension at most $D-G$. If $\lambda+\sum_jc_jg_j=0$ at every point of $C$ with at least two ones in $I$, for some $c_j\in\mathbb C$, then $N\ge\nu(G)$.

## Description

The residual (C) of the gap trichotomy S36473, stated locally (no target, no optimality, no decomposition): a constant must be cleaned off the weight-$\ge2$ part of a flat without any strongly aligned piece. Known: with every piece of deficiency $\dim P_j-\dim\mathrm{Inv}\le\delta_0$, covering gives $N\ge2^{G-\delta_0-1}$ (S36473); with every piece spread (invariance dimension $\le\rho$), S36093 on a codimension-2 face gives $N\ge c_\rho D^2/\log D$ (NORM-BASED); with no middle piece, spread pieces drop out and the bounded-deficiency count applies to the rest. Open: pieces of large deficiency with intermediate invariance (the middle class G2, and partial sieves: phases of moderate rank on large subflats), mixed with sieve partners as in S36372. Together with S36476 it implies $\gamma(m,m)/m\to\infty$ (S36477). Not a restatement: no lower bound on stabilizer rank implies it (it has no target), and it is not vacuous for any known reason. A refutation would be a cheap cleaning by unaligned pieces, i.e. the G1 configuration an adversary at layer 2 needs at its top terms.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Sections 1.7 and 2.

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved by S36660 (round 55 referee 06), refereed in 09; kind changed from conjecture to theorem.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
