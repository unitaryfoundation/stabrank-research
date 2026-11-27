---
id: S33892
aliases: [S33892]
kind: lemma
title: singleton class is closed under slicing, so h_k(n) >= h_(k-1)(n-1); at layer 2 a class term covers a matching
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33565, S33286, S33893, S33894]
proofs: [attacks/round52-first-rungs/42-junk-charge-third-layer.md]
referees: [attacks/round52-first-rungs/50-referee-42.md]
superseded_by:
tags: [Dicke, restricted-class, slicing, structure]
lean:
statement_sha: 7d5d6a725dcdce37
---

## Statement

Call a stabilizer state on $n$ qubits a class state if the direction space of its support contains no nonzero vector of weight $\le2$, and let $h_k(n)$ be the least $|T|$ over sets $T$ of class states with $\sum_{|x|=k}|x\rangle\in\operatorname{span}T$. Then (1) $h_k(n)\ge h_{k-1}(n-1)$ for $2\le k\le n$; (2) the weight-2 points of the support of a class state are pairwise disjoint pairs, and a class state whose support has dimension $\le2$ has at most $3$ of them.

## Description

(1) Restricting a class state to $x_1=1$ gives a class state on the other qubits (directions with $v_1=0$, weights unchanged), and the layer-$k$ target restricts to layer $k-1$. So the singleton-class question HW ([[S33565]]) at layer 3 is bounded below by the same question at layer 2. (2) Two weight-2 points sharing an index differ by a weight-2 direction; in a 2-flat three disjoint pairs force a fourth point of weight $6$. So $h_2(n)\ge\binom n2/\lfloor n/2\rfloor$, i.e. $n-1$ ($n$ even), $n$ ($n$ odd), and the hull of the covered pairs is the set of odd sums of those pairs. Inputs of [[S33893]] and of the reduction [[S33895]].

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Section 1.3 (Lemmas 1.3, 1.4).

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/50-referee-42.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
