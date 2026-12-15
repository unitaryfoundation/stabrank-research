---
id: S47913
aliases: [S47913]
kind: theorem
title: "Exponential approximate stabilizer rank of T powers at every fixed error - rank at least 2^(m/3000) at squared fidelity at least 2^(-m/3000) (settles S41800)"
status: proved
priority: normal
date: 2026-12-14
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040, S47911, S47912]
assumes: []
concludes: []
related: [S41800, S43620, S47914, S47921, S47827, S4552, S41570, S43103]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex, attacks/auto-S41800-projector-chain/README.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, fidelity, exponent, planar-stability, unchecked-import]
statement_sha: 8ae5c62e1f97ce3e
---

## Statement

For every $m\ge1$ and every nonzero $m$-qubit vector $v$ with
$$\frac{|\langle T^{\otimes m},v\rangle|^2}{\|v\|_2^2}\ \ge\ 2^{-m/3000},$$
the stabilizer rank of $v$ is at least $2^{m/3000}$. Consequently $\chi_\delta(T^{\otimes m})\ge2^{m/3000}$ whenever $0\le\delta<1$ and $1-\delta^2\ge2^{-m/3000}$. In particular, for every fixed $0<\delta<1$ and every $K$, $\chi_\delta(T^{\otimes n})\ge n^K$ for all sufficiently large $n$, so [[S41800]] and [[S43620]] hold.

## Description

The second theorem of the manuscript of Labib and Russo, *Exponential lower bounds on approximate stabilizer rank from planar tensor stability*, without its hypothesis: exponential approximate stabilizer rank of $T^{\otimes m}$ at every fixed error below one, with an explicit rate and for every $m$. It settles the fixed-error goal [[S41800]]. Before it the best bound at fixed error was $\Omega_\delta(n^2/\log n)$ ([[S4552]]).

Proof. [[S47911]] is this statement under the assumption that the answer to [[S47901]] is positive, and [[S47912]] is that positive answer. The last sentence: for fixed $\delta<1$ the condition $1-\delta^2\ge2^{-m/3000}$ holds for large $m$, and $2^{m/3000}\ge m^K$ eventually; for [[S43620]] the error $2^{-cm/2-1}$ is at most $\frac12$. $\square$

What it rests on. Every step from [[S47912]] to this card is refereed twice ([[S47903]] to [[S47908]], [[S47910]], [[S47911]]). Two inputs are not: [[S47912]], an import from an unchecked preprint, and the Garcia–Stichtenoth tower [[S47909]], cited from the literature. The effective status is therefore `proved`.

The rate. The proof of [[S47911]] gives $130\cdot0.0582/22356>1/2955$; $1/3000$ is a rounding. At exponentially small error the same argument gives rate $0.01455$ ([[S47914]]); the factor between the two is the cost of the error reduction [[S47910]]. Improving the rate at fixed error is open.

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, subsection "Fixed error without a rounding loss". `attacks/auto-S41800-projector-chain/README.md`, Sections 2 and 8. The two referee reports on [[S47911]] (`attacks/auto-S41800-projector-chain/referees.md`, reports 05 and 06) confirm the deduction of [[S41800]] and [[S43620]] from the first sentence.

## History

- 2026-12-14 created when [[S47901]] was answered by [[S47912]], to carry the unconditional statement. Declared proved; the combination is modus ponens and was not sent to a referee of its own.
- 2026-12-15 the arXiv version of the paper (arXiv:2612.22763) improves the rate to $0.003403$, with a bound linear in the squared fidelity: [[S47921]]. This card stays as the first version of the proof.
