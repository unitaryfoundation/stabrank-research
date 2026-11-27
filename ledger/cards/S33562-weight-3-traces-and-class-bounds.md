---
id: S33562
aliases: [S33562]
kind: theorem
title: weight-3 traces of stabilizer terms and class bounds for chi(D^n_3) - bounded reach, bounded dimension, bounded column classes
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S2605, S33286]
assumes: []
concludes: []
related: [S3826, S3827, S33563, S33281, S0309]
proofs: [attacks/round52-first-rungs/31-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/36-referee-31.md]
superseded_by:
tags: [Dicke, third-layer, lower-bound, restricted-class]
lean:
statement_sha: 81a0c50af883ae84
---

## Statement

Let $T$ be a set of stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ on $n\ge4$ qubits. For $s\in T$ with support $A_s=\{x:Hx=\sigma\}$ let $d_s=\dim A_s$, $N(s)$ the coordinates not identically $0$ on $A_s$, and $K(s)$ the largest number of equal columns of $H$. Then $\sum_{s\in T}\min\big\{\sum_{j\le3}\binom{d_s}j,\ \frac13\binom n2K(s),\ \binom{|N(s)|}3\big\}\ge\binom n3$. Consequently: if every $|N(s)|\le R$ then $|T|\ge\max\{n\chi(D^{n-1}_2)/R,\ \binom n3/\binom R3\}$; if every $d_s\le w$ then $|T|\ge\binom n3/\sum_{j\le3}\binom wj$; if every $K(s)\le K$ then $|T|\ge(n-2)/K$.

## Description

Each weight-3 point lies in some support, and $|A_s\cap\Lambda_3|$ is bounded three ways: by an information set ($\le\sum_{j\le3}\binom{d_s}j$), by the column classes of [[S2605]] (for $i\ne j$ the third point $k$ needs $He_k=\sigma+He_i+He_j$, so at most $K(s)$ choices; this is [[S3826]] at $s_0=0$ without its hypothesis), and by the reach. The first reach bound is [[S33286]]. All three classes are calibrations, not progress on [[S33281]]: a linear third layer needs average reach and dimension that these classes exclude. Bounded reach and bounded dimension (the tiles of [[S0309]]) give cubic bounds. $K(s)=1$ (direction space of minimum distance $\ge3$, the singleton class) gives $n-2$, twice the general slope, and is sharp on covering: [[S33563]].

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Section 1.2 (Lemma 1.2, Theorem B).

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/36-referee-31.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
