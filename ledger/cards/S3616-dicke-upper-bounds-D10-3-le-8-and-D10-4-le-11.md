---
id: S3616
aliases: [S3616]
kind: computation
title: chi(D^10_3) <= 8 and chi(D^10_4) <= 11 by exactly verified witnesses (improving S0370's 11 and 13)
status: proved
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/dicke-program
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0370, S0760, S0328]
proofs: [attacks/dicke-program/pipelines/results/witnesses/d9/D10-3-upper-8.json, attacks/dicke-program/pipelines/results/witnesses/d9/D10-4-upper-11.json, attacks/dicke-program/pipelines/results/witnesses/d9/VERIFY_2026-10-27.log, attacks/dicke-program/pipelines/d9_baselines.py, attacks/dicke-program/pipelines/results/witnesses/d9/SEARCH_LOG_d9.md]
referees: []
superseded_by:
tags: [computation, Dicke, upper-bound, witness, n-10]
statement_sha: 29d1fcd371026b43
---

## Statement

$\chi(D^{10}_3)\le8$ and $\chi(D^{10}_4)\le11$; by reflection $\chi(D^{10}_7)\le8$ and $\chi(D^{10}_6)\le11$. With the lower bound $5$ propagated from [[S0328]], $\chi(D^{10}_3)\in[5,8]$ and $\chi(D^{10}_4)\in[5,11]$.

## Description

Two witness records that sat in `pipelines/results/witnesses/d9/` next to those of [[S0370]] but were never carded: `D10-3-upper-8.json`, an annealer hit of the Perlmutter campaign sd-d9 (2026-10-04, a rank-9 hit with one zero coefficient, `SEARCH_LOG_d9.md` line 109), and `D10-4-upper-11.json`, an explicit construction from the indicator of the weights congruent to $0$ modulo $4$ (its `notes` field), improving the $13$ of [[S0370]]. Both were re-verified on 2026-10-27 by `d9_baselines.py verify` (every term checked to be a stabilizer state, the identity solved exactly over $\mathbb Q(i)$ and symbolically), together with the other eleven records of the folder. The third improvement in that folder, $\chi(D^{10}_2)\le9$, is [[S0760]]. Found while writing the folder's summary for the pruning of 2026-10-27; the verifier depends on `to_witness.py` and `stabrank_verify.py` of the sibling checkout `../stabrank/verify_challenge` and on `sympy`, which is recorded at the top of the log.

## Evidence

attacks/dicke-program/pipelines/results/witnesses/d9/VERIFY_2026-10-27.log (13 records OK); the folder's SUMMARY.md.

## History

- 2026-10-27 created by the coordinator while summarising the d9 folder (branch radon).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
