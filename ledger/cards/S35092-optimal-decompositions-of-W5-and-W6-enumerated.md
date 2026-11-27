---
id: S35092
aliases: [S35092]
kind: computation
title: all optimal decompositions of W_4, W_5, W_6 - exactly 15, 197 and 827, with their support-dimension profiles
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0316]
assumes: []
concludes: []
related: [S33865, S33313, S33505, S35090, S35091]
proofs: [attacks/round52-first-rungs/numerics/NC3-gadgets.md]
referees: [attacks/round52-first-rungs/numerics/NC3-referee.md]
superseded_by:
tags: [W-state, computation, exact, enumeration]
lean:
statement_sha: d7428b235bc5c6a9
---

## Statement

Counting sets of $\lceil m/2\rceil$ stabilizer states (up to scalars) on $m$ qubits whose span contains $W_m$: there are exactly $15$ for $m=4$, $197$ for $m=5$ and $827$ for $m=6$. Their sorted support-dimension profiles are: $m=4$: $(1,1)$:3, $(1,2)$:8, $(3,3)$:4; $m=5$: $(0,1,1)$:15, $(0,1,2)$:60, $(0,2,2)$:40, $(0,3,3)$:20, $(0,4,4)$:32, $(1,2,2)$:10, $(2,2,2)$:20; $m=6$: $(1,1,1)$:15, $(1,1,2)$:120, $(1,2,2)$:280, $(1,3,3)$:60, $(1,4,4)$:192, $(2,3,3)$:160.

## Description

Exact enumeration, Section 1.2 of the NC3 file. By [[S0316]] all terms lie in the odd sector, which on $m$ qubits carries exactly as many stabilizer states as $m-1$ qubits ($1080$, $36720$). $W_4$, $W_5$: every pair of states, then the pivot method for the remaining state in $\operatorname{span}\{W_m,s_i,s_j\}$ (resp. $\{W_4,s_i\}$), over $\mathbb Z[i]$. $W_6$: lifts of the $197$ decompositions of $W_5$ at a sixth coordinate (every decomposition of $W_6$ restricts at $x_6=0$ to one of $W_5$ with no vanishing term, since $\chi(W_5)=3$). The $m=4$ count reproduces [[S33865]]. The $(1,3,3)$ profile of $W_6$ is a $W_4$-block plus a pairing ($15\cdot4$), $(1,4,4)$ the 5-gadget plus a line ([[S33000]], $6\cdot32$), and the largest least dimension is $2$ (profile $(2,3,3)$), so no optimal decomposition of $W_6$ has all terms of dimension $\ge3$ (stronger than [[S33505]](b)). These lists are the bases of the gadget enumeration in [[S35090]], [[S35091]].

## Evidence

`attacks/round52-first-rungs/numerics/NC3-gadgets.md` Section 1.3; `numerics/nc3_chain.cpp`; logs `numerics/logs/nc3_chain_fullkeep.log` ($m=5,6$), `numerics/logs/nc3_chain_two.log` ($m=4$).

## History

- 2026-11-22 created in round 52 by numerics task NC3.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC3-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
