---
id: S4478
aliases: [S4478]
kind: proposition
title: The symbol identity at depth n has a solution of size 6 on six qubits, below the 2^(n/2) of the group-algebra heuristic
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4470]
assumes: []
concludes: []
related: [S4374, S1485]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T06.md]
superseded_by:
tags: [round39, full-support, symbol, pfaffian, barrier]
lean:
statement_sha: ab9eaaaa00a32a42
---

## Statement

Let $\Lambda$ and $\sigma$ be as in S4470 with $n=6$. For $S$ symmetric $3\times3$ over $\mathbb F_2$ let $\Omega_S=\sigma((-1)^{\sum_{j,k\le3}S_{jk}x_jx_{3+k}})$. Then $\sum_S\Omega_S=u_1\cdots u_6$, the sum running over the six matrices $\mathrm{diag}(1,1,0)$, $\mathrm{diag}(1,0,1)$, $\mathrm{diag}(0,1,1)$, $X$, $Y$, $X+Y$, with $X$ having rows $(1,1,1),(1,1,0),(1,0,0)$ and $Y$ rows $(0,1,0),(1,1,1),(0,1,1)$. Consequently, for $n=6t$ the identity $\sum_{l\in I}\sigma(\phi_l)=u_1\cdots u_n$ has a solution with $|I|=6^t=2^{0.430\ldots n}$.

## Description

The coefficient of $\Omega_S$ on a monomial with index sets $T\subseteq\{1,2,3\}$, $T'\subseteq\{4,5,6\}$ is the minor $\det S_{T,T'}$ modulo 2, and is $0$ if $|T|\ne|T'|$. The six matrices sum to $0$, the adjugates of the first three sum to the identity, and those of $X$, $Y$, $X+Y$, which are the inverses, sum to the identity too; exactly three determinants are $1$. So the symbol of S4374, S4470 cannot give $|I|\ge2^{n/2}$ for a decomposition of depth $n$, even though $\sum_I\sigma(\phi_l)=u_1\cdots u_n$ looks like membership in a power of the augmentation ideal. Whether this solution lifts to a decomposition of $\delta_0$ is not settled. For depth above $n$ the identity is homogeneous and has solutions of size 4.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 6.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T06.md`): Correct. All six matrices, inverses and adjugates recomputed: sums $0$, minors sum $0$, three determinants $1$. Tensor power by multiplicativity of $\sigma$; $\log_26/6=0.4308$. |
- 2026-10-31 S4532 gives an actual decomposition of $\delta_0$ on six qubits with 7 phases, so the size-6 symbol solution is one term below a real decomposition.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
