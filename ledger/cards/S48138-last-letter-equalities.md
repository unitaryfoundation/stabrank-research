---
id: S48138
aliases: [S48138]
kind: lemma
title: "Extra savings when the last coefficients satisfy a relation"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48137]
assumes: []
concludes: []
related: [S48125]
proofs: [attacks/auto-S47962-cat-contraction/LAST.md, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/README.md]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 637c3fd05733cbed
---

## Statement

Under the hypotheses of [[S48137]], if $a^2=2bc$ and either $a$ or $a/2$ is among $b,c$, the upper estimate improves to $3(1-2993497/10^9)$.

## Description

After a common rescaling the two multipliers are mutual inverses. The functional cancels all words with zero or one more occurrence of one nontrivial letter than of the other. On an even number of fixed sites the control is a stabilizer. The ratio $(2,1,2)$ occurs in the original two-path table.

## Evidence

LAST.md, Sections 2–3. The 36-copy calculation counts 24,072,650,378,629,801 canceled words.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
