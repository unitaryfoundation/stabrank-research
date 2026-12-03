---
id: S45302
aliases: [S45302]
kind: theorem
title: reduction - Conjecture HF_qp^coh (S45301, frames for cohesive lists) with constants (A, a) gives HF_qp (S44101) with constants (A+1, a)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-far-gluing
uses: [S0001, S45300]
assumes: [S45301]
concludes: [S44101]
related: [S44102, S45180, S45220]
proofs: [attacks/auto-S44101-far-gluing/README.md#01-gluing]
referees: [attacks/auto-S44101-far-gluing/referees.md#01-referee-s45300]
superseded_by:
lean:
tags: [reduction, conditioning, gram, superspace, NORM-BASED]
statement_sha: b1570e3bf49ed3c5
---

## Statement

If Conjecture HF_qp^coh ([[S45301]]) holds with constants $A$ and $a$, then Conjecture HF_qp ([[S44101]]) holds with constants $A+1$ and $a$.

## Description

**Proof** (`attacks/auto-S44101-far-gluing/README.md#01-gluing`, "Reduction (S45302)"). Given $t$ stabilizer states, normalise them and put $k=t$. [[S45300]](1) with $F=2^{A\log_2^a(2k)}$ gives a frame of at most $k\,2^{A\log_2^a(2k)}\le2^{(A+1)\log_2^a(2k)}$ states with Gram eigenvalues in $[\frac14,2]$, and $\frac14\ge2^{-(A+1)\log_2^a(2k)}$. NORM-BASED.

With [[S44102]] and [[S41811]] it reaches the goal [[S41800]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 50); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45300` (covers this reduction): Correct with minor fixes; constants $(A+1,a)$ checked against the statement of [[S44101]]. The required fix (classes of codimension $0$) is in [[S45300]]'s proof and applied. Status refereed.
