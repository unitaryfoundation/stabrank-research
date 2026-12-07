---
id: S46467
aliases: [S46467]
kind: proposition
title: barrier - symmetrising V_1 + V_2 cannot prove mixed LOWCAP: one X-basis product state has symmetrised capture Theta(n^(-1/2)) while its true capture with any near-symmetric span is 2^(-Omega(n))
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46462]
related: [S46465, S46260, S46300, S44260]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#07-referee-s46467]
superseded_by:
tags: [T-state, capture, symmetric-subspace, barrier]
lean:
statement_sha: 1d2004a53a36cda6
---

## Statement

Let $F=\cos^2(\pi/8)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_W=\|P_Wt_n\|^2$, and let $\Pi$ be the projector onto the symmetric subspace. Let $m=\lfloor(1-F)n\rfloor$ and $s=|+\rangle^{\otimes(n-m)}|-\rangle^{\otimes m}$. Then
1. for every subspace $V_1$, $\mathrm{cap}_{\Pi(V_1+\mathbb Cs)}\ge\mathrm{cap}_{\Pi\mathbb Cs}=\binom nmF^{n-m}(1-F)^m=\Theta(n^{-1/2})$;
2. for $n\ge300$ and $V_1$ spanned by stabilizer states of defect at most $n/240$ ([[S46460]]), $\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$.

## Description

**Why it is a barrier.** The bound $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}$ used in [[S46260]] cannot prove [[S46465]] for any $k\ge1$, even with $V_1=0$. Young-subgroup symmetrisation ([[S46300]]) has the same defect: a term that is not near-symmetric on the blocks loses a product of binomials. That remark is not refereed.

**Proof** (`README.md#01-agent-mixed`, Proposition 4.1).
- Part 1: $\Pi s=\binom nm^{-1/2}D^X_m$ (Prop. 3.8 of `attacks/auto-S44260-lowcap/README.md#03-agent-enumerators`), monotonicity, and the local limit theorem at $m$, where $|m-n(1-F)|<1$.
- Part 2: [[S46462]] part 2.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192).
- 2026-12-07 refereed by a fresh-context referee (`07-referee-S46467.md`): Correct. One wording fix (T1: the binomial point is $m$, not the mode), applied. Status refereed.
