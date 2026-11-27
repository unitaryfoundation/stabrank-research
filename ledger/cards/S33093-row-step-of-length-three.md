---
id: S33093
aliases: [S33093]
kind: theorem
title: row step of length three - chi(D^n_2) >= chi(D^(n-3)_2) + 1 for every n >= 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S33092]
related: [S32862, S0366, S32960, S0031, S33094, S33095]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: [attacks/round52-first-rungs/21-referee-12.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, row-step]
lean:
statement_sha: 81672362b4f3fa71
---

## Statement

Let $n\ge3$ and let $T$ be a finite set of stabilizer states on $n$ qubits whose span contains $\delta_n=\sum_{|x|=2}|x\rangle$. If the support of some $s\in T$ has a direction $u$ (an element of the direction space of the affine support) of Hamming weight at least $3$, then $|T|\ge\chi(D^{n-3}_2)+1$; otherwise $|T|\ge\lceil n(n-1)/8\rceil$. Consequently $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ for every $n\ge3$ (with $\chi(D^0_2)=\chi(D^1_2)=0$).

## Description

Every direction $u$ of a stabilizer state $s$ is the $X$-part of an element $(u,b)$ of its Lagrangian (the phase difference $q(x+u)-q(x)$ is a constant plus twice an affine form). Project with the sign of $\sigma_{(u,b)}$ that kills $s$, then restrict three coordinates of $\operatorname{supp}u$ to $0$: on that slice $\sigma_{(u,b)}\delta_n$ vanishes, since $x+u$ has three ones there, so the image of $\delta_n$ is exactly $\frac12\delta_{n-3}$, with no junk, and it lies in the span of the images of the other $|T|-1$ terms. If no term has such a direction, every direction space has dimension $\le2$ (three echelon basis vectors sum to weight $\ge3$), so every term covers at most $4$ edges and $|T|\ge\binom n2/4$, which exceeds $\chi(D^{n-3}_2)\le(n-2)^2/8$ ([[S33092]]). It is the case $|a|\ge3$ of the computation in [[S32862]](c), read with the Dicke floor $\chi(D^{n-3}_2)$ instead of a $W$ floor; the $D^n_2$ analogue of the $\gamma$ row step of [[S0366]] / [[S32960]], with step $3$ instead of $2$ (two restrictions leave one junk point, and junk robustness fails at $\delta_3+|0\rangle=\mathbf 1_{E_3}$). One term per three qubits never moves the slope; the content is strict growth over every gap of three, which gives superadditivity up to one whenever a block has at most six qubits ([[S33094]]). Multi-term generalisation: [[S33095]].

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.4 (Theorem 3 and Remarks).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/21-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
