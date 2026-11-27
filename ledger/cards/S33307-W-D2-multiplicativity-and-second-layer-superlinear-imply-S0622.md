---
id: S33307
aliases: [S33307]
kind: theorem
title: MW(1) (S33306) and S1125 together imply S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33285, S1125]
assumes: [S33306]
concludes: [S0622]
related: [S0623, S33295, S33309, S33304]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, product, reduction, super-quadratic]
lean:
statement_sha: 085ae6016ad5b10e
---

## Statement

If [[S33306]] holds with constant $c$ and [[S1125]] holds with exponent $\epsilon$, then $\chi(D^n_3)\ge\frac c2\lfloor\frac n2\rfloor\lceil\frac n2\rceil^{1+\epsilon}$ for all large $n$. So [[S0622]] holds with $k=3$ and exponent $2+\epsilon'$ for every $\epsilon'<\epsilon$.

## Description

Reduction card. Apply the split $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ ([[S33285]]) at $a=\lfloor n/2\rfloor$, then MW(1), then S1125 at $\lceil n/2\rceil$. It is one of three cross-layer routes from the second-layer milestone [[S1125]] to the goal; the others are [[S33295]] (increment law) and [[S33309]] (products of two second layers).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-23 rounds 53-56 adoption: hypothesis now a theorem, moved to uses: S1125.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
