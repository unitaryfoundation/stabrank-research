---
id: S0833
aliases: [S0833]
kind: theorem
title: a positive answer to S0832 (polynomial integral rank) implies the logarithmic enlargement law S0828, hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0820, S0821, S0831]
assumes: [S0832]
concludes: [S0828, S0023]
related: [S0831]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [reduction, integral-rank, relaxed, round29]
statement_sha: 62c5052d0b77d4ae
---

## Statement

If $\chi_R(t)\le(n\chi(t))^C$ for every integral $t$ on $n\ge2$ qubits, then every stabilizer-spanned $V$ of dimension $M$ has $L_V\subseteq L_S(V')$ for some stabilizer-spanned $V'\supseteq V$ with $\dim V'\le(nM)^{C+1}$; so [[S0828]] holds (with exponent $0$) and, by [[S0831]], [[S0023]].

## Description

Take an $R$-basis $t_1,\dots,t_M$ of $L_V$; $\chi(t_j)\le M$, so each $t_j$ is an $R$-combination of $\le(nM)^C$ stabilizer states; let $V'$ be $V$ plus their span. Its dimension is at most $M+M(nM)^C\le(nM)^{C+1}$ for $n\ge2$, and $L_V\subseteq L_S(V')$.

## Evidence

`attacks/round29-depth/11-enlargement.md` Proposition A.2.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 10): $L_V$ free of rank $M$, $\chi(t_j)\le M$, dimension $\le(nM)^{C+1}$ for $n\ge2$; direction and constants checked. `uses` + S0831 (the second conclusion goes through it). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
