---
id: S33034
aliases: [S33034]
kind: theorem
title: common frame gives |T| >= 4 chi(phi)/3, common junk basis gives 8 chi(phi)/7, and sum over rank-4 terms of 2^(-dim in any stabilizer basis) <= 6 (|T| - chi(phi))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S32800, S32801, S32803, S33033]
related: [S32802, S32940, S32806, S33036]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: ba6f483a69fc55c2
---

## Statement

In the setting of [[S33033]], let $T_4\subseteq T$ be the terms with reduced state of rank $4$ on $L$, write $s_x$ for the slice of $s$ at $x\in\{e_1,e_2,e_3,111\}$, and let $T'\subseteq T_4$. (a) If one Pauli $Q$ on $R$ satisfies $Qs_{111}\propto s_{e_1}$ for every $s\in T'$, then $|T'|\le4e$. (b) If all $s_{111}$, $s\in T'$, are stabilized up to phase by one Lagrangian $\mathcal L_0$ (they belong to one stabilizer basis), then $|T'|\le8e$. (c) For every Lagrangian $\mathcal M$ on $R$, $\sum_{s\in T_4}2^{-\tilde d_s(\mathcal M)}\le6e$, where $\tilde d_s(\mathcal M)=b-\dim(S_s\cap\mathcal M)$ is the dimension of the $R$-support of $(\mathbb 1\otimes U)s$ for any Clifford $U$ on $R$ conjugating $\mathcal M$ onto the $Z$-type Paulis.

## Description

Corollaries C1, C1 (b), C2 of the route file. With $T'=T$ (pure decompositions) and $\phi=W_b$: (a) gives $|T|\ge\frac43\lceil b/2\rceil$, slope $\frac23$; (b) gives $|T|\ge\frac87\lceil b/2\rceil$, slope $\frac47$. So the pure case [[S32940]] holds, with these slopes, in the subclass where the four rows are related by one Pauli for all terms (a), and in the subclass where the junk slices lie in one stabilizer basis (b). Proofs: in (a) the logical class of $Q$ lies in one family of the junk state $|111\rangle$ for every term, and pigeonhole over four phases; in (b) every $Q\in\mathcal L_0\setminus S_s$ acts as a nontrivial $Z$-type logical, each such class lies in two families of the junk states $(|e_i\rangle-|e_j\rangle)/\sqrt2$, so $n_Q\le6e$, and $\Pr[Q\notin S_s]=\frac34$; in (c) $|C_s\cap\mathcal M|=4|S_s\cap\mathcal M|$ for Lagrangian $\mathcal M$, so the uniform measure on $\mathcal M$ gives $\pi(C_s\setminus S_s)=3\cdot2^{-\tilde d_s(\mathcal M)}$. Part (c) at $\mathcal M=\langle Z\rangle$ improves [[S32802]] (iii) from $14e$ to $6e$ and makes it basis-free; with [[S32800]] the constant $25.2$ of [[S32806]] becomes $17.2$.

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 2.2.

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
