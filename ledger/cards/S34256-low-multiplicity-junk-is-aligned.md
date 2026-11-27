---
id: S34256
aliases: [S34256]
kind: theorem
title: low-multiplicity junk at the third layer is aligned - two terms whose supports meet in dimension at least 10 with no third support through the junk cancel identically there and share all X-parts of the intersection
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S34250, S34251]
assumes: []
concludes: []
related: [S33562, S33890, S34104, S34106, S34220, S34254]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [Dicke, third-layer, junk, rigidity]
lean:
statement_sha: 6a5469ccc39c20f0
---

## Statement

Let $T$ be a finite set of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle=\sum_{s\in T}c_ss$, all $c_s\ne0$. Let $s,s'\in T$ with $F=A_s\cap A_{s'}$ of dimension $D_F\ge10$, and suppose that no point $x\in F$ of weight $\ne3$ lies in the support of a third element of $T$. Then $c_ss+c_{s'}s'=0$ at every point of $F$, and for every $v$ in the direction space $V_F$ some Pauli operator with $X$-part $v$ stabilizes both $s$ and $s'$.

## Description

The points of $F$ off the weight-$3$ layer are covered by $s,s'$ only, so $c_ss+c_{s'}s'$ vanishes there; $F$ has at most $\sum_{j\le3}\binom{D_F}j$ weight-$3$ points (information-set count, line 31, Lemma 1.2(iii)), fewer than a quarter of $F$ once $D_F\ge10$. So the zero density exceeds $\frac34$, and the two-term spectrum [[S34251]] leaves only case (i): $s\propto s'$ on $F$, i.e. invariance codimension $0$, and [[S34250]](a). Consequently in a decomposition whose junk points all have multiplicity exactly $2$, every pair of supports meeting in dimension $\ge10$ is aligned, and each such pair shares $2^{n-d_s-d_{s'}+D_F}(2^{D_F}-1)$ non-diagonal stabilizers.

The general form is cell rigidity (route file, Proposition 1.9): a cell of $k$ terms whose junk is denser than $\theta^*_k$ ([[S34255]]) in its flat, or contains a large flat, cancels identically and aligns a pair. This is the strongest form in which junk cancellation produces shared stabilizers here; it does not give [[S34104]] or [[S34220]], because the sharing is pairwise and strong diversity is a row bound on squared overlaps ([[S34254]]), and because the tile of [[S0312]] cancels on a thin cell (density $\frac7{16}$, full-rank quadric).

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.6 (Proposition 1.9, Corollary 1.10) and Section 1.7.

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
