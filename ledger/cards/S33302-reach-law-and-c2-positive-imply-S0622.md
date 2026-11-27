---
id: S33302
aliases: [S33302]
kind: theorem
title: the reach law RL3 (S33300) and S0338 together imply S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309, S33286]
assumes: [S33300, S0338]
concludes: [S0622]
related: [S0623, S33301]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction, super-quadratic]
lean:
statement_sha: cfa7053025fdc14b
---

## Statement

If [[S33300]] holds with constants $\theta,C,n_0$ and $c^*_2>0$ ([[S0338]]), then $\chi(D^n_3)\ge c^*_2n^\theta\binom{n-1}2/C$ for $n\ge n_0$. So [[S0622]] holds with $k=3$ and every exponent $2+\epsilon$, $\epsilon<\theta$.

## Description

Reduction card. As in [[S33301]], $\chi(D^n_3)\ge n^\theta\chi(D^{n-1}_2)/C$, and $\chi(D^{n-1}_2)\ge c^*_2\binom{n-1}2$ ([[S0309]]). With bounded average reach ($\theta=1$) this would even give [[S0351]]. With [[S1125]] in place of S0338, the exponent $1+\epsilon'+\theta$ passes $2$ only if $\epsilon'+\theta>1$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.9.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
