---
id: S0982
aliases: [S0982]
kind: proposition
title: sign chains can have about (M/3)^3 atoms - the atom closure of a sign chain is not linear in M
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0541, S0980]
related: [S0825, S0827, S0983]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [chain, atoms, round29]
statement_sha: feb581f287e81b16
---

## Statement

For every $s\ge1$ there is a sign chain ([[S0562]]) with $L=2$ on $\mathbb F_2^{3s+2}\times\mathbb F_2^2$ with $M=3\cdot2^s+7$ pieces and at least $2^{3s}=((M-7)/3)^3$ atoms.

## Description

Coordinates $(y^1,y^2,y^3,z)\in(\mathbb F_2^s)^3\times\mathbb F_2^2$, $p=2^s$, all translates $c=0$, all signs $+1$. Level 0: $T^0=\mathbb F_2^m$, $q^0=z_1z_2$, cells $F^0$: $\{z_1=0,y^1=v\}$ and $\{z_1=1,z_2=0\}$. Level 1: $T^1$: $\{z_1=0,y^2=w\}$ and $\{z_1=1,z_2=0\}$ with $q^1=0$ (so $Z_1=G_1$); $F^1$: $\{z_1=0,y^3=u\}$ and $\{z_1=1,z_2=0\}$. Level 2: $T^2=\{z_1=0\},\{z_1=1,z_2=0\}$, $q^2=0$. By [[S0980]] the level-$1$ atoms include the $p^3$ flats $\{z_1=0,y=(v,w,u)\}\times1$. Checked at $s=2$: `uv run --with numpy python scripts/r29_19_cubic.py` prints $M=19$, $\dim V=16$, $76$ nonzero atoms, all flats (predicted $6+65+5$). The pieces are dependent in this family; the point is only that "$|\mathcal A|<2M$" (route 11's Computed B3.4 reading, [[S0827]]'s observed $1.82M$) is not a property of sign chains. The polynomial bound $|\mathcal A|\le2M^3$ holds always ([[S0983]]).

## Evidence

`attacks/round29-depth/19-integral-rank.md` Example 3.4; `scripts/r29_19_cubic.py`.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0982 section). The definition's clauses were asserted by an independent builder. The exact count is $|\mathcal A|=p^3+2p+4$. `uv run --with numpy python scripts/r29_32_chain.py cubic 1` gives $M=13$ and $16$ atoms; `... cubic 2` gives $M=19$, $\dim V=16$ and $76$ atoms, all flats. `priority: normal`, which is not a ledger value, changed to `normal`. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. Every clause of S0562 holds for the construction; $M=2+3(p+1)+2=3p+7$; the level-1 signature determines $(v,w,u)$, so there are $p^3$ distinct atoms. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
