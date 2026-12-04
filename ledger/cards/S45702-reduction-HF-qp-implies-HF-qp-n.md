---
id: S45702
aliases: [S45702]
kind: theorem
title: reduction - HF_qp (S44101) with constants (A, a) gives HF_qp^n (S45700) with constants (A, a)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-n-uniformity
uses: [S0001]
assumes: [S44101]
concludes: [S45700]
related: [S45701]
proofs: [attacks/auto-S44101-n-uniformity/README.md#01-n-free]
referees: [attacks/auto-S44101-n-uniformity/referees.md#01-referee-s45701]
superseded_by:
lean:
tags: [reduction, conditioning, gram, NORM-BASED]
statement_sha: 38280543aea1590f
---

## Statement

If Conjecture HF_qp ([[S44101]]) holds with constants $A\ge1$, $a\ge1$, then Conjecture HF_qp^n ([[S45700]]) holds with constants $C=A$, $b=a$.

## Description

**Proof** (`attacks/auto-S44101-n-uniformity/README.md#01-n-free`, "Converse"). The bounds of HF_qp do not depend on $n$, and $\log_2(2k)\le\log_2(2nk)$. NORM-BASED.

With [[S45701]] the two conjectures are equivalent.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 54); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45701` (covers this converse): Correct. Status refereed.
