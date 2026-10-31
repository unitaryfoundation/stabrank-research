---
id: S4180
aliases: [S4180]
kind: proposition
title: Smith bounds (corrected S0103): e_min(V,t) <= a_max(V) <= l(V) = min v(det E[X,B]), Hadamard over nonsingular minors only, <= M log2 M; zero iff rho_2(V) = M
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S0101]
assumes: []
concludes: []
related: [S0103, S0053]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N35.md]
referees: [attacks/round36-referee/referee-N42.md]
superseded_by:
tags: [exact, 2-adic, exchange, smith-normal-form]
lean:
statement_sha: 6f2f8658c1f7b5a9
---

## Statement

For every stabilizer-spanned $V$ of dimension $M\ge1$ and $t\in L_V$: $e^{\min}(V,t)\le a_{\max}(V)\le\ell(V)=\min_{B,X}v(\det E[X,B])$, where $B$ ranges over stabilizer bases, $X$ over $M$-subsets of points, $E[X,B]$ is the evaluation minor and $v(0)=\infty$. For every stabilizer basis $B$ there is an $X$ with $\det E[X,B]\ne0$, and for every such pair $(B,X)$, $\ell(V)\le v(\det E[X,B])\le\sum_{x\in X}\log_2\mu_B(x)\le M\log_2M$, where $\mu_B(x)$ is the number of supports of $B$ through $x$. Moreover $a_{\max}(V)=\max_{t\in L_V}e^{\min}(V,t)$, and the number of vanishing elementary divisors is $\rho_2(V)=\dim_{\mathbb F_2}\mathrm{span}\{\mathbf 1_A:\tau\mathbf 1_A\in\Sigma(V)\}$, so $e^{\min}(V,\cdot)\equiv0$ iff $\rho_2(V)=M$.

## Description

Corrected form of [[S0103]]. That card sealed the link $\ell(V)\le\min_B\min_X\sum_{x\in X}\log_2\mu_B(x)$ with $X$ over all $M$-subsets, which is false: Hadamard needs a nonzero determinant. Counterexample (`attacks/round36-referee/referee-N35.md` Section 4): on $\mathbb F_2^3$ take $A=\{x_3=0\}$, $C=\{x_3=1\}$, $s_1=\mathbf 1_A$, $s_2=i^{x_1}(-1)^{x_2}\mathbf 1_A$, $s_3=\mathbf 1_C$, so $\ell(V)\ge1$, while $X\subset C$ with $|X|=3$ has $\mu_B\equiv1$ on $X$ and sum $0$.

The only change is that the Hadamard link is stated for nonsingular minors. Every other clause of S0103 stands, including $\ell(V)\le M\log_2M$, because every basis has a nonsingular $M\times M$ minor. No user of S0103 needs the unrestricted form: the cards with a Hadamard sum ([[S0161]], [[S0241]], [[S0440]], [[S1360]]) already restrict to row bases or nonsingular minors, and the rest use $e^{\min}\le a_{\max}$, the bound $M\log_2M$, or the $\rho_2$ count.

Proof: Smith normal form of the incidence matrix of all stabilizer rays of $V$ over the DVR $R$, plus $v(z)\le2\log_2|z|$ for $0\ne z\in\mathbb Z[i]$. The reduction mod $\varpi$ gives the $\rho_2$ clause.

## Evidence

- `attacks/round25-exchange/01-basis-exchange.md` Prop 2.1. Its item (2) repeats the unrestricted $X$; read it with this card.
- `attacks/round25-exchange/08-referee-01.md` Section 3 (the fix, and the re-derivation of every clause).
- `attacks/round36-referee/referee-N35.md` Sections 2 and 4 (clauses that stand, counterexample, repair).

## History

- 2026-10-30 created in round 36 by agent Y2 as the corrected form of S0103 (`attacks/round36-referee/Y2-report.md`).
- 2026-10-30 Created as the corrected form of S0103, with the Hadamard link restricted to nonsingular minors; see attacks/round36-referee/Y2-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N42.md`): Correct. Determinantal divisors of $E_\Sigma$ give $\ell(V)$; Hadamard holds for nonsingular minors; rank mod $\varpi$ gives $\rho_2$. Every clause re-derived. |
