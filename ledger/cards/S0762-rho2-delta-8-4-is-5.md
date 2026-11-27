---
id: S0762
aliases: [S0762]
kind: computation
title: rho_2(delta_{8,4}) = 5, so every decomposition of D^8_4 with at most 4 terms has depth >= 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0761, S4200, S4230]
related: [S0371, S0725]
proofs: [attacks/round29-depth/08-layer-followups.md, scripts/r29_08_f2rank.py]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [Dicke, F2, obstruction, computation]
lean:
statement_sha: fcc23693312144b5
---

## Statement

$\rho_2(\delta_{8,4})=5$. Consequently every decomposition $\delta_{8,4}=\sum_{i\le r}c_is_i$ into stabilizer states with $r\le4$ has depth $-\min_iv_\pi(c_i)\ge2$.

## Description

By [[S0761]], $\rho_2(\delta_{8,4})=\rho_2(\delta_{7,3})$, which is $5$ by [[S0342]]; route 08 re-proved $\rho_2(\delta_{7,3})=5$ with its own SAT encoding (UNSAT at $r\le4$, an explicit 5-flat witness) and checked the lifted five flats (one line, four 5-flats) against $\delta_{8,4}$ pointwise. The consequence is [[S0346]](1): depth $\le1$ forces $r\ge\rho_2$. With $\chi(D^8_4)=3$ ([[S0371]]) this gives $e^{\min}(\mathbf 1^{(8)}_{\Lambda_4})\ge2$ without the uniqueness half of S0371, so route 06's $e^{\min}=2$ at $(8,4)$ ([[S0725]]) gets the same flat-rank proof as the cells $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$. For the lower bound alone, restriction ($\rho_2(\delta_{8,4})\ge\rho_2(\delta_{7,3})$) suffices.

## Evidence

Route file section B. `uv run --with numpy python scripts/r29_08_f2rank.py layer 7 3 1 4` (watchdog log `attacks/round29-depth/logs/r29_08_f2rank.log`: $r=1,2,3$ UNSAT under 1 s, $r=4$ UNSAT in 122.9 s); `uv run --with numpy python scripts/r29_08_f2rank.py lift 4` (SAT at $r=5$ in 13.6 s, lifted and verified).

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (b)): Correct. Independent closure-clause SAT encoding (`scripts/r29_21_sat.py`): $\delta_{7,3}$ is not a sum of $\le4$ flats (UNSAT, 104 s) and is a sum of 5 (one point, four 4-flats), whose lift (one line, four 5-flats) sums to $\delta_{8,4}$ pointwise. Status set to refereed.
- 2026-10-30 Round 36: uses S0346(1), valid for every decomposition with no optimality needed; it stands in S4200. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the value $\rho_2(\delta_{7,3})=5$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
