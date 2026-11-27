---
id: S4441
aliases: [S4441]
kind: question
title: Q - does the logarithmic depth bound of S4412 survive mixed footprints, without hypothesis NM
status: stated
priority: parked
date: 2026-10-31
round: attacks/round38-prove
uses: [S4412]
assumes: []
concludes: []
related: [S2510, S4413, S2508, S2203]
proofs: []
referees: []
superseded_by:
tags: [question, loopy-hypergraphs, depth]
lean:
statement_sha: 4afcd7f96ed8bffc
---

## Statement

In the setting of [[S4412]], with hypothesis (NM) dropped, does $e(B,t)\le2\log_2M$ still hold?

## Description

S4412 proves the bound when no child footprint meets pieces with different cell values. The open case is such a mixed footprint, with $\lambda_b=-1$. Neither a proof nor a counterexample is known. It is what remains of S2510 once its undefined clause is set aside, and S3538 reduces to the same kind of statement at $k=0$.

## Evidence

`attacks/round38-prove/P10-report.md`, `attacks/round38-prove/P10-note.md`, `attacks/round38-prove/referee-Q19.md`.

## History

- 2026-10-31 created in round 38 by the coordinator, on referee Q19's advice, when S2510 was deprecated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
