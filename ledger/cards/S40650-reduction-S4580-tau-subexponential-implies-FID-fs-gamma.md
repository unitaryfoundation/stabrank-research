---
id: S40650
aliases: [S40650]
kind: theorem
title: reduction - positive answer to S4580 (tau(V) <= 2^(O(s^c)), c < 1/2) implies FID_fs_c (S40648)
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S4271, S4547]
assumes: [S4580]
concludes: [S40648]
related: [S39404, S40647, S40649]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [reduction, conditioning, fidelity, superspace, NORM-BASED, round62]
lean:
statement_sha: cfc85029b9fb628c
---

## Statement

If there exist $c<\frac12$ and $C>0$ such that $\tau(V)\le2^{Cs^c}$ for every span $V$ of $s\ge1$ full-support phases (positive answer to [[S4580]]), then $c>0$ and [[S40648]] (FID$^{\mathrm{fs}}_\gamma$) holds with $\gamma=c$ and constant $C$.

## Description

NORM-BASED. Together with [[S40649]], connects [[S4580]] cleanly to both [[S39404]] (QUP$_\gamma$) and [[S0023]] through the strictly weaker fidelity conjecture [[S40648]].

Proof: $\tau(V)\ge\dim V$ forces $c>0$. For any unit vector $|v\rangle$ in a span $V$ of $s\ge1$ full-support phases and any superspace $W\supseteq V$ with phase basis $P=(p_1,\dots,p_D)$ attaining $\tau(V)=D/\lambda_{\min}(G(P))$, expanding $|v\rangle=\sum_jc_j|p_j\rangle$ gives $\|c\|_1^2\le D\|c\|_2^2\le\tau(V)$ and $1=\langle v|v\rangle\le\|c\|_1\sqrt{F_{\mathrm{fs}}(|v\rangle)}$, whence $F_{\mathrm{fs}}(|v\rangle)\ge1/\tau(V)\ge2^{-Cs^c}$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.7 (Theorem 11).

## History

- 2026-11-25 created in round 62 by line 07.
