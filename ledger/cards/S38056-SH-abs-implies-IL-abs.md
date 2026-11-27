---
id: S38056
aliases: [S38056]
kind: theorem
title: the absolute sharing law SH-abs (S37911) implies the absolute increment law IL-abs (S38054) with the same constants
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S0004]
assumes: [S37911]
concludes: [S38054]
related: [S37912, S38050, S38055]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, sharing, increment, reduction]
lean:
statement_sha: 2e2624a05939b51c
---

## Statement

If [[S37911]] holds with constants $\epsilon,c_0,b_0$, then [[S38054]] holds with the same constants.

## Description

Reduction card. Fix $(a,b)$ in range. Let $T$, $p$ and $M$ be as given by S37911, with at least $c_0b^{1+\epsilon}$ annihilated terms.
- $\langle00|_p(W_a\otimes D^b_2)=W_{a-2}\otimes D^b_2$.
- [[S37661]](a) gives $\chi(W_a\otimes D^b_2)=|T|\ge c_0b^{1+\epsilon}+\chi(W_{a-2}\otimes D^b_2)$.

Together with [[S38055]] this factors [[S37912]] through the numeric law. The converse is not known: an optimal decomposition with a large kill set is not produced by a large increment. By [[S38050]](d), kills equal the increment minus the excess of the projected decomposition.

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 2.

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
