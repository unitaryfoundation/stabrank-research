---
id: S34732
aliases: [S34732]
kind: proposition
title: E-components - the terms of any decomposition of D^n_3 split canonically into groups vanishing on the weights 7, 11, ...; a decomposition with fewer than binom(n,3)/(2C) terms has most triples carried by components with more than K large terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34730, S34731]
assumes: []
concludes: []
related: [S34733, S34557, S0351, S34736]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, structure]
lean:
statement_sha: 23074e9efebfb156
---

## Statement

Let $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$ and let $T$ (coefficients $c_s\ne0$) satisfy $\sum_sc_ss=\delta_{n,3}$ on $\{x:|x|\equiv3\ (4)\}$. Let $\Gamma$ be the graph on $T$ in which $s\sim s'$ iff $\operatorname{supp}s\cap\operatorname{supp}s'\cap E_n\ne\emptyset$. (a) For every connected component $C$ of $\Gamma$, $\sum_{s\in C}c_ss=0$ on $E_n$. (b) Fix $K,D_1$ and call a component *tame* if at most $K$ of its states have odd part of dimension $\ge D_1$. If $|T|<\binom n3/(2C(K,D_1))$, with $C(K,D_1)$ as in [[S34731]], then for more than half of the weight-3 points $y$ every tame component $C$ has $\sum_{s\in C}c_ss(y)=0$. (c) If $T'$ is obtained from a decomposition $T$ of $\delta_{n,3}$ by deleting terms and adding $R'$ terms, and $T'$ is a decomposition in the class of [[S34731]], then $|T|\ge\binom n3/C(K,D_1)-R'$.

## Description

(a): the terms through a point of $E_n$ are pairwise adjacent, so all lie in one component. (b): the tame components are nonzero, in total, on at most $C(K,D_1)|T|$ triples by [[S34730]]. (c): $|T|\ge|T'|-R'$ and [[S34731]].

Readings.
- A decomposition with $o(n^3)$ terms must, for every fixed $K$ and $D_1$, serve most triples through components with more than $K$ large terms. Essential junk is then cancelled along unboundedly long chains of large terms.
- If every optimal decomposition could be brought into the bounded-group class by adding boundedly many terms, the cubic conjecture [[S0351]] would follow. If $\chi(D^n_3)=o(n^3)$, every optimal decomposition needs $\Omega(n^3)$ added terms to enter that class.

So the class of [[S34731]] is far from the general case unless [[S0351]] holds. Together with [[S34733]] (average junk $2^{\Omega(n^{\gamma/3})}$ when $|T|\le n^{3-\gamma}/7$), these are the necessary features of a sub-cubic decomposition proved in line 68.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.4 (Proposition 1.5) and Section 1.7 (Proposition 1.9).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
