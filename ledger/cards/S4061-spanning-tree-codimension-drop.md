---
id: S4061
aliases: [S4061]
kind: lemma
title: Spanning-tree codimension drop for an intersection of affine flats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2345]
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [spanning-tree, codimension-drop, successor]
lean:
statement_sha: a07931cea2c7199c
---

## Statement

Let $A_1,\dots,A_t$ $(t\ge2)$ be affine flats with $A_{[t]}:=\bigcap_iA_i\ne\emptyset$, and let $\mathcal T$ be a spanning tree on $[t]$ rooted at $1$, with edges $(u,v)$ oriented away from the root. Then
$$\dim A_1-\dim A_{[t]}\ \le\ \sum_{(u,v)\in E(\mathcal T)}\mathrm{codim}_{A_u}(A_u\cap A_v).$$
In particular, if every edge has relative codimension at most $c_*$, then $\dim A_{[t]}\ge\dim A_1-(t-1)c_*$, and $\dim A_1>T+(t-1)c_*$ gives $\dim A_{[t]}>T$.

## Description

Clause 2 of the refuted S2345, which stands in full (`attacks/round35-repair/referee-X4.md`). It is a statement about flats, so the decomposition is dropped from the setting.

Proof, from route 03 Theorem 5.1(2),(3). Order the vertices with each parent before its children, and let $B_i$ be the intersection of the first $i$ flats. If $u_i$ is the parent of the $i$-th vertex $l_i$, then $B_{i-1}\subseteq A_{u_i}$, so
$$\dim B_{i-1}-\dim B_i=\mathrm{codim}_{B_{i-1}}(B_{i-1}\cap A_{l_i})\le\mathrm{codim}_{A_{u_i}}(A_{u_i}\cap A_{l_i}).$$
All these intersections contain $A_{[t]}$, so none is empty. Sum over $i$. Do not use the dual display in the sealed proof of S2345: it is loose. The chain $B_i$ is the proof.

## Evidence

`attacks/round31-argon/03-dicke-code-merging-multiplicity.md` section 5.2, proof of Theorem 5.1(2),(3).

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2345, clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Correct. Chain $B_i$: $X/(X\cap Z)$ injects into $Y/(Y\cap Z)$ for $X\subseteq Y$; telescoping from the root gives the bound. |
- 2026-10-30 Round 36 referee N45: S0041 never invoked, the card is about flats only; removed. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
