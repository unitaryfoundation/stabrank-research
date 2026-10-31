---
id: S0382
aliases: [S0382]
kind: proposition
title: the universal exchange laws S0156 and S0157 and hypothesis E-star are equivalent to growth bounds on A(M)
status: deprecated
priority: high
date: 2026-10-05
round: attacks/round26-towers
uses: [S0381, S0151, S0152, S0105, S4211]
related: [S0106, S0132, S0125, S0156, S0157, S4215]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: []
superseded_by: S4215
tags: [exact, 2-adic, exchange, lattice]
statement_sha: cd15eae68e519bf1
---

## Statement

(1) [[S0156]] holds with constants $(C,\theta)$ iff $A(M)\le CM^\theta$ for all $M$. (2) [[S0157]] holds with constant $C$ iff $A(M)\le C(1+\log_2M)$ for all $M$. (3) For nondecreasing $f$, hypothesis (E$^\ast_f$) of [[S0155]] holds iff $A(M)\le f(M)$ for all $M$. (4) For every $m\ge1$ there is an integral $t$ with $\chi(t)=2^m$ and $e^{\min}(t)=m$ (from the rigid tower span $V_1^{\otimes m}$ of [[S0105]]), without any assumption on $\chi(t_1^{\otimes m})$.

## Description

Corollary 1.5 of the route file, from [[S0381]]. (3) uses that the deep web of an exchange-stable decomposition is a totally deep exchange-stable web whose depth is its own lattice depth ([[S0151]], [[S0152]]). With the sieve tower ([[S0125]], unrefereed) (4) improves to $e^{\min}(t)=2\log_2\chi(t)$. The obstruction of round 25 ("hereditarily rigid tall tower = totally deep exchange-stable web of polynomial depth = lattice-rigid span with large $a_{\max}$") is exactly: a stabilizer span with $a_{\max}(V)\ge C(\dim V)^\theta$, with no rigidity or rank condition to check.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §1, Corollary 1.5.

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-10 coordinator (round 29): [[S0156]] and [[S0157]] moved from `uses` to `related`; the Statement is an equivalence about them and its proof does not depend on their truth. Both are now refuted (two-strand sign chains, [[S0663]], [[S0665]]), and by this equivalence that is the same fact as $A(M)\ge M/2-1$ ([[S0664]]).
- 2026-10-31 Clause (3) fails at $f(1)<0$, as S0155 did, since $A(1)=0$; corrected as S4215; see attacks/round36-referee/Y5-note.md and attacks/round36-referee/Y5-report.md.
