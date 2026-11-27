---
id: S1764
aliases: [S1764]
kind: computation
title: unions of layers on 6 qubits - complete optimal lists for the 55 targets with chi <= 3 (max span depth 2), chi = 4 exactly for 24 more, 48 open in [4,6]
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S0101, S0373, S1761]
related: [S0371, S0722, S0723, S1429, S0182, S0925, S0727, S1762, S1763, S1765]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_run.py, scripts/r30_08_lift.py]
referees: [attacks/round30-structure/13-referee-08.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, symmetric, ground-truth]
statement_sha: d74247022f511cd4
---

## Statement

For the $127$ nonempty $S\subseteq\{0,\dots,6\}$ and $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ on $\mathbb F_2^6$: exactly $55$ have $\chi(t_S)\le3$ ($6$, $17$, $32$ with $\chi=1,2,3$), and for each of them the complete list of optimal decompositions is known; every rank-attaining span of these $55$ has $e^{\min}(V,t_S)\le2$, and $e^{\min}(t_S)=2$ for exactly $30$ of them ($7$ with $\chi=2$, $23$ with $\chi=3$), each of which has a single rank-attaining span. The other $72$ have $\chi\ge4$; for $24$ of them $\chi=4$ exactly, $18$ of these having a depth-$0$ rank-attaining span ($e^{\min}=0$).

## Description

Lifts by the slice lemma [[S0373]](4) through the four symmetric slices (two coordinate, two parity; route file Lemma 1.1) from the complete $n=5$ lists of [[S1761]]; an empty lift from a slice of rank $r$ with a complete list proves $\chi>r$. Reproduces the unique depth-2 optima of $D^6_2$ ([[S0722]]) and $D^6_3$ ([[S0723]]), $t^{(6)}_{3,0}$ unique with depth 2 and $\chi(t^{(6)}_{3,1})\in[4,6]$ ([[S1429]]), and the sieve $\mathbf 1_{|x|\equiv1(4)}$ with 36 decompositions and $e^{\min}=0$ ([[S0182]]). The 30 deep targets all have 4-periodic interior ($1\in S\iff5\in S$); for the 28 with a unique optimal decomposition this is forced by [[S1762]], and their depth $\le2$ by [[S1763]]. The $\chi=4$ cells $\{1,2,3,5\}$, $\{0,1,2,3,5\}$, $\{0,1,2,3,5,6\}$ and their images $S\mapsto6-S$ have only depth-2 witnesses so far.

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Section 4.2; `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_08_run.py attacks/round30-structure/logs/r30_08_M_5.pkl 7 attacks/round30-structure/logs/r30_08_M 4` (log `logs/r30_08_run67.log`), census `scripts/r30_08_summary.py logs/r30_08_M_6.pkl 6`.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
