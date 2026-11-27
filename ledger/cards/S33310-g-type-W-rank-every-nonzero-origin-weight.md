---
id: S33310
aliases: [S33310]
kind: lemma
title: chi(gamma delta_0 + 1_{E_n}) >= floor(n/2) + 1 for every nonzero gamma
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0031]
related: [S0311, S33311, S33312]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, lower-bound, exact-values]
lean:
statement_sha: 4496c0924bee36e7
---

## Statement

For every $n\ge0$ and every $\gamma\in\mathbb C\setminus\{0\}$, the vector $\psi_{n,\gamma}=\gamma\delta_0+\mathbf 1_{E_n}$ on $n$ qubits ($E_n$ the weight-one strings) satisfies $\chi(\psi_{n,\gamma})\ge\lfloor n/2\rfloor+1$, with equality for $\gamma\in\{\pm1,\pm i\}$.

## Description

The $\gamma=1$ case is $\chi(g_n)=\lfloor n/2\rfloor+1$ from the proof of [[S0030]]; for $\gamma=0$ the value is $\lceil n/2\rceil$. So any nonzero weight at the origin costs one term at even $n$, uniformly in $\gamma$. Proof: the induction of the W theorem run on $\psi_{n,\gamma}$; the projection-separation lemma [[S0031]] with the computational Lagrangian, the slice $x_n=0$ of the projected vector is $\frac12(\gamma\delta_0+\mathbf 1_{E_{n-1}}+\epsilon\theta\delta_{\bar a})$, and the three branches ($\bar a=0$ via the odd-hyperplane reduction, $\bar a=e_k$ and $|\bar a|\ge2$ via one restriction that keeps $\gamma$) give $\lfloor n/2\rfloor$. The weighted bound [[S0311]] gives only $\lceil n/2\rceil$. Used to make one- and two-qubit contractions of $W_m$ lossless ([[S33311]]).

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Section 1.2 (Lemma 1).

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
