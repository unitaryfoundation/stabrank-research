---
id: S33370
aliases: [S33370]
kind: lemma
title: stabilizer states of the odd space of a qubits orthogonal to W_a - balanced values on the frame points; counts 56, 926, 33719 non-orthogonal at a = 3, 4, 5
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0326]
related: [S32800, S33372]
proofs: [attacks/round52-first-rungs/18-theorem-A-general-a.md]
referees: [attacks/round52-first-rungs/26-referee-18.md]
superseded_by:
tags: [W-state, structure, counting]
lean:
statement_sha: b25a4d8689498e30
---

## Statement

Let $a\ge2$, $O_a\subseteq\mathbb F_2^a$ the odd-weight strings, $\mathcal O_a=\operatorname{span}\{|x\rangle:x\in O_a\}$, $W_a=\sum_{i\le a}|e_i\rangle$. (a) A stabilizer state $\beta\in\mathcal O_a$ with support flat $A$ is orthogonal to $W_a$ iff, among its values at the points $e_i\in A$, the values $\pm u$ occur equally often and the values $\pm iu$ occur equally often, for any one of these values $u$. (b) For a $k$-flat $A\subseteq O_a$ with $t=|A\cap\{e_1,\dots,e_a\}|$, exactly $p_t2^{(k^2+3k)/2}$ of the $2^{(k^2+3k)/2}$ stabilizer states with support $A$ are orthogonal to $W_a$, where $p_t=(\binom t{t/2}2^{-t})^2$ for even $t$ and $p_t=0$ for odd $t$. (c) The numbers of stabilizer states of $\mathcal O_a$ (up to phase) not orthogonal to $W_a$ are $56$, $926$, $33719$ for $a=3,4,5$, out of $60$, $1080$, $36720$.

## Description

Route file Section 1.2 (Lemma 1) and 1.8. The frame points $e_1,\dots,e_a$ are affinely independent in $O_a$, so the relative values of a stabilizer state at the frame points in its support are independent uniform fourth roots of unity over the states with that support; rotating fourth roots by $45$ degrees turns them into pairs of independent signs, whence $p_t$. Summing over flats with Möbius inversion on Gaussian binomials gives a closed finite formula for every $a$. At $a=3$ this is Lemma 2 (a) of line 01 ([[S32800]]): $4$ orthogonal states. Used to set up the general-$a$ Theorem A, [[S33372]].

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Sections 1.2 and 1.8 (hand counts at $a=4$: $4+30+48+72=154$ orthogonal; $a=5$: $11+230+1120+1640=3001$).

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/26-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
