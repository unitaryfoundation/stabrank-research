---
id: S0581
aliases: [S0581]
kind: theorem
title: chi(u tensor u) = 4, so chi(t_2 tensor t_2) = 4 for every n0 >= 4 (S0134 at m = 2, answered yes)
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0378, S0580, S0125]
related: [S0134, S0125, S0182, S0375, S0377, S0582, S0588]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md, attacks/round36-referee/referee-N39.md]
superseded_by:
tags: [exact, tensor, sieve, multiplicativity]
statement_sha: 56d913eedf942666
---

## Statement

With $u=\mathbf 1_{\{|y|\le1\}}$ on three qubits and $t_2^{(n_0)}=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ on $n_0$ qubits: $\chi(u\otimes u)=4$, and $\chi\big(t_2^{(n_0)}\otimes t_2^{(n_0)}\big)=4=\chi(t_2^{(n_0)})^2$ for every $n_0\ge4$. In particular the sieve tower decomposition $t_2^{\otimes2}=\frac14\sum_{\epsilon}s_{\epsilon_1}\otimes s_{\epsilon_2}$ ([[S0125]]) is rank-attaining, and its span $V_2^{\otimes2}$ (rigid, $a_{\max}=4$) is a rank-attaining span of depth $4$ of a $0/1$ target of rank $4$.

## Description

$u'\otimes u$ is the restriction of $u\otimes u$ to the flat $\{y_1=0\}$ of the first factor, so $\chi(u\otimes u)\ge\chi(u'\otimes u)=4$ ([[S0378]], [[S0580]]); the product decomposition gives $\le4$. The restriction chain of [[S0378]] then gives $4\ge\chi(t_2^{(n_0)\otimes2})\ge\chi(t_2^{(4)\otimes2})=\chi(u\otimes u)=4$. This answers [[S0134]] at $m=2$ for every $n_0\ge4$ (the question for all $m$ stays open) and shows that the rigid sieve tower square, unlike the rigid tower $t_1^{\otimes2}$ ([[S0375]]), is rank-attaining: the first known rank-attaining decomposition of depth $2\log_2M$ at $M=4$ in which no exchange is possible inside its own span. Its exchange-minimal depth over other optimal spans is $0$ for $n_0\le6$ (product of two depth-0 decompositions of $t_2$, [[S0182]]) and unknown in $[0,4]$ for $n_0\ge7$ ([[S0588]]).

## Evidence

`attacks/round28-amax/03-target-relative.md` Theorem 3.4 and Remark (b).

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): restriction steps of [[S0378]] re-checked; the last clause rests on [[S0125]] for the depth of $V_2^{\otimes2}$.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Correct. Restriction chain from S0580 checked; S0580's lift step re-proved by hand via a bent-function count; last clause is S0125. |
- 2026-10-30 Referee N39: the last clause is S0125 at $m=2$. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
