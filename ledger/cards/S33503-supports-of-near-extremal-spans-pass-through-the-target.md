---
id: S33503
aliases: [S33503]
kind: lemma
title: in a span of a point or a line by r stabilizer states of dimension >= F(r-1)+2 every support passes through the point, resp. through both points or neither
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33501]
assumes: []
concludes: []
related: [S33504]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [structure]
lean:
statement_sha: 2da2cb789ccf5b5a
---

## Statement

Let $r\ge2$ and let $\sigma_1,\dots,\sigma_r$ be stabilizer states whose supports $A_k$ have dimension at least $F(r-1)+2$ ([[S33501]]) and whose span contains $\tau$. (a) If $\tau=\delta_x$, then $x\in A_k$ for every $k$. (b) If $\tau=\delta_x+\omega\delta_y$ with $x\ne y$ and $\omega\ne0$, then for every $k$ either $x,y\in A_k$, or $x,y\notin A_k$ and $x+y$ lies in the direction space of $A_k$.

## Description

Over $\mathbb F_2$ two disjoint affine flats are separated by an affine hyperplane. If $A_1$ misses $x$ (and in (b) contains $y$, or misses $y$ with $x+y$ outside its direction space), restrict to a hyperplane through $x$ that misses $A_1$ (and $y$): the point $\delta_x$ is then spanned by at most $r-1$ states of dimension $\ge F(r-1)+1$, against the definition of $F$. At $r=4$ the threshold is $4$: four states of dimension $\ge4$ spanning a point all pass through it (the double quadratic lift is an example). This is the step that turns local slice information into the global containment $E_a\subseteq A_j$ in [[S33504]].

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 1.4 (Lemma 9).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
