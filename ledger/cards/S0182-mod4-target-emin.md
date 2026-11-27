---
id: S0182
aliases: [S0182]
kind: theorem
title: e_min of the mod-4 indicator 1_{|x| = 1 mod 4} is 2 for n >= 7 and 0 for n <= 6
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0180, S0181]
related: [S0109, S0242, S0403, S0824, S0057]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md, attacks/round36-referee/referee-N59.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, sieve]
statement_sha: 9a9a2a3223da3f20
---

## Statement

Let $S_n=\{x\in\mathbb F_2^n:|x|\equiv1\ (\mathrm{mod}\ 4)\}$. For $n\ge3$, $\chi(\mathbf 1_{S_n})=2$ and $e^{\min}(\mathbf 1_{S_n})=2$ if $n\ge7$, while $e^{\min}(\mathbf 1_{S_n})=0$ if $3\le n\le6$. No rank-attaining decomposition of $\mathbf 1_{S_n}$ has depth $1$.

## Description

Settles route 01's conjecture (Cor 5.2 of `01-basis-exchange.md`, [[S0109]]): true from $n=7$ on, false for $n=4,5,6$. The depth-$2$ decomposition is $\frac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ ($e_2=\binom{|x|}2$ vanishes exactly on $S_n$ inside the odd coset). Flats inside $S_n$ are isotropic for the dot product, so have dimension $\le n/2$, while $|S_n|\sim2^{n-2}$; for $n\ge8$ the count of [[S0181]] applies, for $n=7$ one checks $m(S_7)=2$ directly. For $n=4,5,6$ explicit symmetric-difference decompositions exist: $n=4$ is $W_4=\mathbf 1_{\{e_1,e_2\}}+\mathbf 1_{\{e_3,e_4\}}$; $n=5$: $(-1)^{\mathbf 1_C}\mathbf 1_{A_1}+\mathbf 1_{A_2}$ with $A_1=\{e_1,e_2,e_3,e_{123}\}$, $A_2=\{e_4,e_5,\mathbf 1,e_{123}\}$, $C=\{e_{123}\}$; $n=6$: $A_1=e_1+\langle\mathbf 1,e_{12},e_{13}\rangle$, $A_2=e_4+\langle\mathbf 1,e_{45},e_{46}\rangle$, $C=\{e_{123},e_{456}\}$. For route 10's junk reformulation this says the four sieve pieces are, after any exchange, depth exactly $2$ at rank $2$.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` section 3 (Lemma 3.0, Theorem 3.1).

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0182). Exact check `uv run --with numpy python scripts/r29_24_mod4.py`: the four decompositions for $n=3..6$ are sums of two stabilizer pieces with coefficients $1$ equal to $\mathbf 1_{S_n}$; largest flats inside $S_n$ have dimension $m=1,1,1,2,2,3$ for $n=3..8$, so $|S_n|\ge2^{m+2}$ exactly from $n=7$ ($28\ge16$, $64\ge32$). At $n=7$ the bound $m\le\lfloor n/2\rfloor=3$ alone would not suffice ($32>28$); $m(S_7)=2$ is needed and holds. Consistent with [[S0403]] (the sieve pair is the only rank-attaining decomposition for $n\ge7$) and [[S0242]] (the fixed sieve span has $e^{\min}(V,\cdot)=2$ for every $n\ge5$, compatible with $e^{\min}=0$ over other spans at $n\le6$).

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): isotropy bound, counting for $n\ge7$, the $n\le6$ decompositions and $m(S_7)=2$ re-derived and checked exactly. Statement unchanged. Status set to refereed.
- 2026-10-30 Edge S0110 dropped: the proof uses S0180, S0181 and route 05 Lemma 3.0 only; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Correct. $\chi=2$, the $n=7$ flat bound $m(S_7)\le2$, the count for $n\ge8$ and the four explicit decompositions for $n=3,\dots,6$ all re-checked by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
