---
id: S0827
aliases: [S0827]
kind: computation
title: on every computed sign chain all non-flat atoms are free, so L_V has relaxed exponent 0 at dimension #atoms < 2M
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0662, S0825]
related: [S0826, S0743, S0561, S0560]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [computation, chain, atoms, relaxed, round29]
statement_sha: daa0c35d0cff28f2
---

## Statement

Exact finite computation. The commands `uv run --with numpy python scripts/r29_11_atoms.py two 5 1 3`, `... chain 3 4 5 4 3`, `... chain 5 3 6 5 3`, `... chain 3 4 11 6 8` and `... chain 4 3 12 7 10` (fixed seeds, each under 30 s) build $4$ two-strand chains with random translates (`scripts/r29_03_halving.py`, $L=2..5$) and $14$ sign chains (`scripts/r28_02_chain.py`, $L=3,4,5$, $m=4..7$, $M=12..59$ pieces). In every instance every non-flat atom $N$ ($1$ to $5$ per instance) is free in the sense of [[S0825]] ($\mathrm{aff}(N)$ is a union of atoms all flat except $N$), so $L_V\subseteq L_S(V^{\rm at})$ with $\dim V^{\rm at}=|\mathcal A|\le1.82M$, $M$ the number of pieces.

## Description

Instances only; the general one-strand statement is open (route file Conjecture B3.5). Commands, each under 30 s: `uv run --with numpy python scripts/r29_11_atoms.py two 5 1 3`; `... chain 3 4 5 4 3`; `... chain 5 3 6 5 3`; `... chain 3 4 11 6 8`; `... chain 4 3 12 7 10`. Non-flat atoms per instance: $1$ to $5$.

## Evidence

`attacks/round29-depth/11-enlargement.md` Computed B3.4.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct after fixes by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 8): all five commands re-run, outputs reproduced (largest $|\mathcal A|/M=60/33$); classification code checked. Statement corrected before first build: it pointed to "the runs listed below" (only in the Description) and said $\le1.9M$; it now names the five commands, the instance counts and the bound $1.82M$ ($M$ = number of pieces; one instance has dependent pieces, $15$ atoms for $16$ pieces). Old Statement: "For the sign chains produced by `scripts/r29_03_halving.py` ($L=2..5$, random translates) and `scripts/r28_02_chain.py` ($L=3,4,5$, $m=4..7$, $M=12..59$) in the runs listed below, every non-flat atom ... $\dim V^{\rm at}=|\mathcal A|\le1.9M$." Status set to refereed.
- 2026-10-10 round 29 route 19 (referee route 32): the "all non-flat atoms are free" form of route 11's Conjecture B3.5 is false for general one-strand chains; the linear-dimension form (route 11's B3.4) remains open as [[S0984]]. Top cells whose quadric has half-rank $\ge2$, or is balanced of half-rank $1$, carry two non-free atoms ([[S0980]], example [[S0981]] with $a_{\max}(V^{\rm at})=2$), and the atom count can be about $(M/3)^3$ ([[S0982]]). The intended consequence holds at polynomial dimension: every sign chain has relaxed exponent $0$ at dimension $\le(nM)^3$ ([[S0983]]). This card's Statement, a finite computation on named instances, is unaffected.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
