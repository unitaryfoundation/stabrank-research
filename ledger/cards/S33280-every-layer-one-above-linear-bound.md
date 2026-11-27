---
id: S33280
aliases: [S33280]
kind: theorem
title: chi(D^n_k) >= chi(D^(n-k+2)_2) >= floor((n-k)/2) + 2 for n >= k+5; chi(D^n_3) >= ceil(n/2) for n >= 8
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0311, S0314, S32860]
related: [S0371, S0323, S0372, S32866, S32867, S32874, S1125, S0338, S33281]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, lower-bound, slicing]
lean:
statement_sha: 0bde768703d4fa48
---

## Statement

For all $2\le k\le n$, $\chi(D^n_k)\ge\chi(D^{n-k+2}_2)$. Hence $\chi(D^n_k)\ge\lfloor\frac{n-k}2\rfloor+2$ for every $n\ge k+5$, and $\chi(D^n_3)\ge\lceil\frac n2\rceil$ for every $n\ge8$.

## Description

One above the linear bound [[S0311]] ($\lceil\frac{n-k+1}2\rceil=\lfloor\frac{n-k}2\rfloor+1$) at every layer $k\ge2$. Proof: the restriction $x_n=1$ gives $\chi(D^n_k)\ge\chi(D^{n-1}_{k-1})$ ([[S0314]]); iterate $k-2$ times and apply [[S32860]] at $m=n-k+2\ge7$. At $k=3$, $\lfloor\frac{n-3}2\rfloor+2=\lceil\frac n2\rceil$.

This is the best unconditional lower bound on $\chi(D^n_3)$ that round 52 gets from its layer-2 results. At $m=7$ it uses only $\chi(D^7_2)\ge4=\gamma(3,4)$. For $m\ge8$, i.e. $n\ge k+6$, it rests on $\gamma(3,5)=5$ ([[S0323]], unrefereed computation). The value $\chi(D^8_3)\ge5$ of [[S0371]] needs [[S0328]] and is not used.

The same slicing turns every lower bound $g(m)$ on $\chi(D^m_2)$ into $\chi(D^n_k)\ge g(n-k+2)$, so [[S32866]], [[S32867]], the $\frac47$ of [[S32874]], [[S1125]] and [[S0338]] all hold at every higher layer with the same rate. They hold with no better rate either. A rate gain needs a cross-layer law (route file, Sections 1.7–1.10).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
