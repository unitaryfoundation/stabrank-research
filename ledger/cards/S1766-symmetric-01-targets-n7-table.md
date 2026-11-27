---
id: S1766
aliases: [S1766]
kind: computation
title: unions of layers on 7 qubits - complete optimal lists for the 54 targets with chi <= 3 (max span depth 2, e_min = 2 for 36), chi = 4 exactly for 28 more, and chi(t_(3,0)) <= 6 on 7 qubits
status: proved
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S0101, S0373, S1764]
related: [S0371, S0724, S1429, S0182, S0403, S0030, S0925, S0727, S1762, S1763, S1765]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_run.py, scripts/r30_08_lift.py, scripts/r30_08_ub.py]
referees: []
superseded_by:
tags: [exact, computation, 0/1-target, exchange, symmetric, ground-truth]
statement_sha: 30429111df48147b
---

## Statement

For the $255$ nonempty $S\subseteq\{0,\dots,7\}$ and $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ on $\mathbb F_2^7$: exactly $54$ have $\chi(t_S)\le3$ ($6$, $17$, $31$ with $\chi=1,2,3$), each with a known complete list of optimal decompositions; every rank-attaining span of these has $e^{\min}(V,t_S)\le2$, and $e^{\min}(t_S)=2$ for exactly $36$ of them ($8$ with $\chi=2$, $28$ with $\chi=3$), each with a single rank-attaining span. The remaining $201$ have $\chi\ge4$, with $\chi=4$ exactly for $28$ of them ($16$ with a depth-$0$ rank-attaining span). Moreover $\chi(\mathbf 1_{\{|x|\equiv0\ (3)\}})=\chi(t_{\{0,3,6\}})\le6$ on $\mathbb F_2^7$.

## Description

Lifts by [[S0373]](4) through the four symmetric slices from the complete $n=6$ lists of [[S1764]]. Reproduces [[S0724]] ($D^7_3$: unique optimum, depth 2), [[S0182]]/[[S0403]] (the sieve $\mathbf 1_{|x|\equiv1(4)}$ has a unique optimal decomposition, depth 2, from $n=7$ on), $\chi(W_7)=4$ ([[S0030]], here with a depth-0 witness), and $\chi(D^7_2)\ge4$ (consistent with [[S0371]]'s $[5,6]$). The bound $\chi(t^{(7)}_{3,0})\le6$ improves [[S1429]]'s $\le7$: $t_{\{0,3,6\}}=\frac12(\mathbf 1_O-(-1)^{e_2}\mathbf 1_O)-\delta_{\mathbf 1}+t_{\{0,6\}}$, where the sieve pair gives $\mathbf 1_{\{|x|\equiv3(4)\}}=t_{\{3,7\}}$ and $t_{\{0,6\}}=\mathbf 1_{\Lambda_0\cup\Lambda_6}$ is a signed sum of three 4-point flats (exactly verified; its rank is $3$ with 2912 optimal decompositions). Lower bounds beyond $4$ are not obtained: the lifts need complete lists of rank-$4$ slices, and every rank-4 chain starts at a jump at $n=5$ whose Type-F decompositions (no term in a coordinate or parity hyperplane) are not enumerated. The 36 deep targets have 4-periodic interior ($1\in S\iff5\in S$, $2\in S\iff6\in S$), as [[S1762]] forces for the unique ones.

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Section 4.3; same run as S1764 (log `logs/r30_08_run67.log`); census `scripts/r30_08_summary.py logs/r30_08_M_7.pkl 7`; witness printed by `scripts/r30_08_show.py logs/r30_08_M_7.pkl 7 0,3,6`.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
