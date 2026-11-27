---
id: S33681
aliases: [S33681]
kind: theorem
title: reduction - the bounded-excess l2 coefficient bound S33537 implies weak W-stability S33230 (part (a) of S33536, split off)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060, S33531]
assumes: [S33537]
concludes: [S33230]
related: [S33536, S33680, S33532, S33062]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md, attacks/round52-first-rungs/35-referee-30.md]
referees: []
superseded_by:
tags: [W-state, stability, reduction, NORM-BASED]
lean:
statement_sha: 186130e3392c43af
---

## Statement

S33537 implies S33230. Precisely: let $C$ be a constant for which S33537 holds, let $m_K$ be as there, and let $w$ be the least integer with $(w+2)^22^{-w-1}<1/C$. Then $\mathrm{ex}_w(m)>K$ for every $K\ge0$ and every $m\ge\max(m_K,2K+2)$.

## Description

This is part (a) of [[S33536]], put in a card of its own. Under the ledger protocol `assumes` is a joint hypothesis and alternative hypotheses get separate cards. S33536 lists S33537 and S33538 jointly, and S33538 is refuted ([[S33680]]), so as wired the valid part would hang on a false hypothesis.

Proof (NORM-BASED, two lines). Pairing decompositions are optimal and have the unique representation with $\sum|\hat c_t|^2=1$, so $C\ge1$ and hence $w\ge5$. Suppose $S$ has all support dimensions $\ge w+1$ and $|S|\le\lceil m/2\rceil+K\le m$. Then [[S33531]](i), with $(d+1)^22^{-d}$ nonincreasing for $d\ge2$, gives $m\le C|S|(w+2)^22^{-w-1}<m$. With [[S33062]] the conclusion gives $\chi(D^n_2)-\frac n2\to\infty$.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.8 (Proposition 10(a)); checked in `attacks/round52-first-rungs/35-referee-30.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 (wave 3) by referee line 35 as the split-off part (a) of S33536. Proposed: deprecate S33536 with `superseded_by: S33681`; its part (b) (S33538 implies S33122) is a correct implication from a refuted hypothesis.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
