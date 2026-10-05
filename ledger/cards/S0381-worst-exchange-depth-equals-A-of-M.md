---
id: S0381
aliases: [S0381]
kind: theorem
title: worst exchange depth at stabilizer rank M equals the worst lattice exponent A(M)
status: proved
priority: high
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101, S0103, S0106, S0380]
related: [S0156, S0157, S0132, S0131, S0155, S0105, S0125]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, lattice]
statement_sha: 75035be32c0734d8
---

## Statement

For every $M\ge1$: $\sup\{e^{\min}(t):\ n\ge1,\ t\in\mathbb Z[i]^{2^n},\ \chi(t)=M\}=A(M)$, where $A(M)=\sup\{a_{\max}(V):V\ \text{stabilizer-spanned},\ \dim V=M\}$ ([[S0106]]). More precisely, for every stabilizer-spanned $V$ of dimension $M$ and every $t_0\in L_V$ there is $t\in\mathbb Z[i]^{2^n}$ with $\chi(t)=M$, $V$ the unique rank-attaining span of $t$, and $e^{\min}(t)=e^{\min}(V,t_0)$.

## Description

$\le$: $e^{\min}(t)$ is a minimum over rank-attaining spans $V'$ of $e^{\min}(V',t)\le a_{\max}(V')$. $\ge$: apply [[S0380]] to a lattice-maximal basis of $V$ and (an odd multiple of) a vector $t_0$ with $e^{\min}(V,t_0)=a_{\max}(V)$. So every stabilizer span is the unique rank-attaining span of generic integral vectors in each lattice class: minimality (hereditary rigidity, exchange-stability, full-rank carries) adds nothing to the worst case, and the universal exchange laws [[S0156]], [[S0157]] are equivalent to growth bounds on $A(M)$ ([[S0382]]). Any route to [[S0045]] through $e^{\min}$ must therefore use structure of the specific target $\mathbf 1_{\Lambda_5}$, or bound $A(M)$ itself.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §1, Theorem 1.4. Coordinator re-checked (2026-10-05 message).

## History

- 2026-10-05 created in round 26 by agent 02.
