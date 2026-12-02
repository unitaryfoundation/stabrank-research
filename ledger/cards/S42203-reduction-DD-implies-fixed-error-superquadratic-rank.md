---
id: S42203
aliases: [S42203]
kind: theorem
title: reduction - Conjecture DD (S42202) implies S41800, via the directional-degree certificate and error reduction for T powers
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S0040, S42200, S41581, S41577]
assumes: [S42202]
concludes: [S41800]
related: [S42206]
proofs: [attacks/auto-S42007-symmetric-rank-methods/04-reduction.md]
referees: [attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md, attacks/auto-S42007-symmetric-rank-methods/06-referee-B.md]
superseded_by:
tags: [reduction, T-state, approximate-rank, polynomial-method]
lean:
statement_sha: e2f2ed389cd371b2
---

## Statement

If Conjecture DD ([[S42202]]) holds with constants $C,\epsilon,\ell$, then $\chi_{1/4}(T^{\otimes M})\ge M^{2+\epsilon/2}$ for all sufficiently large $M$. In particular DD implies [[S41800]].

## Description

Proof (`04-reduction.md`, Steps 2 to 4). (1) With $\delta_1(n)=\frac12n^{-\ell-C/2-1}$ and $k=\lceil n^C\rceil\le2n^C$, $\sqrt k\,\delta_1<n^{-\ell}$, so [[S42200]] gives $\chi_{\delta_1(n)}(T^{\otimes n})\ge k/d\ge n^{2+\epsilon}$. (2) [[S41581]] at $\delta=\frac14$ with an integer $\ell_0\ge\ell+C/2+2$: $\delta_{\ell_0}=c_{\ell_0}m^{-\ell_0}\le\delta_1(m)$ for large $m$, so $\chi_{1/4}(T^{\otimes15^{\ell_0}m})\ge\frac12m^{2+\epsilon}$. (3) [[S41577]] with $\psi=T^{\otimes M_0}$ and $\epsilon=0$ gives monotonicity in the number of qubits, which fills in $M$ not divisible by $15^{\ell_0}$; constants are absorbed by halving $\epsilon$.

Note. DD can only hold with $C\ge2+\epsilon$: at $d=0$, $J_{k,0}=\mathrm{Sym}^k$ (referee B's remark).

Note. The reduction is not the goal restated: DD is a statement about one vector and one explicit, Clifford-invariant subspace, with no minimisation over stabilizer spans.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/04-reduction.md`.

## History

- 2026-12-02 created by agent E (pull request 19).
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`05-referee-A.md`, `06-referee-B.md`), each recomputing the constants of S41581 from its Statement. Two referees because it concludes a goal.
