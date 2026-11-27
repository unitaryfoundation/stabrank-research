---
id: S34370
aliases: [S34370]
kind: theorem
title: reduction, SC (sparse covering of a positive fraction of triples) implies chi(D^n_3) >= (theta/7) n^(1+eps), hence S33281
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: [S34135]
concludes: [S33281]
related: [S34131, S34132, S34137]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md, attacks/round52-first-rungs/56-referee-47.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, reduction]
lean:
statement_sha: f1a9a66862122951
---

## Statement

If [[S34135]] holds with constants $\varepsilon,\theta>0$, then $\chi(D^n_3)\ge\theta\binom n3n^{\varepsilon-2}\ge\frac\theta7n^{1+\varepsilon}$ for all large $n$; in particular [[S33281]] holds (with any exponent smaller than $\varepsilon$).

## Description

Replaces the proposed card S34137 of line 47, whose Statement concludes the proposed question S34136. S34136 duplicates the conjecture [[S33281]] (line 15) and should not be adopted. The content is unchanged. In an optimal decomposition, each term with $|A_j\cap L_3|\le n^{2-\varepsilon}$ covers at most $n^{2-\varepsilon}$ triples, and SC says such terms cover at least $\theta\binom n3$ triples. Double counting gives the first inequality, and $\binom n3\ge n^3/7$ for $n\ge21$ gives the second.

What the hypothesis contains is discussed in `56-referee-47.md` 4.4. It is sufficient for S33281, not equivalent to it. It also forces either $\chi(\mathbf 1_{E_n})\ge\chi(D^n_3)-1$ or sparse $L_3$-coverage by every optimal decomposition of $\mathbf 1_{E_n}$ ([[S34132]]).

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C6 (proof); checked in `attacks/round52-first-rungs/56-referee-47.md`, 4.2.

## History

- 2026-11-22 created in round 52 by referee line 56, as the re-pointed form of S34137 (line 47).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
