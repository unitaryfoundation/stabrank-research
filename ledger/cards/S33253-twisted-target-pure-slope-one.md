---
id: S33253
aliases: [S33253]
kind: proposition
title: the twisted target psi^{B*}_{3,3l} has a pure decomposition with 2l + 2 ceil(l/2) terms (slope 1); every twist for which the block terms are pure differs from psi in at least two rows of every triple, even after local Z-Paulis
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0319, S0326, S32890, S33250]
related: [S33252, S32940]
proofs: [attacks/round52-first-rungs/14-pure-case-adversary.md]
referees: [attacks/round52-first-rungs/28-referee-14.md]
superseded_by:
tags: [W-state, upper-bound, entangled-terms, sign-twist]
lean:
statement_sha: 1f6c2892d0d6d0d2
---

## Statement

(a) For $b=3l$ and the twist $\mathsf B^\star$ of [[S32890]], $\psi^{\mathsf B^\star}_{3,b}$ is a combination of $2l+2\lceil l/2\rceil$ terms of $\mathcal D(3,b)$ with rank-$4$ reduced state on the three $W_3$ qubits. (b) Let $\mathsf B\in\mathbb F_2^{3\times b}$ and a partition of the $b$ qubits into triples be such that, on every triple $B$, the three rows of $\mathsf B$ restricted to $B$ lie in three distinct classes of $\mathbb F_2^{B}/\langle\mathbf 1_B\rangle$ (equivalently, the twisted block terms $D_{\mathsf B}(u\otimes u_B)$, $D_{\mathsf B}(w\otimes w_B)$ have rank-$4$ reduced state). Then for all $a\in\mathbb F_2^3$, $c\in\mathbb F_2^b$, the sign patterns of $(Z^a\otimes Z^c)\psi^{\mathsf B}$ and $\psi_{3,b}$ differ at layer entries in at least two of the three rows of every triple.

## Description

Route file Section 2.5. (a) is the twisted block decomposition of [[S32890]] ($2l$ pure terms) with each point-junk term $|111\rangle\otimes(|f_{B}\rangle+|f_{B'}\rangle)$ replaced by two pure terms ([[S33250]]). So for the signed target the pure slope is at most $1$, while for $\psi$ itself the best known is $\frac43$ ([[S33252]]). (b) says why the twist does not transfer: local $Z$-Paulis add constants to rows or a common vector to all rows, both preserve "three distinct classes", while $\psi$ has one class; and at most one of three distinct classes is $\{000,111\}$. A repair by adding the correction $\psi-\psi^{\mathsf B}$ costs, by the constructions known, $2l$ more pure terms for $\mathsf B^\star$ (total $5l$).

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Proposition 5; line 04 Proposition 3 and its referee (`08-referee-04.md`).

## History

- 2026-11-21 created in round 52 by line 14.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/28-referee-14.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
