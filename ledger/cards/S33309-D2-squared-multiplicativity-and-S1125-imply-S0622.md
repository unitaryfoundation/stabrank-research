---
id: S33309
aliases: [S33309]
kind: theorem
title: DD (S33308) and S1125 together imply S0622 at k = 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33285, S1125]
assumes: [S33308]
concludes: [S0622]
related: [S0623, S33295, S33307]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, fourth-layer, product, reduction, super-quadratic]
lean:
statement_sha: ddccc85b39550ca8
---

## Statement

If [[S33308]] holds with constant $c$ and [[S1125]] holds with exponent $\epsilon$, then $\chi(D^n_4)\ge\frac c3\lfloor\frac n2\rfloor^{2+2\epsilon}$ for all large $n$. So [[S0622]] holds with $k=4$ and exponent $2+\epsilon'$ for every $\epsilon'<2\epsilon$.

## Description

Reduction card. Apply the split $3\chi(D^n_4)\ge\chi(D^a_2\otimes D^{n-a}_2)$ ([[S33285]]) at $a=\lfloor n/2\rfloor$, then DD, then S1125 at both halves. The hypotheses are about the second layer only: superlinearity and multiplicativity of its tensor square. This is the closest the round gets to a pure layer-2 statement that reaches the goal.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-23 rounds 53-56 adoption: hypothesis now a theorem, moved to uses: S1125.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
