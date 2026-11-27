---
id: S34433
aliases: [S34433]
kind: theorem
title: tau_3(l) >= ceil(3l/2) + 1 for l >= 2; increments of tau_3 are 1 or 2, never two 1's in a row; Q-tau holds iff the density of +1 steps is below 1/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S34073, S34432]
related: [S33624, S33625, S33629, S33622, S0317, S34070, S34435]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, W-state, lower-bound, genericity]
lean:
statement_sha: f037b85138f0f01f
---

## Statement

$\tau_3(\ell)\ge\tau_3(\ell-2)+3$ for $\ell\ge2$, hence $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$ for $\ell\ge2$. The increments $\Delta_\ell=\tau_3(\ell)-\tau_3(\ell-1)$ lie in $\{1,2\}$ and no two consecutive ones equal $1$. The limit $\lambda_\tau=\lim_\ell\tau_3(\ell)/\ell$ exists, equals $2-d_1$ where $d_1=\lim_\ell\frac1\ell\#\{k\le\ell:\Delta_k=1\}$, and lies in $[\frac32,2]$; [[S33624]] holds if and only if $d_1<\frac12$.

## Description

[[S34432]] at $\phi=W_3$, with the base values $\tau_3(2)=4$ ([[S33623]]) and $\tau_3(3)=6$ ([[S34073]]). Exact for $\ell\le3$. New from $\ell=5$: $\tau_3(5)\ge9$, $\tau_3(6)\ge10$, $\tau_3(7)\ge12$, $\tau_3(8)\ge13$ (before: $\ell+3$). So $\chi(W_3\otimes\sum_it_i|e_i\rangle)-\ell\to\infty$ for $\mathbb Q(i)$-independent $t$. Increments are at most $2$ by subadditivity and at least $1$ by the $+1$ step. $\lambda_\tau$ exists by Fekete and equals the infimum. Limits of the result: via [[S33622]] it gives decompositions of $\psi_{3,3\ell}$ by $\mathrm{Sym}(3)^\ell$-invariant terms at least $\lceil3\ell/2\rceil+1$ terms, which is exactly the general bound of [[S0317]]. So R1, R2 and [[S33629]] are not touched. What is missing is the density statement $d_1<\frac12$; [[S34435]] describes what a $+1$ step would have to look like.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Corollary 58.4 and Section 58.6.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
