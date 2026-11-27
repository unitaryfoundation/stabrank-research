---
id: S33626
aliases: [S33626]
kind: proposition
title: equivariant restriction - if H <= Sym(R) preserves the span of a decomposition of W_a (x) W_b and acts on an H-stable R' through a group containing a Young subgroup, the Young-span bound holds; diagonal and wreath symmetry certify only b/m
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S33620]
related: [S33343, S0319, S1647]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [W-state, symmetry, representation-theory, lower-bound]
lean:
statement_sha: 7e2c3ce07867097e
---

## Statement

Let $T$ be a decomposition of $W_a\otimes W_b$, $a\ge1$, with span $V$. Let $H\le\mathrm{Sym}(R)$ preserve $V$, let $R'\subseteq R$ be nonempty and $H$-stable, and let $\bar H\le\mathrm{Sym}(R')$ be the image of $H$. If $\bar H\supseteq\prod_i\mathrm{Sym}(B_i)$ with $B_i\subseteq R'$, $|B_i|\ge3$, then $|T|\ge1+\sum_{|B_i|\ge6}(|B_i|-1)$. In particular, if $H$ contains the diagonal copy of $\mathrm{Sym}(\ell)$ permuting $\ell\ge6$ disjoint equal blocks in parallel, then $|T|\ge\ell$.

## Description

The restriction $x_{R\setminus R'}=0$ intertwines $H$ and $\bar H$, maps terms to stabilizer states or zero ([[S0373]](1)) and the target to $W_a\otimes W_{|R'|}$; apply [[S33620]] to the restricted span. For the diagonal case take $R'$ to be one fixed position in each block.

Calibration. A span with wreath symmetry $\mathrm{Sym}(m)\wr\mathrm{Sym}(\ell)$ is certified only at $b/m$. The span of the block construction ([[S0319]]) has symmetry containing $\mathrm{Sym}(3)\wr(\mathrm{Sym}(2)\wr\mathrm{Sym}(\ell/2))$ and is certified only at $b/6$, against its true dimension $\frac56b$. So symmetric groups acting on few large orbits give linear certificates with constant below $\frac12$. This does not rule out a better use of wreath symmetry through the base groups (S33622 does that for invariant terms).

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Proposition 33.7 and the example after it.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
