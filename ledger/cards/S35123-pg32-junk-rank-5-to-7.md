---
id: S35123
aliases: [S35123]
kind: computation
title: PG(3,2) star junk - the 15 junk points (relations = simplex code) have stabilizer rank between 5 and 7, so PG(3,2) stars give 37/525 > 1/15 and cannot beat the hexad
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0309, S35122]
related: [S34761, S34762, S34764]
proofs: [attacks/round52-first-rungs/numerics/NC4-third-layer-upper.md, attacks/round52-first-rungs/numerics/nc4_records/pg32_c8.json, attacks/round52-first-rungs/numerics/nc4_verify.py]
referees: [attacks/round52-first-rungs/numerics/NC4-referee.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling, computation]
lean:
statement_sha: 283dfafd07ce21a8
---

## Statement

Take the 35 lines of PG(3,2) as coordinates and the 15 point stars $B_p$ (7-sets meeting pairwise in one line) as blocks, $J=\{\mathbf 1_{B_p}\}$. Then $5\le\chi(\mathbf 1_J)\le7$, and $\mathbf 1_H$ for $H=\bigcup_p\binom{B_p}3$ ($|H|=525$) has an exact decomposition with $37$ terms.

## Description

The zero-sum subsets of $J$ are exactly the 15 hyperplane complements, so in reduced coordinates $J$ is the column set of a generator matrix $[I_{11}|A]$ of the $[15,11]$ Hamming code. Lower bound: restrict to $x_t=0$ for the row of $A$ equal to $1111$; what remains is $W_{10}$ (S0030). Upper bound: an annealer hit, solved exactly (one coefficient is zero, so 7 terms remain), lifted to the tile. Since $30+5=35$ terms for 525 triples is exactly $\frac1{15}$, these stars can at best tie the hexad (S34761); with 7 terms the ratio is $\frac{37}{525}=0.0705$. The same junk set (same relations) arises for $k=2$ from PG(3,2) minus a Desarguesian spread (225 edges), where rank 5 would have given $\frac7{45}<\frac{19}{120}$; no rank-5 or rank-6 decomposition was found. A case where many relations among the junk did not lower the cleaning cost. A related family, not part of the Statement, is PG(3,2) minus a point ($k=2$, 14 blocks, $|H|=210$, junk span 10, relations of weights 7 and 8). Its restriction lower bound (S35180) is also 5, so it would beat $\frac{19}{120}$ only at junk rank exactly 5 ($\frac{11}{70}$). Only rank 6 was searched, so this is open.

## Evidence

`numerics/NC4-third-layer-upper.md` Section 2.3; record `numerics/nc4_records/pg32_c8.json` (37 terms; the file name records the rank of the raw hit), `nc4_verify.py` output VALID tile, $r/|H|=37/525$; targets from `nc4_tiles.py target pg32 pg32r pg32s`; runs in `numerics/logs/nc4_cfg1.log`, `numerics/logs/nc4_cfg2.log`.

## History

- 2026-11-22 created in round 52 by numerics task NC4.
- 2026-11-22 referee NC4R (`attacks/round52-first-rungs/numerics/NC4-referee.md`): Correct. The geometry, the relations (simplex code), the spread and the lower bound 5 were recomputed (`numerics/nc4r_pg.py`). The record's 7 cleaners sum exactly to $-\mathbf 1_J$. A Description line on PG(3,2) minus a point was added.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC4-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
