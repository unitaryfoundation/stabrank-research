---
id: S1767
aliases: [S1767]
kind: computation
title: unions of layers on 8 qubits - complete optimal lists for the 52 targets with chi <= 3 (max span depth 2, e_min = 2 for 36), chi = 4 exactly for 20 more, the other 439 have chi >= 4
status: proved
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S0101, S0373, S1766]
related: [S0371, S0725, S0182, S0403, S0925, S0727, S1763, S1765, S1768]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_run.py, scripts/r30_08_lift.py]
referees: []
superseded_by:
tags: [exact, computation, 0/1-target, exchange, symmetric, ground-truth]
statement_sha: 56ac64544208c14f
---

## Statement

For the $511$ nonempty $S\subseteq\{0,\dots,8\}$ and $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ on $\mathbb F_2^8$: exactly $52$ have $\chi(t_S)\le3$ ($6$, $17$, $29$ with $\chi=1,2,3$), each with a known complete list of optimal decompositions; every rank-attaining span of these has $e^{\min}(V,t_S)\le2$, and $e^{\min}(t_S)=2$ for exactly $36$ of them ($8$ with $\chi=2$, $28$ with $\chi=3$), each with a single rank-attaining span. For $20$ further targets $\chi(t_S)=4$ exactly ($8$ of them with a depth-$0$ rank-attaining span); the remaining $439$ have $\chi(t_S)\ge4$.

## Description

Lifts by [[S0373]](4) through the four symmetric slices from the complete $n=7$ lists of [[S1766]], run on the box from the exhaustive 4-qubit base (the box's own $n=5,6,7$ results coincide with the laptop's). Reproduces [[S0725]] ($D^8_4$: unique optimum, depth 2) and the unique depth-2 sieve pair of $\mathbf 1_{|x|\equiv1(4)}$ ([[S0182]], [[S0403]]). All 51 targets with $\chi\le3$ and 4-periodic interior have only symmetric optimal decompositions and $\chi=\sigma$ (the symmetric rank), as predicted by [[S1768]] from $n=7$; the 12 periodic targets with $\sigma=4$ have $\chi=4$ and only depth-2 (symmetric) witnesses. Rank-4 lists are not complete: every rank-4 chain starts at a $3\to4$ jump at $n=5$ whose Type-F decompositions were not enumerated, so "ranks $\le4$" is exact for $\chi$ (20 cells) but not for the span lists at $\chi=4$.

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Section 4.4; box `python3 -u scripts/r30_08_run.py logs/r30_08_base4.pkl 8 logs/r30_08_M 8` (308 s), `python3 scripts/r30_08_summary.py logs/r30_08_M_8.pkl 8`, `python3 scripts/r30_08_symspan.py 8 --cmp logs/r30_08_M_8.pkl`.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
