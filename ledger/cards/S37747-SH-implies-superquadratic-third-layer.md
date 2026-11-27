---
id: S37747
aliases: [S37747]
kind: theorem
title: reduction - SH(theta) (S37746) gives chi(W_m^(x)3) >= (c_0/4) m^(1+theta), hence for theta > 1 chi(D^n_3) >= n^(2+eps) for every eps < theta - 1, i.e. S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S35821]
assumes: [S37746]
concludes: [S0622]
related: [S0023, S0623, S37741]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: [attacks/round57-layer-three/07-referee-03.md]
superseded_by:
tags: [third-layer, W-state, reduction]
lean:
statement_sha: 8e3c36028c24c186
---

## Statement

If SH$(\theta)$ of S37746 holds with constants $c_0,m_0$, then $\chi(W_m\otimes W_m\otimes W_m)\ge\frac{c_0}4m^{1+\theta}$ for all $m\ge m_0$. If moreover $\theta>1$, then for every $\epsilon<\theta-1$, $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$.

## Description

Descent from shape $(m,m,m)$: at each stage an optimal decomposition, the Pauli of SH in some block, and the R5 move in that block ([[S35821]]; its proof uses only that the target vanishes where that block has two ones) remove two coordinates of the block at a cost of $c_0m^\theta$ terms; until a block falls below $\lceil m/2\rceil$ there are at least $m/4$ stages, all at shapes in the window of SH. Transfer: the projectors $\frac12(I-Z_{A_j})$ on three blocks of size $m$ map $D^{3m}_3$ to $W_m^{\otimes3}$, and $\chi(D^n_3)$ is nondecreasing in $n$. The conclusion is [[S0622]] at layer $3$, which gives [[S0023]] by [[S0623]].

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.7 (Theorem SH).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
