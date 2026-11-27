---
id: S34642
aliases: [S34642]
kind: theorem
title: tau_3(4) = 8, so tau_3(l) = 2l for l <= 4 - proved by hand with Theorem 48.1 applied plane by plane
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33460, S33623, S34070, S34072, S34073, S34430, S34433, S34435, S34641, S34643]
related: [S33622, S33624, S34436, S34437, S34610, S34644, S34647, S34640]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: [attacks/round52-first-rungs/72-referee-65.md]
superseded_by:
tags: [pencil, W-state, exact, entangled-terms]
lean:
statement_sha: 80b1335dd23d7f00
---

## Statement

$\tau_3(4)=\chi_{\rm sub}(W_3\otimes\mathbb C^4_{(1)})=8$. Equivalently, $\chi\big(W_3\otimes(t_1|1000\rangle+t_2|0100\rangle+t_3|0010\rangle+t_4|0001\rangle)\big)=8$ for every $t\in\mathbb C^4$ linearly independent over $\mathbb Q(i)$.

## Description

Answers the first open cell of the growth question ([[S34433]] gave $\{7,8\}$). Suppose $\tau_3(4)=7$ (a $+1$ step). By [[S34641]] each of the seven terms is of kind $H_d$ (Schmidt rank $4$ on the plane $H_d=(E\setminus d)\cup\{\bar d\}$) or $L_{dd'}$ (Schmidt rank $2$ on $\{d,d'\}\subseteq E$). Four rules: (R1) the drop-2 restriction to $G_{d''d'''}$ kills the $L_{dd'}$ terms, so there is at most one of each ([[S34435]](d)), at most six in all; (R2), (R3) ([[S34643]] at $\ell=4$): for every covered column $y$ the terms missing $y$ span at most a plane of $V/U$, and such a set has at most $4$ terms; (R4) three terms of kind $H_d$ that are dependent mod $U$ give a relation $a_1M_1+a_2M_2+a_3M_3=hf^T$ among scaled two-qubit Cliffords, excluded by Theorem 48.1 ([[S34072]]). Some $n_d\ge1$; the column $\bar d$ is covered only by the $H_d$ terms, so (R2)+(R3) give $n_d\ge3$; the column $d$ is missed by all of them, so (R2) makes three of them dependent mod $U$, against (R4).

Consequences in [[S34644]]: $\tau_3(6)\ge11$ (first open instance of [[S34437]]) and $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$. The six-term relation of [[S34436]]/[[S34610]] lives on one plane $H_d$ and is excluded by the same count. Nothing new for R1 or R2 beyond one additive unit in the invariant-term class of [[S33622]].

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, Theorem 65.5 (with 65.1–65.4).

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/72-referee-65.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
