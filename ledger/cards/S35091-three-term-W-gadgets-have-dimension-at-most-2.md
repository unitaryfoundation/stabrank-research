---
id: S35091
aliases: [S35091]
kind: theorem
title: three-term W-gadgets have support dimension at most 2; two-term gadgets reach dimension 3 or 4 only as the W_4-block and the 5-gadget family
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S33001]
assumes: []
concludes: []
related: [S33504, S33505, S33003, S33211, S33533, S33004, S33506, S35090, S35092]
proofs: [attacks/round52-first-rungs/numerics/NC3-gadgets.md]
referees: [attacks/round52-first-rungs/numerics/NC3-referee.md]
superseded_by:
tags: [W-state, gadget, stability, computation, exact]
lean:
statement_sha: fa40d175a76521d0
---

## Statement

Every $(a,b,D)$-gadget of [[S33001]] with exactly three terms (types $(6,0)$, $(7,1)$, $(8,2)$, $(9,3)$) has $D\le2$, and $D=2$ occurs at each of the four types. Every gadget with two terms has $D\le4$; $D\ge3$ occurs only at $(4,0)$ with $D=3$ (the $W_4$-blocks $\frac12\mathbf 1_{O_4}(-1)^{Q}(1+(-1)^{e_2})$) and at $(5,1)$ with $D=4$ (the 5-gadget family of [[S33000]]); there is no two-term $(7,3)$-gadget.

## Description

Computer-assisted, exact; Section 1 of the NC3 file, same enumeration as [[S35090]]. This sharpens [[S33504]] at $s=3$ from $D\le F(2)+2=4$ to $D\le2$ and answers the open part of [[S33505]]: the three types to which that card narrowed a three-term dimension-4 gadget ((7,1) with $P=\{\mathbf 1_7\}$, (8,2) with weights $3,5$, (9,3) with weights $3,3,3$) all occur, but only with least dimension $2$. Profiles of the least-dimension-2 gadgets: $(2,3,3)$ at (6,0) ($160$) and at (7,1) with a weight-3 point ($120$; a $W_4$-block plus $\mathbf 1_{O_3}$); $(2,2,2)$ and $(2,4,4)$ at (7,1) and (8,2) (e.g. the 5-gadget plus the 2-flat $\{e_6,e_7,\mathbf 1_{[5]},\mathbf 1_{[7]}\}$ exporting $\mathbf 1_7$); $(2,2,2)$ at (9,3) (three copies of $\mathbf 1_{O_3}$, $720$). So no gadget of dimension $\ge3$ has fewer than four terms, apart from the two-term ones above; with [[S33504]] and the $(10,2,4)$-gadget of [[S33650]], the least number of terms of a gadget of dimension $4$ is $2$ and of dimension $3$ is $2$, and the first open case of [[S33004]] remains five terms, dimension $5$ ([[S33506]]).

## Evidence

`attacks/round52-first-rungs/numerics/NC3-gadgets.md` Section 1.3 (table) and Theorem N2; program `numerics/nc3_chain.cpp`; logs `numerics/logs/nc3_chain_fullkeep.log`, `numerics/logs/nc3_chain_two.log`.

## History

- 2026-11-22 created in round 52 by numerics task NC3.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC3-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
