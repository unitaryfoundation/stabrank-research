---
id: S4518
aliases: [S4518]
kind: theorem
title: Any ceil(n/2) phases have a common orthogonal phase, so fs(|0^n>) >= ceil(n/2) + 1 for complex phases
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4510, S2303]
assumes: []
concludes: []
related: [S3444, S2385, S2324, S4515, S4517]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T14.md]
superseded_by:
tags: [full-support, linear-bound, orthogonal-phase, round39]
lean:
statement_sha: 0d198c8515ae8c38
---

## Statement

Let $n\ge1$ and $\phi_1,\dots,\phi_r$ be phases on $\mathbb F_2^n$ with $r\le\lceil n/2\rceil$. There is a phase $\psi$ with $\psi(0)=1$ and $\sum_x\overline{\psi(x)}\phi_j(x)=0$ for all $j$. Consequently $\mathrm{fs}(|0^n\rangle)\ge\lceil n/2\rceil+1$.

## Description

This gives for $\mu_4$ phases the constant that S3444 has for real phases, against $\lceil n/3\rceil+1$ in the complex clause of S3444. It matters only for small $n$, below the crossing with $n^2/(32\log_2(2n))$. Equality at $n=1,2$.

Proof: choose independent $u_1,\dots,u_r$ with $u_i^T(\bar S_i+\bar S_j)u_j=0$ for $i<j$, one at a time; at step $j$ the conditions cut a subspace of dimension at least $n-j+1>j-1$. There is a symmetric $\bar H$ with $\bar Hu_j=\bar S_ju_j$ for all $j$. Then $\bar\psi\phi_j$ has $u_j$ in its radical, and a real character added to $\psi$ makes its value at each $u_j$ equal to $-1$, since the $u_j$ are independent. So the sum vanishes by translation by $u_j$. Pinning gives $\mathrm{fs}(D^n_k)\ge\lceil(n-k)/2\rceil+1$.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Theorem 6.1.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T14.md`): Correct. Step 1 dimension count, symmetric compatibility of $\bar H$, radical translation and character choice all hold for $r\le\lceil n/2\rceil$. Worked $n=3$ examples by hand; $n=1,2$ equality confirmed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
