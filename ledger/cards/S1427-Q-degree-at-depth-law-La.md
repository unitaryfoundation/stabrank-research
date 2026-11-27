---
id: S1427
aliases: [S1427]
kind: question
title: degree-at-depth law (L_a) - is deg_eps0(f) <= C (D+1)^a log2(4r) for every decomposition of a 0/1 vector into r states at depth D
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1423]
related: [S1346, S1349, S1422, S1428, S0925]
proofs: []
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [question, approximate-degree, level-counting, MOD3, round29]
lean:
statement_sha: 5f58a9e80788e5c7
---

## Statement

With $\deg_{\epsilon_0}$ as in [[S1423]] (approximate degree over $\mathbb F_2$, uniform measure, the fixed Smolensky constant $\epsilon_0$): for which $a\ge0$ is there $C$ such that $\deg_{\epsilon_0}(f)\le C(D+1)^a\log_2(4r)$ for every $0/1$ vector $f$ and every decomposition $f=\sum_{i\le r}c_is_i$ with $c_i\in\mathbb Q(i)^\times$ and $s_i$ primitive stabilizer states, of depth $D=\max(0,-\min_iv_\varpi(c_i))$? Call the inequality $(\mathrm L_a)$.

## Description

This is the honest form of the second question of [[S1349]] for actual decompositions; the counting form is refuted by [[S1422]] (the top-level relation is met by $r\le(n+1)/4+1$ at $D\ge2\log_2n+2$). [[S1346]] (Sketch) is the law with $(D+1)^a$ replaced by $2^{\lfloor D/2\rfloor+1}$. $a=0$ is equivalent to [[S1423]]. If $(\mathrm L_a)$ fails for every $a$ and $C$, [[S1423]] fails (a counterexample has $\deg/\log_2(4\chi)$ unbounded). With [[S0925]] it gives superpolynomial $\chi(T^{\otimes m})$ ([[S1428]]); alone, with the unconditional $e^{\min}\le A(M)\le M\log_2M$ ([[S0392]]), only $\chi(t_{3,0})\ge n^{1/(2a+2)-o(1)}$. There is no inconsistency between $(\mathrm L_a)$ and S0925: their conjunction is a superpolynomial lower bound, consistent with $\chi(T^{\otimes m})=2^{\Theta(m)}$.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Section 3, Proposition 3.1.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 checked by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Questions): well posed after fix; ADL $\Rightarrow(\mathrm L_0)\Rightarrow(\mathrm L_a)$ for every $a$. Statement (unbuilt) amended: old "For which $a\ge0$ is there $C$ such that ... every decomposition $f=\sum_{i\le r}c_is_i$ into primitive stabilizer states of depth $D=\max(0,-\min_iv_\varpi(c_i))$?", new: $\deg_{\epsilon_0}$ referred to S1423, $c_i\in\mathbb Q(i)^\times$ (the valuation is undefined otherwise), the inequality named $(\mathrm L_a)$. A positive answer (as hypothesis of S1428) means: $(\mathrm L_a)$ holds for some $a$. Question, status stays `stated`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
