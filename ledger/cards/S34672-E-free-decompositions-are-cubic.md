---
id: S34672
aliases: [S34672]
kind: proposition
title: E-free decompositions are cubic - if no support meets the weights 7, 11, 15, ..., every covering term has odd part of dimension at most 9 and at most 130 weight-3 points, so at least binom(n,3)/130 terms
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S34557, S34552, S34132, S34131, S34671]
proofs: [attacks/round52-first-rungs/66-referee-62.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, mod-4]
lean:
statement_sha: a35cc935719a0663
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4,\ |x|\ge7\}$. Let $T$ be a finite set of stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ such that the support $A_s$ of every $s\in T$ satisfies $A_s\cap E_n=\emptyset$. Then every $s\in T$ whose support contains a weight-$3$ point satisfies $\dim(A_s\cap\{x:|x|\text{ odd}\})\le9$ and $|A_s\cap\{x:|x|=3\}|\le130$. Consequently $|T|\ge\binom n3/130$.

## Description

The E-free subclass of the E-simple class of [[S34557]]: every point of $E_n$ has multiplicity $0$. It is cubic. So the question S34557 concerns only decompositions in which some points of $E_n$ have multiplicity exactly $2$, the regime of [[S34552]].

The bound is attained up to a constant. On a $6$-set $B$ the odd vectors have weights $1,3,5$, so the mod-4 sieve pair of [[S34132]] gives $\frac12\mathbf 1_{A_B}+\frac i2S^{\otimes n}\mathbf 1_{A_B}=\mathbf 1_{\binom B3}$, with $A_B$ the odd vectors supported in $B$. Packing $6$-sets that meet pairwise in at most two points (Rödl's packing theorem) and adding $o(n^3)$ basis states gives E-free decompositions with $(\frac1{10}+o(1))\binom n3$ terms. The hypothesis restricts supports, not target values, so it lies outside the mod-4 barrier S34132.

Proof.
- Let $A'=A_s\cap\mathrm{Odd}$. It is a flat (it contains the weight-3 point), of dimension $d'$.
- $e_2(x)=\binom{|x|}2\bmod2$ has degree $\le2$ and is nonzero on $A'$ (it is $1$ at weight $3$). By the minimum distance of $\mathrm{RM}(2,d')$, $|A'\cap\{|x|\equiv3\ (4)\}|\ge2^{d'-2}$.
- The hypothesis gives $A'\cap\{|x|\equiv3\ (4)\}=A'\cap\Lambda_3$.
- Projecting $A'$ bijectively onto $d'$ coordinates gives $|A'\cap\Lambda_3|\le\sum_{j\le3}\binom{d'}j$.
- So $2^{d'-2}\le1+d'+\binom{d'}2+\binom{d'}3$. This holds at $d'=9$ ($128\le130$) and fails for all $d'\ge10$ ($256>176$ at $d'=10$, and the gap grows). Hence $d'\le9$ and $|A_s\cap\Lambda_3|\le130$.
- Every weight-3 point lies in some support, so at least $\binom n3/130$ terms are needed.

## Evidence

`attacks/round52-first-rungs/66-referee-62.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 by referee line 66.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
