---
id: S0766
aliases: [S0766]
kind: computation
title: rho_2(delta_{7,2}) = 7
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S4230]
related: [S0346, S0347, S0761, S0767]
proofs: [attacks/round29-depth/08-layer-followups.md, scripts/r29_08_mitm.py]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [Dicke, F2, obstruction, computation]
lean:
statement_sha: 4e918be18610e24b
---

## Statement

$\rho_2(\delta_{7,2})=7$: the weight-2 layer of $\mathbb F_2^7$ is a sum over $\mathbb F_2$ of $7$ flat indicators and not of $6$.

## Description

Settles the value left open in [[S0342]] ($\{6,7\}$). Reduction: $\delta_{7,2}$ vanishes off the even-weight hyperplane, and a function supported in a hyperplane $E$ has the same flat rank as its restriction to $E$ (restriction for $\ge$, flats inside $E$ for $\le$); dropping $x_7$ identifies $\delta_{7,2}|_E$ with $g_6=\mathbf 1_{\{\lvert y\rvert\in\{1,2\}\}}$ on $\mathbb F_2^6$. Lower bound: a complete pivot search (an odd support forces a point, fixed up to $S_6$ as $1^W0^{6-W}$; repeatedly remove a flat through the least point of the residual, over all $2825$ subspaces, first step up to the stabiliser; finish against the sorted table of all $290{,}112{,}400$ sums of at most two flats) finds no 6-flat decomposition of $g_6$. Upper bound: the four flats of $\delta_{6,2}$ in $x_7=0$ plus three lines for $\delta_{6,1}$ in $x_7=1$. Controls: the same program returns $\rho_2(\delta_{6,2})=4$, $\rho_2(g_5)=4$, and no 5-flat decomposition of $g_6$ (the known $\ge6$), and an annealer never got below 7 flats. Consequence for depth: [[S0767]].

## Evidence

Route file section B (Lemma B.4, Method B.5, Computed B.6, B.7, Theorem B.8). Box runs `python3 -u scripts/r29_08_mitm.py 6 6 8 1,2 --sym` (`DONE: 0 hits over 2465 tasks, 2369s`, log `~/stabrank-research/logs/r29_08_mitm6.log`) and the controls `scripts/r29_08_mitm.py 6 4 2 2`, `6 3 2 2`, `6 5 4 1,2` (log `~/stabrank-research/logs/r29_08_mitm.log`). Not yet repeated by a second method at $r=6$; a referee could rerun it without `--sym` (about 5 hours on 8 cores) or with an independent SAT encoding.

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (e)): Correct. Reduction to $g_6$ and the completeness of the pivot search (including `--sym`) re-derived. The search was re-run on the box **without** symmetry reduction (`python3 -u scripts/r29_08_mitm.py 6 6 14 1,2`, all $7\times2825$ first pivots): `DONE: 0 hits over 19775 tasks, 15726s` (log `~/stabrank-research/logs/r29_21_mitm6_nosym.log`). Upper bound 7 confirmed by an independent SAT model. A code-independent SAT cube proof (`scripts/r29_21_cube.py --sb --orbits`) was still running at hand-back: W=0, 6 done (225 cubes, all UNSAT), W=5 and W=1..4 pending in `~/stabrank-research/logs/r29_21_cube_orbits_W5.log` and `r29_21_cube_orbits_W1234.log` (expected final line `DONE: {'UNSAT': N}`). Status set to refereed.
- 2026-10-31 Takes $\rho_2$ and the range $\{6,7\}$ it settles, both in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
