---
id: S33092
aliases: [S33092]
kind: lemma
title: quadratic cap - chi(D^n_2) <= (n+1)^2/8 for n >= 2, and <= n^2/8 for even n >= 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0030, S0320, S0371]
related: [S0338, S33093]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: [attacks/round52-first-rungs/21-referee-12.md]
superseded_by:
tags: [Dicke, second-layer, upper-bound]
lean:
statement_sha: f4de2e7c4fb243dc
---

## Statement

$\chi(D^n_2)\le(n+1)^2/8$ for every $n\ge2$, and $\chi(D^n_2)\le n^2/8$ for every even $n\ge4$.

## Description

The three-part edge split of [[S0320]] with a block of size $4$ and $\gamma(4,m)\le\chi(W_4)\chi(W_m)=2\lceil m/2\rceil$ ([[S0030]]) give $\chi(D^{m+4}_2)\le\chi(D^m_2)+2+2\lceil m/2\rceil$; induction from $\chi(D^2_2)=1$, $\chi(D^3_2)=\chi(D^4_2)=\chi(D^5_2)=2$, $\chi(D^6_2)=3$ ([[S0371]]). Routine and not new as a growth rate ([[S0338]] records $c^*_2\le\frac3{16}$); recorded only as the explicit cap used in [[S33093]].

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.3 (Lemma U).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/21-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
