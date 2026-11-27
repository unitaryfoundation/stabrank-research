---
id: S35261
aliases: [S35261]
kind: proposition
title: layer-2 support vectors - stabilizer rank is at least one sixth of the active qubits, and bounded-degree support hypergraphs give support at most 2(k(Delta-1)+1) times the rank
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S33171, S35470]
assumes: []
concludes: []
related: [S1125, S0338, S35268]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [support-rank, second-layer, lower-bound, matching]
lean:
statement_sha: bd621215610dfe23
---

## Statement

(a) Let $g\ne0$ be supported on $\{|x|=k\}$ and let $\Delta$ be the largest number of points of $\operatorname{supp}g$ whose supports contain a common coordinate. Then $|\operatorname{supp}g|\le2\big(k(\Delta-1)+1\big)\chi(g)$.
(b) Let $g\ne0$ be supported on $\{|x|=2\}$ and let $n_{\rm act}$ be the number of coordinates $i$ with $x_i=1$ for some $x\in\operatorname{supp}g$. Then $\chi(g)\ge n_{\rm act}/6$.

## Description

(a) A greedy matching in the support hypergraph has at least $|\operatorname{supp}g|/(k(\Delta-1)+1)$ edges; apply the matching bound of [[S35260]].

(b) Let $U$ be the vertex set of a maximum matching of the support graph $G$, so $|U|\le4\chi(g)$ by [[S35260]], and $W$ the other vertices, an independent set. Attach every non-isolated $w\in W$ to one neighbour $u(w)\in U$. The edges $e_w+e_{u(w)}$ form a star forest; on its span, the only weight-2 points are these edges and pairs $e_w+e_{w'}$ with $w,w'\in W$, which are not edges. So restriction to the span (rank does not increase) is a weighted $W$ state on the attached $w$, and [[S33171]] gives $\chi(g)\ge|W_{\rm act}|/2$. Add $|U|\le4\chi(g)$.

Use: at layer 2 the active qubits are $O(\chi)$, so only dense vectors can make the exponent of [[S35268]] reach 2 (Theorem 1.8 of the evidence file). For $D^n_2$ it gives only $n/6$, weaker than [[S32860]].

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Propositions 1.6 and 1.7, Theorem 1.8.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
