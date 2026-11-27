---
id: S1545
aliases: [S1545]
kind: computation
title: V cap D^atoms for two-strand chains - one-ancilla value sets all have explicit decompositions below M (L<=3), two-ancilla value sets leave full-depth vectors unexcluded
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S1060, S1540, S1541]
assumes: []
concludes: []
related: [S1543, S1544, S1546, S1326, S1330]
proofs: [attacks/round29-depth/47-lossless-lifts.md, scripts/r29_47_vals.py]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [chain, contraction, lift, 0/1-target, computation, round29]
lean:
statement_sha: 965411833f8eaeb1
---

## Statement

For route 03's random non-degenerate two-strand chains ([[S0662]]): (1) for $D\in\{\{0,1,2\},\{0,1,i,1+i\}\}$ and $L=1,2,3$ ($3,2,2$ chains for each set), every $c\in V$ with all atom values in $D$ has an explicit stabilizer decomposition with at most $M-1$ terms, and at most $M-3$ terms at $L=3$; the sets have sizes $296,125,296$; $9542,11642$; $210977,68756$ (for $\{0,1,2\}$) and $783,255,783$; $35343,46655$; $1048575,283023$ (for $D_i$), and contain vectors of full depth $2L+2$. (2) For the two-ancilla marginal $\varphi=(1,1,1,1)$, $D=\{0,\dots,4\}$: at $L=1$ ($2$ chains) $1456$ and $236$ vectors, and at $L=2$ ($1$ chain) $39708$ vectors, including vectors with $e^{\min}(V,c)=2L+2$, have no decomposition below $M$ terms within the edge scheme; at $L=1$ the same holds for $\varphi=(1,1,1,-1),(1,1,i,i),(1,1,i,-i)$.

## Description

Exact enumeration (integer relation of $V$, meet in the middle over the two strands), exact depth by [[S1541]](1), and an upper bound on $\chi$ by an edge dynamic programme: root $A\mathbf 1_{G_0}+Bu^0$, block constants in $\{a+bi:|a|,|b|\le2\}$, glued pairs on the flats $\mathrm{supp}B^{k-1}_a$ and $\mathrm{supp}\,\sigma^{k-1}_a$ (each a single stabilizer state by [[S1060]] Lemma 1.1). Part (1) confirms [[S1543]] on instances (with room); part (2) shows that from two ancillas on the value reduction of [[S1540]] excludes nothing, so a proof for $k\ge2$ must use the structure of the lift ([[S1542]], [[S1544]]). The edge bound is only an upper bound: part (2) does not show $\chi(c)=M$ for any vector. Validation: on $0/1$ vectors the counts ($27$, $15$ at $L=1$) agree with route 36 and the maximal bound $5=2L+3$ with [[S1060]].

## Evidence

- `uv run --with numpy python scripts/r29_47_vals.py 4 1 1 3 rand 1 4`, `... 4 1 1 3 rand i 4`, `... 5 2 1 2 rand 1 4`, `... 5 2 1 2 rand i 4` (direct); `... 4 1 1 2 rand phi:0,0,0,0 3` (and `phi:0,0,0,2`, `phi:0,0,1,1`, `phi:0,0,1,3`).
- Watchdog: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_47_vals.py 6 3 1 2 rand i 5` (log `attacks/round29-depth/logs/r29_47_vals_L3_i.log`), `... 6 3 1 2 rand 1 5` (`logs/r29_47_vals_L3_1.log`), `... 5 2 1 1 rand phi:0,0,0,0 4` (`logs/r29_47_vals_L2_1111.log`); peak RSS $\le0.15$ GiB.
- `attacks/round29-depth/47-lossless-lifts.md` Section 4.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct after fixes by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 6): independent code (`scripts/r29_50_lib.py`, `r29_50_dp.py`, `r29_50_dec.py`; only route 03's builder shared) reproduces every $(e^{\min},\mathrm{UB})$ histogram it was run on exactly: $L=1$ $\{0,1,2\}$ ($296,125,296$), $L=2$ $\{0,1,2\}$ and $D_i$, $L=1$ and $L=2$ for $\varphi=\mathbf 1$ ($6104,1854$; $1408039$, of which $39708$ have bound $\ge10$, $35000$ of them of depth $6$); explicit decompositions rebuilt for $3300$ sampled vectors ($1100$ of them with bound $\ge M$) and checked exactly (each term a stabilizer state, sum $=c$, count $=$ bound): $0$ failures. $L=3$ taken from the logs. Statement fixed before first build: old "($3,3,2$ chains, resp. $3,2,2$)", new "($3,2,2$ chains for each set)" (the $\{0,1,2\}$ run at $L=2$ has two chains). Proof pointer + script. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
