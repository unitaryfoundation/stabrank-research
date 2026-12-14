---
id: S44741
aliases: [S44741]
kind: conjecture
title: Conj E_2 - superquadratic approximate rank of T powers at error 2^(-m^2), the first rung of the error ladder that is not known
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41800, S43620, S44740, S44744, S44743, S4552, S41585, S41583, S42080, S47908, S47914]
proofs: []
referees: []
superseded_by: S47914
tags: [T-state, lower-bound, approximate-rank, error-ladder]
lean:
statement_sha: 36aef9d7c1ca65dc
---

## Statement

There is $\epsilon>0$ such that $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$, with $\chi_\delta$ the approximate stabilizer rank of [[S0040]].

## Description

A rung below the goal. The goal [[S41800]] implies ESR ([[S43622]]), and ESR ([[S43620]]) implies E$_2$ ([[S44744]]). No implication back is known: with the error reduction [[S41581]], an error $2^{-m^2}$ on $m$ qubits corresponds to a constant error on $2^{\Theta(m)}$ qubits, where a rank $m^{2+\epsilon}$ says nothing (see [[S44743]] for the errors that do give the goal).

Why this rung. For every $B>2$ the same statement at error $2^{-m^B}$ is a theorem ([[S44740]]). At error $2^{-m^2}$ the two known methods give the same order and neither is superquadratic:
- integrality ([[S41585]], through [[S44740]](2)): $m^2/(4\log_2m)$;
- the chain theorem [[S4552]], valid at every fixed error: $t\log_2(2t)\ge(\frac\beta8-o(1))m^2$.

So E$_2$ asks for the first rank bound at a tiny error that neither method gives. Refuting E$_2$ would refute ESR and the goal.

The family. Write E$_B$ for the statement with error $2^{-m^B}$. E$_B$ implies E$_{B'}$ for $B'\ge B$; ESR implies E$_B$ for $B\ge1$; E$_B$ with $B<1$ implies ESR. Only E$_2$ is carded: it is the weakest open member with $B\ge1$.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`, Corollary 2 and the remarks after Proposition 3.

## History

- 2026-12-03 stated in the owner's session (claim S41800, pull request 142; ids S44540 to S44579 at the time). It is rung R2 of the chain-card audit (`attacks/audit-2026-12-03-chain-cards/README.md`, pull request 138).
- 2026-12-03 renumbered from S44541 to S44741 by the coordinator. Pull requests 141 and 142 were merged with the same four ids S44540 to S44543, and the build rejected the duplicates; pull request 141 has the lower number and keeps them. The Statement is unchanged. The reduction from ESR is now [[S44744]].
- 2026-12-14 settled: true, by [[S47914]], which is [[S47908]] (refereed twice, both referees confirming that this card follows) combined with the import [[S47912]] from the preprint *Arithmetic tensor geometry*, whose proof is unchecked here. Closed with [[S41800]] at the owner's request, as `deprecated` with `superseded_by: S47914` by the convention of [[S41810]]: it is settled, not withdrawn.
