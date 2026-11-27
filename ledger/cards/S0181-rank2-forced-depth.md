---
id: S0181
aliases: [S0181]
kind: theorem
title: rank 2 forced depth: e_min is 0 or 2 for unit-supported targets, and 2 when the support is 4 times any flat in it
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0180]
related: [S0109, S0242, S0105, S0057, S0589]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md, attacks/round36-referee/referee-N59.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, lower-bound]
statement_sha: 850121e70490f603
---

## Statement

Let $t$ be unit-supported ($|t|=1$ on its support $S$), $S$ not a flat, $\chi(t)=2$. Then $e^{\min}(t)\in\{0,2\}$; $e^{\min}(t)=0$ iff $t$ has a rank-2 decomposition with two distinct flats (types (N) or (X) of [[S0180]]); and $e^{\min}(t)=2$ whenever $|S|\ge2^{m(S)+2}$, where $m(S)$ is the largest dimension of a flat contained in $S$. Conversely, for every non-flat $S$ with $\deg\mathbf 1_S=2$ on $\mathrm{aff}(S)$ and every Clifford phase $\tau_0$ on $\mathrm{aff}(S)$, $\chi(\tau_0\mathbf 1_S)=2$.

## Description

First examples of integral targets all of whose rank-attaining decompositions are deep: $e^{\min}(t)$ is forced positive by a counting argument (support versus flats inside it), not by rigidity of a particular span. Applies to $\mathbf 1_{\{|x|\equiv1\ (4)\}}$ for $n\ge7$ ([[S0182]]) and to $D^6_3$ (route file Prop 5.1). This is the rank-2 shadow of the capture phenomenon: a target much larger than any flat it contains cannot be reached at depth $0$ by its own rank. The proof is [[S0180]] plus the fact that $e^{\min}(t)$ is the minimum of the depth over all rank-2 decompositions.

Notes (referee, round 29 route 24). The criterion $|S|\ge2^{m(S)+2}$ (support at least 4 times the largest flat inside it) follows from $|S|\le2^{m(S)+2}-2$ for every distinct-flat decomposition, so $|S|\ge2^{m(S)+2}-1$ already suffices. Hypotheses: unit support (the rigid $t_1$ of [[S0105]] carries $i-1$ and escapes) and $\mathbb Q(i)$ coefficients ([[S0180]]); $0/1$ and $\mu_4\cup\{0\}$-valued targets qualify. For a constant-phase target $t=\mathbf 1_S$, a decomposition of type (X) with $C=A_1\cap A_2\ne\emptyset$ exists iff $\mathrm{codim}_{A_j}C\le2$ for some $j$ (route file Lemma 1.1); a bare symmetric difference of incomparable flats is not enough (two 3-dim subspaces of $\mathbb F_2^6$ meeting in $0$ give $\chi(\mathbf 1_S)\ge3$).

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 1.3.

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0181).

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): $\{0,2\}$ dichotomy, the "4 times" criterion and the converse re-derived; Description notes on the hypotheses and on realisability of type (X) added. Statement unchanged. Status set to refereed.
- 2026-10-30 Edge S0110 dropped: the sealed clauses follow from S0180; only route Thm 1.3(a), not sealed here, cites it; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Correct. Every clause follows from S0180 by taking depths over all rank-2 decompositions; the size bound gives the criterion; the converse is the explicit same-flat pair. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
