---
id: S42164
aliases: [S42164]
kind: theorem
title: Ball-cover synthesis below 1.6415 T per qubit would give c_T > 0.014 (corrected constant)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-triorthogonal-completion
uses: [S0001, S0300, S42163]
assumes: [S42161]
concludes: [S41810]
related: [S41822, S42162]
proofs: [attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md]
referees: [attacks/auto-S41810-triorthogonal-completion/04-referee-S42163-S42164-c.md, attacks/auto-S41810-triorthogonal-completion/05-referee-S42163-S42164-d.md]
tags: [T-state, exponent, reduction]
statement_sha: b110c48b906f91bf
---

## Statement

If the answer to [[S42161]] is yes with some $\tau<1.6415$, then $c_T\ge0.02298134/\tau>0.014$, so [[S41810]] holds.

## Description

Corrected restatement of [[S42162]] (constant $0.02298134$ in place of the rounded-up $0.02298135$).

Let $\psi_K$ be as in [[S42161]]. Postselected stabilizer circuits send stabilizer states to scalar multiples of stabilizer states or to zero, so a decomposition of $|T\rangle^{\otimes n_K}$ into $\chi$ stabilizer states yields one of each summand of $\psi_K$, and $\chi(\psi_K)\le2^{o(K)}\chi(|T\rangle^{\otimes n_K})$. [[S42163]] gives $\chi(\psi_K)\ge2^{0.02298134K-O(\log K)}$. Dividing by $n_K=\tau K+o(K)$ and using that $c_T$ is a limit [[S0300]] gives $c_T\ge0.02298134/\tau$, and $0.02298134/1.6415>0.0140002$.

## Evidence

Corollary in `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md`.

## History

- 2026-12-02 Restated by agent D after the Gap verdicts on [[S42162]]; awaiting two new referees.
- 2026-12-02 referees C and D (`attacks/auto-S41810-triorthogonal-completion/04-referee-S42163-S42164-c.md`, `attacks/auto-S41810-triorthogonal-completion/05-referee-S42163-S42164-d.md`), independent: Correct (subsequence argument via [[S0300]], monotonicity of $\chi(T^{\otimes n})$ for unequal $n_{K,j}$, arithmetic $0.02298134/1.6415=0.01400020\ldots$). Refereed.
