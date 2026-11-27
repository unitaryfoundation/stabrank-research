---
id: S0584
aliases: [S0584]
kind: theorem
title: A_01(3) = A(3) = 2 - the 0/1 constraint costs nothing at rank 3
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0392, S0421, S0583, S0585, S4220]
related: [S0386, S0182, S0588]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [exchange, lattice, 0/1-target, exact]
statement_sha: 3a322284b6569ab1
---

## Statement

$A_{01}(3)=2=A(3)$ ([[S0585]], [[S0392]]): the $0/1$ target $u'\otimes u'=\mathbf 1_{\{x_0x_1=0=x_2x_3\}}$ on four qubits has $\chi=3$ and $e^{\min}=2$, and no integral target of rank $3$ has $e^{\min}>2$.

## Description

Lower bound: both rank-attaining spans of $u'\otimes u'$ have depth $2$ ([[S0583]]). Upper bound: $a_{\max}(V)\le2$ for every stabilizer-spanned $V$ of dimension $\le3$ ([[S0183]]; $A(3)=2$ in [[S0421]]). Together with $A_{01}(2)=A(2)=2$ (mod-4 indicator for $n\ge7$, [[S0182]]) this shows that the second question of [[S0386]] ($A_{01}=A$?) has a positive answer for $M\le3$; the first value where a gap is possible is $M=4$, where $A(4)\ge4$ and $A_{01}(4)$ is unknown ([[S0588]]). Note that the lower bound rests on an exhaustive enumeration on 4 qubits and the upper bound on the unrefereed [[S0183]].

## Evidence

`attacks/round28-amax/03-target-relative.md` Theorem 2.4.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`); the upper bound is [[S0183]] (unrefereed), the lower bound is [[S0583]] (refereed the same day).
- 2026-10-31 Edge S0183 re-pointed to S4220: the upper bound is $a_{\max}\le2$ in dimension at most 3; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
