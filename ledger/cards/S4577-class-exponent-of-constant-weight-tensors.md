---
id: S4577
aliases: [S4577]
kind: proposition
title: Tensor products of constant-weight maps have exact-spanning exponent h/log2(s) below 2.22, so they cannot push the universal capture exponent to 5/2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0039, S4570, S4572, S4574]
assumes: []
concludes: []
related: [S0067, S0044, S0046, S4532]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U09.md]
superseded_by:
tags: [round40, exponent, class-bound, delta-0, barrier]
lean:
statement_sha: 6cb1340375022de1
---

## Statement

Let a decomposition of $\delta_0$ on $h$ bits be a tensor product of factors, each of the form $\sum_j(-1)^{f_j}=(m-2k)+2k\delta_0$ for an $(h_i,m_i,k_i)$ map of S4570, with $s_i=m_i+1$, or $s_i=m_i$ if $m_i=2k_i$. Put $s=\prod_is_i$. Then $h/\log_2s<2.22$. In particular $s>2^{0.4h}$.

## Description

The exponent of this class lies between $6/\log_27>2.137$ and $2.22$. So in this class the universal exponent stays below $\frac52$, and S0046 is not blocked by it. Any decomposition with $s\le2^{0.4h}$ must be outside the class. By S4570 it needs integer coefficients with $\max|n_j|\ge2^{0.1h}$, by S4575 it needs $h\ge7$ if real. Whether one exists is open. On the data of route 53, $\log_2A(p)/\log_2p$ is largest at $p=7$, and the values $p=8,16$ give only $2.01$.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Corollary 1.2, Proposition 7.2.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U09.md`): Minor. All $h$ rechecked; the largest values are $2.211$ at $h=10$ and the bound $2.216$ at $h=12$. Repair: $s$ means $\prod_is_i$, the number of phases only when coordinates are distinct and nonzero. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
