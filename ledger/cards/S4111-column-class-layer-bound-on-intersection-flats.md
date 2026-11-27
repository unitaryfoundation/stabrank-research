---
id: S4111
aliases: [S4111]
kind: proposition
title: Decoupled column-class layer bound on intersection flats and the heavy-triple dimension sum
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2560, S2562]
assumes: []
concludes: []
related: [S2565, S2561, S2567, S4064]
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round36-referee/referee-N04.md]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [Dicke, intersection-flat, column-multiplicity, successor]
lean:
statement_sha: 7e0d454c6f4671ee
---

## Statement

Let $1\le k\le n$, let $A_1,\dots,A_r\subseteq\mathbb F_2^n$ be affine flats, let $\emptyset\ne T\subseteq[r]$ with $A_T:=\bigcap_{l\in T}A_l\ne\emptyset$ and $d_T:=\dim A_T$, with the column invariants of [[S2560]].

1. $$|A_T\cap\Lambda_k|\le\binom{s_0(A_T)}k\mathbf 1_{0\in A_T}+\Big(1+\Big(\frac{k-1}2+\frac1k\Big)s_{\max}(A_T)\Big)D_{k-1}(d_T),$$
   where $s_0(A_T)=|\bigcap_{l\in T}C_0(A_l)|$ and $s_{\max}(A_T)\le\min_{l\in T}\max(s_0(A_l),s_{\max}(A_l))$.

2. If $l_1,l_2,l_3$ are distinct with $A_{123}:=A_{l_1}\cap A_{l_2}\cap A_{l_3}\ne\emptyset$, $A_{12}:=A_{l_1}\cap A_{l_2}$, and $T_1$ is an integer with $\dim A_{l_1}-\dim A_{12}\le T_1$ and $\dim A_{12}-\dim A_{123}\le T_1$, then $\dim A_{l_1}\le\dim A_{123}+2T_1$.

## Description

Successor of S2565: what stands of it. Clause 1 is the display of S2565(2), for any non-empty $T$, and clause 2 is the last assertion of S2565(1).

What was wrong. The "in particular" of S2565(2) fails: for $A=\mathbb F_2^{s_0}\times\{(y,y):y\in\mathbb F_2^e\}$, $k=4$, $s_0=T_2-1$, $e\ge T_2$ one has $s_{\max}=2$ and $|A\cap\Lambda_4|=\binom{s_0}4+\binom{s_0}2e+\binom e2>D_4(T_2-1)$. At $T_2=10$, $e=10$ this is $531>256$, and no constant in the $\Theta$ saves it. The flat is realized by adding $\pm\tau\mathbf 1_A$ to any decomposition.

The inequality of S2565(1) has no proof. "Absorbing" is undefined: S2242-S2244 absorb low-dimensional flats, not pairs by affine span, and route 14 Theorem 5.1 is a different statement. The double count also loses up to a factor $2$. If absorbing means deleting the points of absorbed pairs, the inequality is trivial; if the points are kept, it fails for high-dimensional flats (`attacks/round36-referee/referee-N04.md`). So it is dropped, not repaired. S2565 has no live user. For pair-web slicing use S4064.

Proof. Clause 1: [[S2562]](1) applied to the flat $A_T$, and [[S2560]](2) for the two meet relations. At $d_T=0$ both sides are trivial, since $D_{k-1}(0)=1$. Clause 2: add the two inequalities.

## Evidence

- `attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md`, Theorems 1.1 and 3.1.
- `attacks/round36-referee/referee-N04.md`, sections 2 and 4, S2565.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2565.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2565.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Correct. Clause 1 is S2562(1) on the flat $A_T$ with the meet law S2560(2); $d_T=0$ checked by hand; clause 2 adds two inequalities. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
