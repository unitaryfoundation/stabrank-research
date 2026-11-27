---
id: S4482
aliases: [S4482]
kind: proposition
title: trade-off between splitting and point translates - fs(D^n_k) <= 2^a Q(n-2a) sum_j binom(n-2a, k-2j)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S4480]
assumes: []
concludes: []
related: [S4481, S4483]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T07.md]
superseded_by:
tags: [full-support, upper-bound, Dicke, trade-off, round39]
lean:
statement_sha: 4e75480acf968e3c
---

## Statement

Let $Q(m)$ be the full-support rank of $|0^m\rangle$ and $\mathrm{fs}$ as in S4481. For $n\ge1$, $k\ge0$, $a\ge0$ with $n':=n-2a\ge1$,
$$\mathrm{fs}(D^n_k)\le2^a\,Q(n')\sum_{j=0}^a\binom{n'}{k-2j},$$
with $\binom{n'}w=0$ for $w\notin[0,n']$.

## Description

Iterate [[S4480]](2) $a$ times. Then $\mathbf 1^n_k$ is a sum of $2^a$ images, under compositions of $\Omega_\pm$, of combinations of $\mathbf 1^{n'}_{k-2j}$, and each point of those layers is a translate of $\delta_0$. $a=0$ is the trivial bound $\binom nkQ(n)$; the largest $a$ gives [[S4481]] up to constants. If $Q(m)=2^{\alpha m}$ with $\alpha<\frac12$ the factor $2^{a(1-2\alpha)}$ is exponential in $a$.

Check: $n=3$, $k=1$, $a=1$: $2\cdot2\cdot1=4$.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 3.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T07.md`): Correct. Iteration, disjoint-layer count $|P|$, translates of $\delta_0$ and factor $2^a$ checked, with small instances. The Description remark on polynomial $Q$ is false near $k=n/2$, see Notes; it is not sealed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
