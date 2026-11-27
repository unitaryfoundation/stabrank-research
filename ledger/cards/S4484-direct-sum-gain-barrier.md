---
id: S4484
aliases: [S4484]
kind: proposition
title: direct-sum barrier - a gain g over Q(n) gives chi(D^n_k) >= g and a decomposition of delta_0 with O(2^(n/2)/g) terms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S4481, S4483]
assumes: []
concludes: []
related: [S2107, S0622, S4485]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T07.md]
superseded_by:
tags: [full-support, barrier, direct-sum, Dicke, round39]
lean:
statement_sha: 87ccb4efb1aae134
---

## Statement

Let $Q(m)$ be the full-support rank of $|0^m\rangle$, $n\ge1$, $0\le k\le n$, $g>0$.

1. If $\mathrm{fs}(D^n_k)\ge g\,Q(n)$, then $\chi(D^n_k)\ge g$ and $Q(n)\le\frac32\cdot2^{\lceil n/2\rceil}/g$.
2. If $\mathrm{fs}(D^n_k)\ge g\,Q(n-k)$, then $Q(n-k)\le\frac32\cdot2^{\lceil n/2\rceil}/g$.
3. If $k$ is odd and $\mathrm{fs}(D^{2m}_k)\ge Q(2m-k)+g$, then $Q(2m-k)\le2^m-g$.

## Description

Immediate from [[S4481]](3) and [[S4483]]. A multiplicative direct-sum theorem for layers is at least as strong as the stabilizer-rank bound $\chi(D^n_k)\ge g$, and with $g>\frac32$ it constructs a decomposition of $\delta_0$ beating $2^{\lceil n/2\rceil}$. If $Q(m)\ge c\,2^{m/2}$, which is what [[S2107]] would give up to rounding, every gain over the pinning bound $Q(n-k)$ is at most $O(2^{k/2}/c)$.

It does not exclude a polynomial gain over $Q(n)$ below $\chi(D^n_k)$ when $Q$ is polynomial. There the only upper bound is $\chi(D^n_k)Q(n)$.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 4.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T07.md`): Correct. Three clauses are two-line consequences of S4483 and S4481(3). Constants hold in every case. Frontmatter `kind: corollary` is rejected by `build.py`, must become `proposition`. |
- 2026-10-31 Its last clause compares with $2^{n/2}$, which is not the best upper bound on $Q$: see S4532. The clause $\chi(D^n_k)\ge g$ is what matters.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
