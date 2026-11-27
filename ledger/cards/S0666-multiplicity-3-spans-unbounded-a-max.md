---
id: S0666
aliases: [S0666]
kind: theorem
title: spans with a multiplicity-3 stabilizer basis have unbounded a_max (2L+2 with 4L+2 pieces)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0421, S0562, S0663, S0662]
assumes: []
concludes: []
related: [S0388, S0442, S0560, S0561]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [multiplicity, a-max, counterexample, round29]
statement_sha: 2036ca253d26ac9e
---

## Statement

For every $L\ge0$ there is a stabilizer-spanned $V$ with an independent stabilizer basis of $4L+2$ pieces in which every point lies in at most $3$ supports, and $a_{\max}(V)=2L+2$. So there is no constant $C$ with $a_{\max}(V)\le C$ for all spans with a multiplicity-$\le3$ basis.

## Description

The two-strand chains of [[S0663]] ($L\ge1$) are sign chains, which have multiplicity $\le3$ ([[S0562]]; checked by hand and by `scripts/r29_12_verify.py`). For $L=0$: a two-piece span with $a_{\max}=2$ ([[S0421]]; e.g. $\mathrm{span}(\mathbf 1,(-1)^{x_0x_1+x_2})$ on $3$ qubits, multiplicity $2$). This refutes S0388 for every constant (round 28 had refuted $C\le5$ with [[S0560]], [[S0561]]). The local valuation law at top intersections (round 28 route 02 Section 2.2 verdict, valuations $\{\ge3,2,1,1\}$) is realised at every level and does not bound the number of levels.

## Evidence

- `attacks/round29-depth/03-catch-up.md` Corollary 3.4 (3).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): S0421 added to uses for $L=0$.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. Theorem 3.2 re-derived in full for $L\ge1$; explicit instance non-degenerate; independence and multiplicity $\le3$ checked; $L=0$ checked by hand. |
- 2026-10-30 Referee N40: existence of a non-degenerate chain at every $L$ is its Example. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
