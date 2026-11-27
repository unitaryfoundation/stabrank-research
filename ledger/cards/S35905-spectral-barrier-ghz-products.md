---
id: S35905
aliases: [S35905]
kind: proposition
title: spectral barrier - GHZ_m (x) GHZ_m has the cut ranks of W_m (x) W_m at every cut and its spectra at doubly balanced cuts, |0^n> + |1^n> + |+^n> has the cut ranks of D^n_2, so the operator picture on spectral data proves at most 1 and 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35900, S35901, S35902, S35903, S35906, S0339, S1125]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [barrier, operator-picture, W-state, Dicke, second-layer, round54]
lean:
statement_sha: 20b6d65131fdb5bb
---

## Statement

Let $\mathrm{GHZ}_m=(|0^m\rangle+|1^m\rangle)/\sqrt2$ and $\psi_3=|0^n\rangle+|1^n\rangle+|+\rangle^{\otimes n}$ ($n\ge4$). (1) For every bipartition $S|S^c$ of $A\cup B$ ($|A|=|B|=m\ge2$), $W_m\otimes W_m$ and $\mathrm{GHZ}_m\otimes\mathrm{GHZ}_m$ have equal Schmidt rank across $S|S^c$. They have equal Schmidt coefficients whenever $m$ is even and $|S\cap A|,|S\cap B|\in\{0,m/2,m\}$. (2) For every bipartition of $[n]$, $D^n_2$ and $\psi_3$ have equal Schmidt rank, and $\chi(\psi_3)\le3$. (3) Consequently every function $F$ of the cut-rank profile with $F(v)\le\chi(v)$ for all vectors $v$ has $F(W_m\otimes W_m)\le1$ and $F(D^n_2)\le3$. The same holds for $F$ depending only on the Schmidt spectra at the cuts of (1), evaluated at $W_m\otimes W_m$.

## Description

The barrier of round 54 line 04, task (3). The inequalities of [[S35900]], [[S35901]] and [[S35902]] constrain a decomposition of $v$ only through the ranks or stable ranks of $v$ at the cuts used. They are all satisfied by the one-term decomposition $\{\mathrm{GHZ}_m\otimes\mathrm{GHZ}_m\}$, resp. the three product terms of $\psi_3$, of a vector with the same data. So the operator picture proves nothing beyond these constants unless it is fed non-spectral target data. The cheapest such data is the $W$-rows, and with them one gets [[S35903]], which works exactly on decompositions without wall terms. Off the doubly balanced cuts $W_m\otimes W_m$ has smaller stable rank than $\mathrm{GHZ}_m^{\otimes2}$, by a factor at most $2$ per side.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.4, Proposition 6.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
