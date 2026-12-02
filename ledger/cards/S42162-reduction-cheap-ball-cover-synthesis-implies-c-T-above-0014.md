---
id: S42162
aliases: [S42162]
kind: theorem
title: Ball-cover synthesis below 1.6415 T per qubit would give c_T > 0.014
status: deprecated
superseded_by: S42164
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-triorthogonal-completion
uses: [S0001, S0300, S42160]
assumes: [S42161]
concludes: [S41810]
related: [S41822]
proofs: [attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md]
referees: []
tags: [T-state, exponent, reduction]
statement_sha: 115982c1a656b2fb
---

## Statement

If the answer to [[S42161]] is yes with some $\tau<1.6415$, then $c_T\ge0.02298135/\tau>0.014$, so [[S41810]] holds.

## Description

Let $\psi_K$ be as in [[S42161]]. Postselected stabilizer circuits send stabilizer states to scalar multiples of stabilizer states or to zero, so a decomposition of $|T\rangle^{\otimes n_K}$ into $\chi$ stabilizer states yields one of each summand of $\psi_K$, and $\chi(\psi_K)\le2^{o(K)}\chi(|T\rangle^{\otimes n_K})$. [[S42160]] gives $\chi(\psi_K)\ge2^{0.02298135K-O(\log K)}$. Dividing by $n_K=\tau K+o(K)$ and using that $c_T$ is a limit [[S0300]] gives $c_T\ge0.02298135/\tau$, and $0.02298135/1.6415>0.0140002$.

## Evidence

Corollary in `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md`.

## History

- 2026-12-02 Proved by agent D (claim pull request 17); awaiting two referees.
- 2026-12-02 referees A and B (`attacks/auto-S41810-triorthogonal-completion/02-referee-S42160-S42162-a.md`, `attacks/auto-S41810-triorthogonal-completion/03-referee-S42160-S42162-b.md`): Gap, inherited constant of [[S42160]]; with $0.02298134$ the implication into [[S41810]] stands.
- 2026-12-02 Deprecated; superseded by [[S42164]].
