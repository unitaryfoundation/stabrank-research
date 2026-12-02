---
id: S42004
aliases: [S42004]
kind: theorem
title: reduction - RG (S41575) with any witness gives chi_(delta/2)(T^m) >= rho^floor(m / (A log^4 m)), hence the fixed-error goal S41800
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41576-referee
uses: [S0001, S0040, S41576, S41577, S42003]
assumes: [S41575]
concludes: [S41800]
related: [S41584, S41582]
proofs: [attacks/auto-S41576-referee/04-synthesis-and-rate.md]
referees: [attacks/auto-S41576-referee/06-referee-S42004.md]
superseded_by:
tags: [reduction, T-state, lower-bound, approximate-rank, transfer, synthesis]
lean:
statement_sha: 7c82f7abe2a0bf6c
---

## Statement

Assume [[S41575]] holds with an integer $j\ge1$, a unit vector $\Psi\in V_j$, $\rho>1$ and $0<\delta<1$. Let $A_{3j}$ be the constant of [[S42003]] for $3j$ qubits and put $A=A_{3j}(1+\log_2(2/\delta))^4$. Then for every $m\ge2$
$$\chi_{\delta/2}(T^{\otimes m})\ \ge\ \rho^{\lfloor m/(A\log_2^4m)\rfloor}.$$
In particular $\chi_{\delta/2}(T^{\otimes m})\ge m^3$ for all sufficiently large $m$, so [[S41800]] holds.

## Description

What it is. The step from the three clauses of [[S41576]] to the goal when the witness $\Psi$ of RG is an arbitrary vector and not an exact Clifford+$T$ state. [[S41576]] lists [[S41800]] in `concludes`, and its referee pointed out that for a general witness this rests on a synthesis bound quoted in its Description and not carded. This card carries that step on carded statements only.

Proof. Let $N=\lfloor m/(A\log_2^4m)\rfloor\ge1$ (for $N=0$ the claim is trivial). Then $N\le m$: indeed $A\ge16A_{3j}\ge16$, because $1+\log_2(2/\delta)>2$ and $A_{3j}\ge1$ in [[S42003]], and $\log_2m\ge1$. By [[S42003]] with $\epsilon=\delta/(2N)\le\frac12$ there are $\theta$ and a circuit $C_1$ with at most $A_{3j}\log_2^4(2N/\delta)$ gates $T$ and $\|C_1|0\rangle-e^{i\theta}\Psi\|\le\delta/(2N)$. Tensor powers of unit vectors satisfy $\|\bigotimes a_i-\bigotimes b_i\|\le\sum\|a_i-b_i\|$, so $C_1^{\otimes N}$ prepares $e^{iN\theta}\Psi^{\otimes N}$ within $\delta/2$ with at most $NA_{3j}\log_2^4(2N/\delta)\le NA\log_2^4m\le m$ gates $T$; here $\log_2(2N/\delta)\le(1+\log_2(2/\delta))\log_2m$ because $N\le m$ and $\log_2m\ge1$. So $m\ge\tau_{\delta/2}(e^{iN\theta}\Psi^{\otimes N})$, and [[S41577]] with $\delta_1=\epsilon=\delta/2$ gives $\chi_{\delta/2}(T^{\otimes m})\ge\chi_\delta(e^{iN\theta}\Psi^{\otimes N})$. A phase does not change $\chi_\delta$, and $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ by the first clause of [[S41576]].

For an exact Clifford+$T$ witness the third clause of [[S41576]] gives the better bound $\rho^{\lfloor m/t\rfloor}$. With a logarithmic synthesis bound in place of [[S42003]] the exponent $4$ becomes $1$. Nothing here bears on whether RG holds.

## Evidence

`attacks/auto-S41576-referee/04-synthesis-and-rate.md`, Proposition B.

## History

- 2026-12-02 created by the autonomous agent (run 12) to close Remark 1 of `attacks/auto-S41576-referee/03-referee-S41576.md`. Not refereed.
- 2026-12-02 referee (`attacks/auto-S41576-referee/06-referee-S42004.md`, fresh-context subagent): Correct. Every inequality and floor was checked, as were the application of S41577 to the phase-rotated vector, phase invariance of $\chi_\delta$, and the use of the first clause of S41576. The referee found one step asserted without reason, "$N\le m$", which needs a lower bound on the constant of S42003; it is true, and the sentence giving the reason is now in the proof, with "$A_q\ge1$" added to the Statement of S42003 before any build sealed it. The referee also notes that [[S41576]] and this card now both carry the edge from S41575 to S41800. Status set to refereed; `ledger/build.py` not yet run on this card.
