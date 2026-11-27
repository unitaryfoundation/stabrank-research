---
id: S1347
aliases: [S1347]
kind: computation
title: exact F2 flat rank of MOD_3 classes, majority and the ring-cubic zero set for n <= 6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S1340]
related: [S1343, S1346, S0990]
proofs: [attacks/round29-depth/37-orthogonal-targets.md]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [computation, F2-shadow, targets, round29]
lean:
statement_sha: 1b0f59682b50739e
---

## Statement

$\rho_2(t_{3,0})=1,3,4,4$ for $n=3,4,5,6$; $\rho_2(t_{3,1})=2,3,3$ for $n=3,4,5$; $\rho_2(\mathrm{maj}_n)=2,4,4$ for $n=3,4,5$ and $\rho_2(\mathrm{maj}_6)\ge5$; $\rho_2(z_{c_{\rm ring}})=2,3,3,4$ for $n=3,4,5,6$.

## Description

Complete anchored search (the least point of the support lies in some flat of any decomposition, so WLOG in the first), with a sorted table of all sums of $\le2$ flats at the leaves for $n\le5$ and of single flats at $n=6$, where the first anchored flat is taken up to the coordinate permutations fixing the target and the anchor ($S_6$, $S_3\times S_3$ or the dihedral group). Every witness is re-verified pointwise; at $n\le4$ every answer is cross-checked against the independent search of `scripts/r29_32_rho.py`. Validation: $\rho_2(\mathbf 1_{\Lambda_2})=2,2$ at $n=3,4$. Reading: at $n\le6$ the Razborov-Smolensky bound of [[S1346]] is below $3$ and invisible; the ring-cubic values sit at or below the explicit bound $\lceil n/2\rceil+1$ of [[S1343]].

## Evidence

`scripts/r29_37_rho.py`, `scripts/r29_37_rho6.py`; commands `uv run --with numpy python scripts/r29_37_rho.py 3 5 6 mod 3 1` (likewise `3 5 5 mod 3 0`, `3 5 6 maj`, `3 5 6 ring`, `3 4 6 layer 2`), and `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_37_rho6.py 4 ring` (likewise `4 mod 3 0`, `4 maj`); logs `attacks/round29-depth/logs/r29_37_rho6_{ring,mod3,maj}.log`.

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1347): every entry reproduced by an independent search `scripts/r29_40_rho.py` (meet in the middle over all XORs of $\le2$ flats for $n\le5$; anchored tests at $n=6$, including $\rho_2(\mathrm{maj}_6)\le4$ False and $\le4$ witnesses for $t_{3,0}$ and the ring; logs `attacks/round29-depth/logs/r29_40_rho*.log`). Orbit counts 68/348 agree with route 37's. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
