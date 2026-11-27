---
id: S1761
aliases: [S1761]
kind: computation
title: all 63 unions of layers on 5 qubits - exact chi (1,2,3,4 for 6,17,28,12 targets), e_min in {0,2}, e_min = 2 exactly for 20 targets each with a unique optimal decomposition
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S0101, S0373, S1429]
related: [S0030, S0182, S0371, S0721, S0925, S0727, S1760, S1045, S0589, S1860]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_run.py, scripts/r30_08_lift.py, scripts/r30_08_base.py]
referees: [attacks/round30-structure/13-referee-08.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, symmetric, ground-truth]
statement_sha: 2704c7d9e17227ae
---

## Statement

For $S\subseteq\{0,\dots,5\}$, $S\neq\emptyset$, let $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ on $\mathbb F_2^5$. Then $\chi(t_S)\le4$ for all $63$ targets, with $\chi=1,2,3,4$ for $6,17,28,12$ of them; the $\chi=4$ targets are $S\in\{\{1,2,3\},\{1,2,4\},\{0,1,2,3\},\{0,1,2,4\},\{0,1,3,4\},\{0,1,2,3,5\}\}$ and their images $S\mapsto5-S$. For the $51$ targets with $\chi\le3$ the complete list of optimal decompositions is known, and every rank-attaining span $V$ of them has $e^{\min}(V,t_S)\le2$. For all $63$ targets $e^{\min}(t_S)\in\{0,2\}$, and $e^{\min}(t_S)=2$ exactly for the $20$ targets $\{2\},\{2,3\},\{1,2,5\},\{0,2\},\{0,3\},\{1,2\},\{0,1,2\},\{0,2,3\},\{0,2,5\},\{0,1,2,5\},\{0,2,3,5\}$ and their images; each of these $20$ has exactly one optimal decomposition, whose span is rigid with exponents $[0^{\chi-1},2]$.

## Description

Ground truth for [[S0925]] and [[S0727]] on symmetric $0/1$ targets. Method: exhaustive lists at $n=4$ (route 41's enumerator, complete for $\le3$ terms, every $0/1$ target on 4 qubits has $\chi\le3$ by [[S0589]]), then the slice lemma [[S0373]](4) through four symmetric slices of $t_S$: the coordinate slices $t^{(4)}_{S\cap[0,4]}$, $t^{(4)}_{S-1}$ and the two parity slices in the coordinates $(x_1..x_4,\,x_1+\dots+x_5)$, which are again unions of layers; all applicable slices are lifted and cross-checked (identical lists). The 12 targets with $\chi=4$ are jumps: every slice has $\chi\le3$ and all lifts are empty, so $\chi\ge4$; each has a $4$-term witness of depth $0$, so $e^{\min}=0$ (their complete lists are not computed; Type-F decompositions, with no term in a coordinate or parity hyperplane, are not enumerated). Reproduces $\chi(W_5)=3$ (197 decompositions, [[S0030]]), the unique depth-2 decomposition of $D^5_2$ ([[S0721]], [[S0371]]), [[S1429]] at $n=5$ (197 and 1 decompositions, $e^{\min}(t_{3,0})=2$) and the sieve $t_{\{1,5\}}$ ($e^{\min}=0$, [[S0182]]). Observed: $e^{\min}=2$ only when the optimal decomposition is unique; for the $51$ complete targets every span has depth $\le2\le2\log_2\chi$ (so $C=2$ in S0925 is attained at $M=2$ and suffices on this family; at $M=3$ the ratio is $2/\log_23\approx1.26$).

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Section 4.1; `uv run --with numpy python scripts/r30_08_run.py attacks/round30-structure/logs/r30_08_base4.pkl 5 attacks/round30-structure/logs/r30_08_M 4` (2 s; log `logs/r30_08_run5.log` for the first run); base `logs/r30_08_base.log`.

- Referee (round 30 route 13): independent re-computation with own code (`scripts/r30_13_base.py sym` for the exhaustive 4-qubit base, `scripts/r30_13_lift.py` for the four slice lifts, `scripts/r30_13_wit.py` for the 12 four-term witnesses): agree on all 63 targets ($\chi$, number of decompositions, spans, $e^{\min}$, maximal span depth); logs `attacks/round30-structure/logs/r30_13_base.log`, `r30_13_lift.log`.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`); `uses` drops S0589 (to be deprecated; the 4-qubit lists are computed directly, not taken from it). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
