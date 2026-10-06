---
id: S0135
aliases: [S0135]
kind: proposition
title: single-flat families: a_max is the Smith exponent of the realised phase matrix, at most M log2 M - (M-1)
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0101, S0120, S0128]
related: [S0127, S0131, S0130]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: []
superseded_by: S0420
tags: [exact, 2-adic, single-flat, smith]
statement_sha: f82e2db85b9d6579
---

## Statement

Let $B=\{\tau_l\mathbf 1_A\}_{l\le M}$ be independent Clifford phases on one flat $A$, $\mathcal A$ its atoms ([[S0128]]; $B$ is coherent with $\rho=\tau_1$), and $N\in(\mu_4)^{\mathcal A\times M}$ the matrix of atom values of $\bar\tau_1\tau_l$. Then $L_V/L_B\cong\mathrm{tors}(R^{\mathcal A}/NR^M)$, so if $B$ is lattice-rigid ([[S0101]]; in particular if $V$ is rigid) $a_{\max}(V)$ is the largest elementary-divisor exponent of $N$. Since $N\equiv J\pmod\varpi$, $M-1$ elementary divisors are divisible by $\varpi$, and Hadamard's bound gives $a_{\max}(V)\le M\log_2M-(M-1)$; for real phases ($\pm1$ entries, $2^{M-1}\mid\det$) $a_{\max}(V)\le M\log_2M-2(M-1)$; for $M=3$ this gives $a_{\max}\le3$ ($\mu_4$) and $\le2$ (real).

## Description

Reduces single-flat depth to a question about $\pm1$ / $\mu_4$ matrices whose rows are realised by joint level sets of Clifford phases. By [[S0127]] the exponent is $\le2$ when the row set is adjacency-rich; large exponents need thin realised patterns, i.e. phases that are functions of each other, which is the regime where extra rays appear. The first open case of [[S0131]] is $M=4$ real phases with four or five nonempty cells.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Prop 4.6.

Correction 2026-10-05 (round 26 route 04, [[S0420]]): the displayed general bounds are wrong by $M-2$ ($\mu_4$) and $2(M-2)$ (real): since $d_M$ is itself one of the $M-1$ non-unit elementary divisors, $v(d_M)\le v(\det N')-(M-2)$, resp. $-2(M-2)$. The stated real bound gives $2$ at $M=4$, contradicted by the sieve tower square ($a_{\max}=4$, [[S0421]]). The Smith reformulation and the $M=3$ values survive and are restated in [[S0420]].

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-06 coordinator review (round 26 close): deprecated, superseded by S0420 (general bound off by M-2 / 2(M-2)).
