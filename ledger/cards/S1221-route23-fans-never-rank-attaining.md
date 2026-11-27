---
id: S1221
aliases: [S1221]
kind: theorem
title: route 23's fan chains carry no rank-attaining 0/1 vector - chi(t) <= M - 1 for every 0/1 vector (answers S1063 for that family)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0180, S0373, S1060, S1062, S1220]
related: [S0925, S1063, S1222, S0627]
proofs: [attacks/round29-depth/31-fan-rank.md]
referees: [attacks/round29-depth/34-referee-31.md]
superseded_by:
tags: [chain, 0/1-target, rank-attaining, exact, round29]
lean:
statement_sha: 2469562118db6aa9
---

## Statement

Let $V$ be a span from route 23's fan family ([[S1062]](b), builder `scripts/r29_23_fan.py`): two strands, $L\ge1$ levels, half steps at levels $1,\dots,L-1$; at level $L-1$ each strand flat is split by repeated halving into $s=2^h$ cosets, each protruding to a leaf flat on which $u'=e(-1)^{\ell_1\ell_2+\ell_3}$. Here $M=\dim V=4L-2+4s$. Every $t\in V\cap\{0,1\}^{2^n}$ satisfies $\chi(t)\le M-(2L-1)$ if $s\ge2$, and $\chi(t)\le M-1$ if $s=1$ and $L\ge2$. If $s=L=1$ and the root space is $\mathbb F_2^5$ ($m=5$, the $M=6$ instance on $6$ qubits; the builder makes the root quadric $q_0=\ell_0\ell_1+\ell_2$ with $\ell_0,\ell_1,\ell_2$ independent, so both root flats and both leaves are $3$-flats), then $\chi(t)\le M-1=5$; for $s=L=1$ and $m\ge6$ nothing is claimed. In particular no $0/1$ vector of a span covered by these bounds is rank-attaining. The three $M=6$ spans of `scripts/r29_31_inst.py 5 1 2 1 3 7 h` contain $32$ vectors with $e^{\min}(V,t)=4$. For the $16$ of them that route 23's bounds leave open ($\min(\mathrm{UB16},\mathrm{DP})=6$), the level slices have $\chi(a)=2$ and $\chi(b)=3$, and $3\le\chi(t)\le5$. The other $16$ have $\chi(a)\le1$, $\chi(b)=3$ and $3\le\chi(t)\le4$.

## Description

For $s\ge2$ the two cosets of the last halving are parallel siblings, a perfect parallel pairing, so [[S1220]] gives $u=0$. For $s=1$, $L\ge2$ one has $u\le2<2L-1=\#\mathrm{spine}$. For $s=L=1$ the leaves are $3$-flats $T_1,T_2$ whose direction spaces share a $2$-dimensional subspace (the two root flats of the quadric $Z_0=F_1\sqcup F_2$ do). A half-block leaf pattern is then a frame $Y_j$, whose six differences are $\vec T_j\setminus\{0,\sigma_j\}$, so some common direction $d\ne\sigma_1,\sigma_2$ exists. The two lines of direction $d$, one in each frame, form a $2$-flat, which gives $\chi(b)\le3$. The level-$0$ slice $a$ is constant on $N_0,F_1,F_2$, and $N_0$, $Z_0=F_1\sqcup F_2$ and each complement $\mathbb F_2^5\setminus F_j$ need at most two flat indicators (for example $\mathbf 1_{N_0}=\mathbf 1_{\{\ell_0=0,\ell_2=1\}}+\mathbf 1_{\{\ell_0=1,\ell_2=\ell_1+1\}}$), so $\chi(a)\le2$. Hence $\chi(t)\le\chi(a)+\chi(b)\le5$. Lower bounds: $\chi(b)\ge3$ by testing the three rank-$2$ shapes of [[S0180]] against all $2451$ flats of $\mathbb F_2^5$, and $\chi(t)\ge\chi(b)$ by restriction ([[S0373]](1)). [[S0180]] is stated over $\mathbb Q(i)$ and $\chi$ over $\mathbb C$; for $0/1$ targets the same three shapes are the only rank-$2$ forms over $\mathbb C$, because a value $1$ forces the coefficient into $\mu_4$ (referee re-derivation, `attacks/round29-depth/34-referee-31.md` Section 3). This removes route 23's obstruction to [[S0925]] (M = 6, 10, 22). The exact value of $\chi(t)$ at $M=6$ ($3$, $4$ or $5$) is left open.

## Evidence

- `attacks/round29-depth/31-fan-rank.md` Sections 1 to 6.
- `uv run --with numpy python -W ignore scripts/r29_31_ub_main.py attacks/round29-depth/data/r29_31_M6.json 1000 all`: explicit $\le5$-term decompositions of every $0/1$ vector at $M=6$, verified exactly.
- `uv run --with numpy python scripts/r29_31_chib.py attacks/round29-depth/data/r29_31_M6.json`: $\chi(a)=2$, $\chi(b)\ge3$.
- `uv run --with numpy python -W ignore scripts/r29_31_pair.py attacks/round29-depth/data/r29_31_M10.json q 4`: every $0/1$ vector at $M=10$ has $\le9$ terms.
- Watchdog runs `scripts/r29_31_inst.py 8 2 2 4 16 29 h ...` and `scripts/r29_31_pair.py .../r29_31_M22.json q 2 deep` (logs `attacks/round29-depth/logs/r29_31_inst.log`, `r29_31_pair_M22.log`): every not-excluded full-depth vector at $M=22$ (11 spans) has $16$ to $19$ terms (bound $19=M-3$).
- Referee (round 29 route 34), independent exact code: `uv run --with numpy python scripts/r29_34_m6.py attacks/round29-depth/data/r29_31_M6.json` recomputes $|\Sigma(V)|=6$, $a_{\max}=4$ and all $0/1$ vectors ($32$ of depth $4$; the $16$ with non-flat $a$ are route 31's list). It also gives explicit verified decompositions with $\le5$ terms, $\chi(a)=2$, and no rank-$2$ form for $b$. `scripts/r29_34_m10.py` on `r29_31_M10.json` gives every $0/1$ vector $\le9$ by the bare Theorem 2.1 scheme. The watchdog run of `scripts/r29_34_gen.py` on `r29_31_M22.json all` (log `attacks/round29-depth/logs/r29_34_gen_M22_all.log`) covers all $32193$ dumped $0/1$ vectors, excluded ones included, with $\le19$ and $0$ failures. That enumeration is route 16's search, whose completeness is not certified.

## History

- 2026-10-10 created in round 29 by route 31.
- 2026-10-10 refereed Correct after fixes by round 29 route 34 (`attacks/round29-depth/34-referee-31.md` Sections 3, 4): all three cases re-derived (sibling pairs from the last halving; $u\le2$; the line merge with $\vec F_1\cap\vec F_2=\ker\ell_0\cap\ker\ell_1\cap\ker\ell_2$), and the $M=6$ and $M=10$ instances re-verified with independent exact code. Fixes before first build: (1) the Statement said "For all $16$ vectors of the three $M=6$ spans with $e^{\min}(V,t)=4$: $\chi(a)=2$ and $\chi(b)=3$ for the two level slices, and $3\le\chi(t)\le5$." There are $32$ such vectors, and the $16$ meant are route 23's not-excluded ones. New text: the last three sentences of the Statement. (2) Old: "and $\chi(t)\le M-1$ if $s=1$; for $s=1$, $L=1$ this requires the root space $\mathbb F_2^5$ (...) (so that both root flats and both leaves are $3$-flats). In particular no $0/1$ vector of such a span is rank-attaining." New: the $s=1$, $L\ge2$ and $s=L=1$, $m=5$ cases stated separately, with no claim for $m\ge6$. (3) Description: the reason for $\chi(a)\le2$, and the over-$\mathbb C$ remark. (4) Evidence: "every full-depth vector" became "every not-excluded full-depth vector". (5) `uses` gained S0100 and S1062. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
