---
id: S0405
aliases: [S0405]
kind: theorem
title: split-tree recursion - e_min(f) <= 2 N(f), N = non-Z steps of a hereditary whole-web Pauli split
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100, S4223]
related: [S0209, S0210, S0201, S0185, S4221]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round36-referee/referee-N90.md]
superseded_by:
tags: [exact, 2-adic, projection, exchange, recursion]
statement_sha: 441f748683d6c224
---

## Statement

A split tree for $f\ne0$ is a finite rooted binary tree of vectors with root $f$, in which every internal node $g$ has a Hermitian Pauli $P_g$ with children $\Pi_{\pm P_g}g\ne0$ and $\chi(g)=\chi(\Pi_{+P_g}g)+\chi(\Pi_{-P_g}g)$, and every leaf has rank $1$. Let $N(f)$ be the minimum over split trees of the maximal number of steps with $P_g\ne\pm Z^b$ on a root-to-leaf path. If $f$ has a split tree then: the leaves form a rank-attaining decomposition of $f$; the Paulis along any root-to-leaf path pairwise commute and are independent modulo phases, so a path has at most $\min(n,\chi(f)-1)$ steps; and if $f$ is integral, $e^{\min}(f)\le2N(f)$.

## Description

Route 03 of round 26, Theorem 4.1: the precise form of the second clause of [[S0209]]. Splits are whole-web [[S0203]] splits (trivial invariance allowed); the rank adds up the tree. Commutation along a path: by [[S0400]] every piece of every rank-attaining decomposition of a node lies in the joint eigenspace of the earlier Paulis, and an anticommuting Pauli could not preserve their span. Depth: $Z$-type projections are restrictions, and other projections cost valuation $\le2$ ([[S0201]]). Examples: $W_n$ has a $Z$-only tree, so $e^{\min}(W_n)=0$; the sieve target with $4\mid n$ has $N=1$ and the bound is tight ([[S0404]]). The bent target [[S0402]] and the sieve target with $4\nmid n$ have no split tree. The bound is linear in $n$, so it helps the goal only if almost all steps are $Z$-type, and for the layer they cannot all be ([[S0406]]).

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §4, Def 4.0, Theorem 4.1, Examples 4.2.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N90.md`): Correct. Additivity gives the leaves; Prop 1.1 on the nodes and children gives commutation and independence; $\min_xv$ drops by at most 2 per non-$Z$ step. Every clause checked. |
- 2026-10-31 Per attacks/round36-referee/referee-N90.md, S0141 is listed and never invoked.
- 2026-10-31 S0400 re-pointed to S4223, eigenvector clause only; S0203 dropped, since that clause on the children gives invariance of the split span (N90); see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
