---
id: S33252
aliases: [S33252]
kind: theorem
title: psi_{3,3} is a combination of four Schmidt-rank-4 permutation terms (pi(3) = 4); pure decompositions of psi_{3,b} with 4b/3 + O(1) terms; block-local pure schemes cannot do better
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0321, S0326, S33250]
related: [S32940, S33251, S0319, S33255]
proofs: [attacks/round52-first-rungs/14-pure-case-adversary.md]
referees: [attacks/round52-first-rungs/28-referee-14.md]
superseded_by:
tags: [W-state, upper-bound, entangled-terms]
lean:
statement_sha: 13e70254afbd2330
---

## Statement

With $f_B=|111\rangle$ on $R=\{4,5,6\}$, $t_\varpi=\sum_{x\in P}|x\rangle|\varpi(x)\rangle$ for a bijection $\varpi$ from $P=\{e_1,e_2,e_3,111\}$ to the odd strings $\{f_1,f_2,f_3,f_B\}$, $\varpi_\sigma(e_k)=f_{\sigma(k)}$, $\varpi_\sigma(111)=f_B$, $\sigma=(123)$, and $t^-=\sum_k|e_kf_k\rangle-|111\rangle|f_B\rangle$:
$$W_3\otimes W_3=-\tfrac12t_{\varpi_{\rm id}}+t_{\varpi_\sigma}+t_{\varpi_{\sigma^2}}+\tfrac32t^-,$$
four stabilizer states of $\mathcal D(3,3)$ with rank-$4$ reduced state on the first three qubits, and no such decomposition has fewer terms. Hence $\psi_{3,b}$ is a combination of at most $4\lfloor b/3\rfloor+8$ such terms of $\mathcal D(3,b)$ for every $b\ge3$. If every term has $R$-support inside one triple of a fixed partition of $R$ into triples, at least $\frac43b$ terms are needed.

## Description

Route file Sections 2.3 and 2.4. In compressed form, $gg^T=-\frac12\mathbb 1+P_\sigma+P_{\sigma^2}+\frac32CZ$ with $g=|00\rangle+|10\rangle+|01\rangle$ and $P_\sigma$ the $3$-cycle on $\{00,10,01\}$: four two-qubit Clifford unitaries. The terms are stabilizer states because every bijection of $4$-point affine planes over $\mathbb F_2$ is affine, and $(-1)^{[x=111]}$ is a quadratic phase on $P$. The lower bound $4$ is [[S0321]] (three-term decompositions contain product terms). Tiling uses subadditivity; the remainder blocks of size $4$, $5$ use [[S33250]]. The block-local bound: restricting to $R$-strings inside one triple isolates a pure decomposition of $\psi_{3,3}$. Three of the four terms already give $\psi_{3,3}+|111\rangle|f_B\rangle$ (or $+3|111\rangle|f_B\rangle$); cancelling this junk across blocks by pure terms costs as much as the fourth term. This is the best pure family known; the best family overall has slope $\frac56$ ([[S0319]]), and the conversion [[S33250]] of it gives only $\frac53$.

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Theorem 3 (with a term-by-term verification), Corollary 3a, Proposition 4.

## History

- 2026-11-21 created in round 52 by line 14.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/28-referee-14.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
