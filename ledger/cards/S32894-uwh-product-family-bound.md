---
id: S32894
aliases: [S32894]
kind: proposition
title: the u,w,111 product family for psi_{3,b} costs min_F chi(W_b+F)+chi(W_b-F)+chi(F) >= max(B + chi(F), 2B - chi(F)); the block decomposition attains the bound
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0030, S0301, S0319]
related: [S0350, S32896]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: [attacks/round52-first-rungs/08-referee-04.md]
superseded_by:
tags: [W-state, upper-bound, structure]
lean:
statement_sha: 485455768e0be8a7
---

## Statement

Let $\delta_L=W_3$, $u=\delta_L+|111\rangle$, $w=\delta_L-|111\rangle$ on $L$, $B=\lceil b/2\rceil$, and call a decomposition of $\psi_{3,b}$ a $uwh$-decomposition if each of its terms is $u\otimes r$, $w\otimes r$ or $|111\rangle\otimes r$ with $r$ a stabilizer state on $R$. The minimum size of a $uwh$-decomposition is $m(b)=\min_F\bigl[\chi(W_b+F)+\chi(W_b-F)+\chi(F)\bigr]$ over vectors $F$ on $R$ ($\chi(0)=0$), and for every $F$
$$\chi(W_b+F)+\chi(W_b-F)+\chi(F)\ \ge\ \max\bigl(B+\chi(F),\ 2B-\chi(F)\bigr)\ \ge\ \tfrac32B.$$
For $b=3l$, $l$ even, and $F=\sum_j|f_{B_j}\rangle$ (triples $B_j$ as in [[S0319]]) one has $\chi(F)=\frac B3$, $\chi(W_b\pm F)=B-\chi(F)$, and the bracket equals $2B-\chi(F)=\frac53B$.

## Description

Explains why the block decomposition looks optimal inside its own family: it sits exactly where the trivial bound $\chi(W\pm F)\ge\chi(W)-\chi(F)$ is tight, and lowering the slope $\frac56$ inside the family needs junk $F$ of rank more than $\frac B3$ that makes both $W\pm F$ cheaper than $B-\chi(F)$ plus the gain. Slope $\frac34$ would need $\chi(F)$, $\chi(W+F)$, $\chi(W-F)$ all $\frac B2+o(b)$: three optimal decompositions of $W_b$ pairwise sharing half their terms ([[S32896]]). Proof: grouping by $L$-factor gives $\frac12u\otimes(W+F)+\frac12w\otimes(W-F)-|111\rangle\otimes F$ for $F=\frac{r_1-r_2}2$; then subadditivity of $\chi$ on $(W+F)+(W-F)=2W$, $(W+F)-F=W$, $(W-F)+F=W$. For the block, a CNOT circuit maps $F$ to $W_l\otimes|0\rangle$.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.5, Proposition 9.

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
