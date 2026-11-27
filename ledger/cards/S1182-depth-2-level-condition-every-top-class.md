---
id: S1182
aliases: [S1182]
kind: lemma
title: depth-2 level condition for every top-class shape - delta-bar plus the top-class carries plus at most r - |I_0| flats lies in the sum of the Quad spaces of the top-class supports
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S4200]
related: [S0342, S0347, S0144, S0164, S1180, S1181]
proofs: [attacks/round29-depth/29-chi-D72.md]
referees: [attacks/round29-depth/42-referee-29.md]
superseded_by:
tags: [Dicke, 2-adic, F2, structure]
lean:
statement_sha: 3b3062419744e033
---

## Statement

Let $\delta=\sum_{i\le r}c_is_i$ be a decomposition of a $0/1$ vector into primitive stabilizer states in the normal form of [[S0346]], of depth $D=2$, with top class $I_0$ and supports $A_i$. For a flat $A$ let $\mathrm{Quad}(A)\subseteq\mathbb F_2^{N}$ be the space of functions supported on $A$ that have degree $\le2$ in affine coordinates of $A$. Then there are at most $r-|I_0|$ flats (or empty sets) $F_m$ with
$$\bar\delta+\sum_{\{i,k\}\subseteq I_0}\mathbf 1_{A_i\cap A_k}+\sum_m\mathbf 1_{F_m}\ \in\ \sum_{i\in I_0}\mathrm{Quad}(A_i).$$
For $I_0=\{1,2\}$ this is the inequality of [[S0347]]. If $I_0$ is a pair $(A,A)$, a triple of type (I) or (II), a family $(A,A,B,B)$, or a pair $(A,A)$ together with a type (I) or (II) triple, the carry sum lies in $\sum_{I_0}\mathrm{Quad}(A_i)$ and can be dropped; for four or five distinct flats with zero sum it equals $\mathbf 1_{\{x:\ m(x)=2\}}$, $m(x)=\#\{i\in I_0:x\in A_i\}$.

## Description

Add level relation (1) to level relation (2) of [[S0346]] (the private note's level-relations theorem): the odd parts $H_i$ of the top class cancel, the quadrics $Q_i\subseteq A_i$ of the digit lemma lie in $\mathrm{Quad}(A_i)$, and each level-1 term contributes $\mathbf 1_{A_i\setminus H_i}$ and each level-2 term $\mathbf 1_{A_i}$, a flat or empty. Carries: in types (I) and (II) the pairwise intersections are hyperplane cosets of the members; in $(A,A,B,B)$ and in $(A,A)+$triple the cross intersections occur twice; when every point lies in $0$, $2$ or $4$ top supports, $\binom m2$ is odd exactly for $m=2$. The condition is linear in the quotient $\mathbb F_2^N/\sum\mathrm{Quad}(A_i)$, so it is decided exactly by reducing all flats modulo an echelon basis, which is how [[S1180]] uses it. It is only a necessary condition: at $(5,2)$ with three terms it has surviving triples (15 configurations in route 29's count, 19 (orbit representative, triple) incidences in the referee's). The comparison with [[S0347]] is a specialisation, not a dependency: S0347 is the case $g=\mathbf 1_{Q_1}+\mathbf 1_{Q_2}$, and every $g\in\mathrm{Quad}(A)$ has this form. $\mathrm{Quad}(A)=\{\mathbf 1_A f:\deg f\le2\}$ with $f$ an ambient polynomial, of dimension $1+d+\binom d2$.

## Evidence

`attacks/round29-depth/29-chi-D72.md`, Lemma 2.1; script `scripts/r29_29_f2d2.py` (functions `quad_basis`, `echelon`, `solve`). Referee: `attacks/round29-depth/42-referee-29.md` section (a) (level relations (0) to (2) of the private note re-checked line by line; the addition, the flats $A_i\setminus H_i$, the carries of every shape re-derived; independent implementation `scripts/r29_42_ref.py`).

## History

- 2026-10-10 created in round 29 by route 29.
- 2026-10-10 refereed Correct by round 29 route 42 (`attacks/round29-depth/42-referee-29.md`): re-derived from the level relations of [[S0346]]; [[S0347]] moved from `uses` to `related` (comparison only); Description: the "15 surviving triples" count is route 29's convention. Statement unchanged. Status set to refereed.
- 2026-10-30 Round 36: the sealed 'normal form' and level relations of S0346 are the preamble and (L0) to (L2) of S4200, stated there for every 0/1 vector. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
