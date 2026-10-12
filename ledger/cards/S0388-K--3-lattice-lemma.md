---
id: S0388
aliases: [S0388]
kind: conjecture
title: K <= 3 lattice lemma
status: refuted
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0103]
related: [S0147, S0385, S0387, S0183, S0106]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open, lattice]
statement_sha: ced10d284fd9cee9
---

## Statement

There is an absolute constant $C$ (possibly $C=2$) such that $a_{\max}(V) \le C$ for every $V$ spanned by an independent family of stabilizer pieces of multiplicity $\le 3$.

## Description

See attacks/round26-towers/02-tall-towers.md Conjecture 4.1.

## Evidence

`attacks/round26-towers/02-tall-towers.md` Conjecture 4.1 and Remark 4.5. Evidence: Prop 4.2(3) ($\mu\le2$ gives $a_{\max}\le2$), Prop 4.4, Example 4.3, [[S0183]].

Round 28 route 02 (`attacks/round28-amax/02-bounds.md` Section 2): exact multiplicity-$3$ spans with $a_{\max}=4$ at $M=6$ ([[S0560]]) and $a_{\max}=6$ at $M=12$ ([[S0561]]), so $C\ge6$ if $C$ exists; the mechanism is the sign chain [[S0562]] (Prop 4.4's single-stabilizer-state protrusion replaced by a signed union of flats). Chains with four and five levels (presented depth $8$, $10$) never exceeded $a_{\max}=6$ in $505$ exact trials (`attacks/round28-amax/data/r28_02_chain_L3_*`, `r28_02_chain_L4_*`); random multiplicity-$3$ tuples on $4$ and $5$ qubits never exceed $2$ (`r28_02_mult_batch_s11.log`).

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 coordinator review (round 26 close): proofs pointer removed from a conjecture card; related and tags filled in.
- 2026-10-06 claimed by round 28 route 02 (attacks/round28-amax/00-brief.md)
- 2026-10-07 round 28 closed: the parenthetical $C=2$ is refuted and $C\ge6$ (S0560, S0561, sign chains S0562); the existence of some constant $C$ remains open (505 exact four- and five-level chains never exceeded $6$). Statement unchanged, back to `stated`.
- 2026-10-10 **refuted** for every constant $C$ in round 29 route 03 (referee route 12): two-strand sign chains are independent multiplicity-$3$ families with $a_{\max}=2(L+1)$ for every $L\ge1$ ([[S0663]], [[S0666]]); route 02's random chains alone give $C\ge18$ (`attacks/round29-depth/02-sign-chains.md`).
- 2026-10-06 round 28 route 02: the parenthetical "possibly $C=2$" is refuted and any $C\le5$ is excluded by exact multiplicity-3 spans with $a_{\max}=4$ ([[S0560]], $M=6$) and $a_{\max}=6$ ([[S0561]], $M=12$, three-level sign chain [[S0562]]); the existence of some constant stays open (four- and five-level chains never exceeded $6$ in $347+158$ exact trials). Status left at `claimed`; see `attacks/round28-amax/02-bounds.md` Section 2.
