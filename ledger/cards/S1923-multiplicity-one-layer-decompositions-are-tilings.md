---
id: S1923
aliases: [S1923]
kind: proposition
title: multiplicity-one layer decompositions are tilings of the layer by flats of dimension at most k, so M is at least C(n,k)/2^k
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0041]
related: [S1724, S1922, S1640, S0065]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [Dicke, geometry, multiplicity, lower-bound, round30]
statement_sha: 7f273e3030244ac3
---

## Statement

Every affine flat $A\subseteq\Lambda_k\subseteq\mathbb F_2^n$ has $\dim A\le k$. Hence if $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with all $b_l\ne0$ and the $A_l$ pairwise disjoint, then each $A_l\subseteq\Lambda_k$, $b_l\tau_l\equiv1$ on $A_l$, and $M\ge\binom nk/2^k$, with equality iff the $A_l$ are $k$-flats tiling $\Lambda_k$. For $k=2$ the $2$-flats inside $\Lambda_2$ are exactly the sets $\{e_a+e_b,e_b+e_c,e_c+e_d,e_d+e_a\}$ (4-cycles of $K_n$).

## Description

The baseline of the multiplicity scale. If $x_0+U\subseteq\Lambda_k$ and $0\ne u\in U$, $|x_0+u|=|x_0|$ forces $|u\cap\mathrm{supp}\,x_0|=|u|/2\ge1$, so restriction to the $k$ coordinates of $\mathrm{supp}\,x_0$ is injective on $U$. Disjoint pieces cannot cancel, so they lie in the layer with constant value $1$. Compare the general count [[S1724]]/[[S1922]] at $\mu=1$, which gives only $M\gtrsim n^{k-1}/\mathrm{polylog}$: at multiplicity one the truth is $N/2^k$. Pascal fibre decompositions with the $W$ pair tilings give $\mu=1$ with $M\approx N/2$; $C_4$-decompositions of $K_n$ (classically known for $n\equiv1\bmod8$, not re-checked here) give $M=N/4$ at $k=2$. So cancellation (multiplicity $\ge2$) is needed to go below $N/2^k$, e.g. $D^5_2$ ($M=N/5$).

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Proposition 1.5. The depth-0 optima with $\mu=1$ in route 08's complete lists ($D^4_2$: 3 of 6; $W_5$: 15 of 197; $W_6$: 15 of 827) are such tilings (`uv run --with numpy python scripts/r30_16_mu.py pkl attacks/round30-structure/logs/r30_08_M_6.pkl 6 layers`).

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct after fix by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 5). The Statement was corrected before the first build: "with the $A_l$ pairwise disjoint" became "with all $b_l\ne0$ and the $A_l$ pairwise disjoint" (a zero-coefficient piece may lie off the layer). Re-derived: the injectivity of restriction to $\mathrm{supp}\,x_0$, the count $N\le M2^k$ with its equality case, and the $4$-cycle description at $k=2$. Evidence re-checked with `scripts/r30_20_mu.py` (the $\mu=1$ optima of $D^4_2$, $W_5$, $W_6$ lie inside the target). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Injective restriction to $\mathrm{supp}\,x_0$, disjointness forcing $A_l\subseteq\Lambda_k$, the count, and even graphs with 4 edges being $C_4$. |
