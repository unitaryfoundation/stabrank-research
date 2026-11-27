---
id: S0329
aliases: [S0329]
kind: theorem
title: chi(D^8_2) <= 6: a six-term decomposition of delta_{8,2}
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0371, S0328]
proofs: [writeup/series/05_exact_values.tex, attacks/dicke-program/proofs/d82_rank6_witness.json, attacks/dicke-program/proofs/d82_rank6_witness.py]
referees: [lean/Dicke/DickeD82Rank6.lean, lean/status.json]
superseded_by:
tags: [Dicke, upper-bound, exact-values, machine-checked]
lean: proved: Dicke.DickeD82Rank6.dicke_8_2_stabRankP_le_six
statement_sha: 1b4432d4e5b58a9e
---

## Statement

$\chi(D^8_2)\le6$: $\delta_{8,2}$ is a linear combination of six stabilizer states (a $K_7$ core plus paired junk cancellations, identity (8) of Note 5).

## Description

Found by the witness searches of 2026-10-01 (`pipelines/results/witnesses/`, `proofs/tile_hit_d82_K8-rank6.json`), re-derived as identity (8) of Note 5, verified in exact arithmetic by the repository verifier, and machine-checked in Lean (`Dicke.DickeD82Rank6.dicke_8_2_stabRankP_le_six`). Brings the three open cells of the exact table [[S0327]] to $\{5,6\}$ each; a rank-$5$ exclusion at $(7,2)$ would settle all three at $6$ by [[S0314]].


Machine-checked: the `referees` pointer is a Lean 4 module of the private library (Lean 4.29.1, Mathlib v4.29.1); every final theorem passes `#print axioms` in `Dicke/Audit.lean` with only propext, Classical.choice, and Quot.sound (`lean/status.json`). The referee is the kernel, not a person.

## Evidence

`writeup/series/05_exact_values.tex` (identity (8)); witness `attacks/dicke-program/proofs/d82_rank6_witness.json`, exact check `attacks/dicke-program/proofs/d82_rank6_witness.py`; search record `attacks/dicke-program/pipelines/results/witnesses/SEARCH_LOG.md`, `attacks/dicke-program/pipelines/results/witnesses/d82_rank6_witness.json`; Lean `lean/Dicke/DickeD82Rank6.lean`; module table in `lean/status.json`.

Lean module now at `lean/Dicke/DickeD82Rank6.lean`; table `lean/status.json`.

## History

- 2026-10-02 card created from Note 5 of the Dicke series; status `refereed` on the strength of the Lean kernel check.
- 2026-10-05 `lean:` field added (proved); Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
