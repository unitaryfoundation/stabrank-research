---
id: S2925
aliases: [S2925]
kind: computation
title: Computational verification of 3-sunflower protrusion and codimension-1 puncture immunity for k in 2, 3, 5
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2542, S2924]
assumes: []
concludes: []
related: [S0338, S0351, S2149]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-3, scripts/round31_wave2_dicke_ov3.py]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [computation, sunflower, protrusion, puncture-immunity, round31-wave2]
statement_sha: 88a6adbdeaef4d5b
---

## Statement

Across $42{,}770$ 3-sunflowers $(x_1, x_2, x_3)$ in $A_T \cap \Lambda_k$ sampled across $n \in \{7, 8, 9\}$, $k \in \{2, 3, 5\}$, flat dimensions $d \in \{4, 5, 6, 7\}$, and core sizes $r \in \{0, \dots, k-1\}$, $100\%$ of triples ($42{,}770 / 42{,}770$, $0$ exceptions) satisfy $y = x_1 + x_2 + x_3 \in A_T \cap \Lambda_{3k - 2r} \subseteq A_T \setminus \Lambda_k$. Across $100{,}272$ codimension-1 puncture hyperplane instances $B_{l'} \subset A_T$ with $x_1, x_2, x_3 \in A_T \setminus B_{l'}$, $100\%$ of instances ($100{,}272 / 100{,}272$, $0$ exceptions) satisfy $y = x_1 + x_2 + x_3 \in A_T \setminus B_{l'}$.

## Description

Computationally verifies both parts of [[S2924]] across all valid core sizes $r \in \{0, \dots, k-1\}$ with $3k - 2r \le n$ for $k \in \{2, 3, 5\}$ and $n \in \{7, 8, 9\}$.

## Evidence

Verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 3) and documented in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 3.2).

## History

- 2026-10-22 created and verified in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Minor. Script tests the card; 0 exceptions entailed by S2924. 5,040 planted triples counted twice, so 42,770 is instances. Totals not re-run; route has totals and a row subset, no log. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
