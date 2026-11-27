---
id: S34132
aliases: [S34132]
kind: proposition
title: mod-4 barrier at the third layer, 1_{|x| = 3 mod 4} has rank <= 2 and equals delta_(n,3) off the weights 7, 11, 15, ...
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S0182, S0134, S0312, S0311, S34131]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/56-referee-47.md]
superseded_by:
tags: [Dicke, barrier, mod-4, junk, third-layer]
lean:
statement_sha: 3ca19e0f270fdb16
---

## Statement

For all $n\ge3$, let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4,\ |x|\ge7\}$. Then $\chi(\mathbf 1_{\{|x|\equiv3\,(4)\}})\le2$, $\mathbf 1_{\{|x|\equiv3\,(4)\}}=\delta_{n,3}+\mathbf 1_{E_n}$, and consequently $|\chi(D^n_3)-\chi(\mathbf 1_{E_n})|\le2$.

## Description

$\mathbf 1_{\{|x|\equiv k\,(4)\}}=\frac12\mathbf 1_P+\frac12 i^{-k}\,i^{|x|}\mathbf 1_P$ with $P$ the parity class of $k$. Both terms are stabilizer states: $i^{|x|}\mathbf 1_P$ is a $Z^{\otimes n}$-projection of $(|0\rangle+i|1\rangle)^{\otimes n}$. This is the mod-4 sieve vector ([[S0182]], [[S0134]]); for $k=3$, $n=7$ it is the tile identity of [[S0312]]. Meaning as a barrier: any lower-bound argument whose hypotheses on the target involve only its values outside $E_n$ applies equally to a rank-2 vector, so it proves at most $2$. Lower-bound power lies only in the vanishing equations on $E_n$. [[S0311]] uses them through the $W$ theorem on pair faces. This sharpens the slogan that "junk must cancel": only the junk on $E_n$ counts, and [[S34131]] shows that large covering terms carry a lot of it.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C1.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/56-referee-47.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
