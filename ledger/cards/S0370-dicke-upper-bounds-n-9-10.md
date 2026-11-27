---
id: S0370
aliases: [S0370]
kind: computation
title: upper bounds at n = 9, 10: chi(D^9_k) <= 8, 8, 6 (k = 2, 3, 4) and chi(D^10_k) <= 11, 11, 13, 6 (k = 2..5), by exactly verified witnesses
status: proved
priority: archived
date: 2026-10-04
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0371, S0328, S0329, S0760]
proofs: [attacks/dicke-program/pipelines/results/witnesses/d9/SEARCH_LOG_d9.md, attacks/dicke-program/pipelines/d9_baselines.py, attacks/dicke-program/pipelines/results/witnesses/d9/SUMMARY.md]
referees: []
superseded_by:
tags: [Dicke, upper-bound, exact-values, computation]
statement_sha: ca6dcee1d56bc16f
---

## Statement

$\chi(D^9_2)\le8$, $\chi(D^9_3)\le8$, $\chi(D^9_4)\le6$, $\chi(D^{10}_2)\le11$, $\chi(D^{10}_3)\le11$, $\chi(D^{10}_4)\le13$, $\chi(D^{10}_5)\le6$.

## Description

Explicit stabilizer decompositions, each verified exactly in two independent ways (Fraction arithmetic over $\mathbb{Q}(i)$ and a symbolic solve; `d9_baselines.py verify`). The bounds $9$, $11$, $6$ at $n=9$ and $11$, $11$, $13$, $7$ at $n=10$ are explicit constructions (4-cycle partitions of $K_9$, the $u$, $v$ identities, $K_5+K_5+K_{5,5}$ with $\gamma(5,5)\le7$); the values $8$ at $(9,2)$ and $(9,3)$ and $6$ at $(10,5)$ are annealer hits from the Perlmutter campaign sd-d9. The $(10,5)$ witness uses that $\delta_{10,1}+\delta_{10,9}$ has rank $4$. The cells $k>n/2$ follow by reflection. Lower bound at every one of these cells: $5$, by slicing from [[S0328]]. The first upper bounds recorded beyond the table [[S0327]].

## Evidence

Records `D9-2-upper-8.json`, `D9-3-upper-8.json`, `D9-4-upper-6.json`, `D10-2-upper-11.json`, `D10-3-upper-11.json`, `D10-4-upper-13.json`, `D10-5-upper-6.json` under `attacks/dicke-program/pipelines/results/witnesses/d9/`; search log `SEARCH_LOG_d9.md` there.

## History

- 2026-10-04 card created from commits 6075f78 and 96d66d6.
- 2026-10-10 round 29 route 08 (referee route 21): the bound $\chi(D^{10}_2)\le11$ (and by reflection at $(10,8)$) is superseded by [[S0760]] ($\le9$, record `D10-2-upper-9.json` in the same witness folder, re-verified exactly by `scripts/r29_06_layer.py`, `scripts/r29_08_verify.py` and the referee's own verifier). The other cells of the Statement are unchanged.
- 2026-10-27 proof pointer `attacks/dicke-program/pipelines/results/witnesses/d9` (a directory) replaced by `attacks/dicke-program/pipelines/results/witnesses/d9/SUMMARY.md`: the raw records were removed from the repository under ledger rule 8; the summary carries the certified facts, run metadata and a SHA-256 manifest, and the records remain at git commit 337c0eb. Statement untouched.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
