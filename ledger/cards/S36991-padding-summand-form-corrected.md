---
id: S36991
aliases: [S36991]
kind: proposition
title: padding summand form (corrected S36860) - sub-sums of profile-minimal optimal decompositions are profile-minimal optimal; hull, overhang and symmetry moves, with the overhang count for partners meeting the top support
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0316, S36474]
assumes: []
concludes: []
related: [S36860, S36476, S36822, S36863, S36864, S36990, S36514, S36550]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md, attacks/round55-beyond-linear/16-referee-12.md]
referees: [attacks/auto-S36991-referee-padding-summand/referees.md#01-referee-s36991]
superseded_by:
tags: [W-state, product, padding, re-basing, normal-form, second-layer]
lean:
statement_sha: c8a23511f374a530
---

## Statement

Let $T$ be an optimal decomposition of a vector $\phi$ (coefficients $c_u\ne0$) whose profile $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$ read from the largest $D$ down, is lexicographically minimal among optimal decompositions. For $S\subseteq T$ put $h_S=\sum_{u\in S}c_uu$. (a) $P\subseteq T\setminus\{t\}$ satisfies $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$ iff $h_{\{t\}\cup P}$ vanishes on $A_t$. (b) For every nonempty $S\subseteq T$, $h_S\ne0$ and $S$ is an optimal and profile-minimal decomposition of $h_S$. (c) Every $u\in T$ has $A_u\subseteq\mathrm{aff}(\mathrm{supp}\,\phi)$; hence if $P$ is as in (a) and $S=\{t\}\cup P$, then $A_t\subseteq\mathrm{aff}(\mathrm{supp}\,h_S)$ with codimension $\ge2$. (d) If $t$ has maximal dimension in $T$, $P$ is as in (a), and every $u\in P$ satisfies $A_u\cap A_t\ne\emptyset$, then with $e_u=\dim(V_t+V_u)-\dim A_t$, $J_0=\{u\in P:e_u=0\}$ and $J_2=\{u\in P:e_u\ge2\}$ we have $|J_2|\ge|J_0|+2$. (e) Every Hermitian Pauli $Q\ne\pm I$ with $Qh_S=h_S$ satisfies $Qu=u$ for all $u\in S$.

## Description

Corrected version of S36860, found by the referee of line 12: S36860(d) omits the hypothesis that the partners meet $A_t$, without which a member $u$ disjoint from $A_t$ with $V_u\subseteq V_t$ counts in $J_0$ although its overhang is $u$ itself, and the count fails. Dropping such members keeps (a), so nothing is lost. Proofs (file of line 12, Section 1.1; re-derived in the referee file, Section 1.1): (b) substitute a smaller, or equally large and lexicographically smaller, decomposition of $h_S$ into $T$ (no merge can occur; lexicographic order is translation invariant); $h_S\ne0$ since otherwise $T\setminus S$ spans $\phi$. (c) multiply by the indicator of the hull; a hyperplane $A_t$ of the hull would leave the other coset as a flat containing $\mathrm{supp}\,h_S$; codimension $0$ is impossible as $h_S\ne0$. (d) off $A_t$, $h_S=\sum_Pc_uu\mathbf 1_{A_u\setminus F_u}$, one state for $e_u=1$ and two ($u$, $-u\mathbf 1_{F_u}$) for $e_u\ge2$; optimality gives $|J_2|\ge|J_0|+1$ and equality would lower $n_{\dim A_t}$. (e) [[S0316]] and the projector $\frac12(I+Q)$. Strengthens S36474 ($\sum e\ge r+2$); used by S36990.

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.1; `attacks/round55-beyond-linear/16-referee-12.md`, Section 1.1 and Fix S1.

## History

- 2026-11-22 created in round 55 by the referee of line 12, correcting S36860(d).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed by agent E's fresh referee (claim S36991, PR 59): `attacks/auto-S36991-referee-padding-summand/referees.md#01-referee-s36991`, verdict Correct, with wording issues only and no gap. (1) In the Description of (d), $F_u=A_u\cap A_t$ (a flat, nonempty under the meeting hypothesis); no hull is involved. (2) The second half of (c) uses (b) for $S=\{t\}\cup P$. (3) (e) needs only the optimality half of (b), and is vacuous for $S=\emptyset$. The report also notes that maximality of $\dim A_t$ and profile-minimality enter (d) only in the equality case.
