---
id: S42097
aliases: [S42097]
kind: computation
title: HALF for k = 7 - the support of any postselected-Clifford image of seven T states contains through each point an affine subspace of codimension at most 3 in its hull, and 3 is attained, so c*(7) = 3
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-k7
uses: [S42095, S42260]
related: [S42094, S42096, S42084]
proofs: [attacks/auto-S42094-half-k7/README.md#01-half-k7, attacks/auto-S42094-half-k7/half_cost7.py, attacks/auto-S42094-half-k7/half_cost7.log]
referees: [attacks/auto-S42094-half-k7/referees.md#02-referee-s42097]
tags: [T-count, T-state, computation, barrier]
statement_sha: 285f27db6f78a477
---

## Statement

With $c^*(k)$ as in [[S42095]], the largest affine cost (codimension in the affine hull of the support) of the support of a postselected-Clifford image of $|T\rangle^{\otimes k}$ at one of its points, $c^*(7)=3$. Together with [[S42095]], the conjecture [[S42094]] holds for every $k\le7$.

## Description

Same parametrisation, quotient reduction and exact zero test as [[S42095]], plus two symmetry lemmas.
- A change of basis of the fibre subspace $D$ is an affine change of coordinates.
- A permutation of the $T$ register maps $(D,l,q)$ to an equivalent triple.

So $d=7$ needs only $l=1^w0^{7-w}$ with all $2^{21}$ forms $q$, and $d=6$ needs one hyperplane per weight. In total $131721495$ functions; $350051$ distinct zero sets in the quotient, with cost histogram $1/42737/301396/5917$ for costs $0$ to $3$. Each maximum is decided exactly: a greedy cover by functionals for upper bounds, and a complete branching search wherever greedy fails.

The lower bound is padding of the $k=6$ value. The reduced script reproduces $k=6$ as a check.

Reading: no gadget of at most seven $T$ states beats one dimension of restriction per two $T$ states. In particular no image of seven $T$ states has cost $4$, which would have meant $1.75$ $T$ per dimension. $k=8$ was not run.

## Evidence

`attacks/auto-S42094-half-k7/README.md#01-half-k7` (Lemmas 6 and 7, cost search, result); `half_cost7.py 7` through `scripts/run_capped.py` (numpy), output in `half_cost7.log`.

## History

- 2026-12-02 Computed by agent B (round `attacks/auto-S42094-half-k7`); awaiting a referee.
- 2026-12-02 Refereed Correct by a fresh-context subagent (`attacks/auto-S42094-half-k7/referees.md#02-referee-s42097`; code read, not re-run). Minors 1 to 3 (Lemma 6 detail, docstring, $k=6$ count check) applied in the proof files.
