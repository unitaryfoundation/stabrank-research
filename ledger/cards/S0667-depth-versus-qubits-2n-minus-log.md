---
id: S0667
aliases: [S0667]
kind: theorem
title: on n qubits there are stabilizer spans of dimension O(n) with a_max >= 2n - 2 ceil(log2 n) - 4
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0663]
assumes: []
concludes: []
related: [S0664, S0665, S0392]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md]
superseded_by:
tags: [a-max, qubits, counterexample, dichotomy, round29]
statement_sha: 00222fdfdee45d63
---

## Statement

For $L\ge0$ and $n=L+3+\lceil\log_2(L+1)\rceil$ there is a stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ with $\dim V=4L+2$ and $a_{\max}(V)=2L+2$. Consequently, with $a^*(n)$ the largest $a_{\max}$ of a stabilizer span on $n$ qubits, $a^*(n)\ge2n-2\lceil\log_2n\rceil-4$ for $n\ge7$; and $a_{\max}(V)\le n$ fails at $n=11$ ($L=5$, $a_{\max}=12$).

## Description

The explicit two-strand chain of [[S0662]] with $m=L+3$ base qubits and $\lceil\log_2(L+1)\rceil$ level qubits ([[S0663]]). $a^*$ is nondecreasing in $n$ ($V\mapsto V\otimes e_0$ preserves rays and lattices). This answers round 28 route 01 Question 3.7 ("is $a_{\max}\le n$?") negatively; $a_{\max}\le Cn$ is open with $C\ge2$. For the round-29 dichotomy: its second horn (polynomial-dimensional spans with depth $\ge n^{1-\delta}$) holds unconditionally, with linear dimension, so no route through span-only bounds $a_{\max}\le f(n,M)$ can work; only target-specific levers ($A_{01}$, the layer) remain.

## Evidence

- `attacks/round29-depth/03-catch-up.md` Corollary 3.4 (4) and Section 5.

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): the $n=11$ case ($L=5$, $M=22$, $a_{\max}=12$, $|\Sigma|=30$) also computed exactly; $L=0$ ($n=3$) holds by $\mathrm{span}(\mathbf 1,(-1)^{x_0x_1+x_2})$, $a_{\max}=2$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
