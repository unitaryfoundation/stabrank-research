---
id: S33501
aliases: [S33501]
kind: theorem
title: dimension gap of small spans - F(2)=F(3)=2, F(4)=4, F(r) <= F(r-1)+2; a point is never spanned by three stabilizer states of dimension >= 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S4522]
assumes: []
concludes: []
related: [S33003, S33060, S33502, S33503, S33504]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [structure, full-support, small-n]
lean:
statement_sha: d30a8ba69d4596d5
---

## Statement

For $r\ge1$ let $F(r)$ be the largest value of $\min_j\dim\operatorname{supp}t_j-\dim\operatorname{supp}\tau$ over all stabilizer states $\tau$ and all sets of at most $r$ stabilizer states $t_j$, on any number of qubits, with $\tau\in\operatorname{span}\{t_j\}$. Then $F(1)=0$, $F(2)=F(3)=2$, $F(4)=4$, and $F(r)\le F(r-1)+2$ for $r\ge2$; hence $F(r)\le2r-4$ for $r\ge3$.

## Description

Two terms: a nonzero combination of two non-proportional stabilizer states has support of size at least $2^{\max d-2}$ (line 09's Lemma C argument: a set difference of flats, or the complement of a level set of a $\mathbb Z_4$-quadratic phase, i.e. a nonzero second-order Reed–Muller codeword). Kill step: for $u$ in the direction space of $t$ there is a Pauli $g$ with $X$-part $u$ and $gt=t$; $\frac12(1-g)$ kills $t$, raises by one the dimension of every state whose direction space misses $u$, lowers any other by at most one, and turns $\tau$ into a state of dimension $\dim\tau+1$ when $u\notin V_\tau$. Three terms: if some $u$ kills one term and raises another, reduce to two terms; otherwise all direction spaces coincide, all three terms share one support, and restricting to a complementary flat gives $Q(3)\le3$, against [[S4522]]. Recursion by one kill step. Lower bounds: the quadratic lift $\delta_{00}=\frac12(1+(-1)^{y_1y_2+y_1+y_2})$ and its square. In particular a point is not in the span of three states of dimension $\ge3$, and a line not in the span of three states of dimension $\ge4$; $F$ is unbounded ($F(2^g)\ge2g$).

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 1.2 (Lemmas 3, 4, kill step, Corollary 5) and Section 1.4 (Lemma 7).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
