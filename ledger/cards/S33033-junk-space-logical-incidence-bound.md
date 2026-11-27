---
id: S33033
aliases: [S33033]
kind: theorem
title: logical incidence bound - in a decomposition of W_3 (x) phi by Z_L-odd stabilizer states, no Pauli on R is a nontrivial logical of more than 18 (|T| - chi(phi)) of the Schmidt-rank-4 codes
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S32800, S32803]
related: [S32802, S32940, S32805, S33034, S33035]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: c101bd34f5af25e8
---

## Statement

Let $\phi\ne0$ be a vector on $b$ qubits $R$, $L$ three further qubits, $\mathcal O=\operatorname{span}\{|e_1\rangle,|e_2\rangle,|e_3\rangle,|111\rangle\}$, and $T$ a decomposition of $W_3\otimes\phi$ into stabilizer states $s$ with $Z_Ls=-s$; put $e=|T|-\chi(\phi)$. For $s\in T$ whose reduced state on $L$ has rank $4$, let $V_s$ be its reduced range on $R$ (a $4$-dimensional stabilizer code), $S_s\subseteq\mathbb F_2^{2b}$ the stabilizer group of $V_s$ modulo phases and $C_s=S_s^{\perp}$ its symplectic complement. Then for every Pauli operator $Q$ on $R$,
$$\#\{s\in T:\ \operatorname{rank}\rho_L(s)=4,\ Q\in C_s\setminus S_s\}\ \le\ 18\,e,$$
and consequently $\sum_s\pi(C_s\setminus S_s)\le18e$ (sum over the same terms) for every probability measure $\pi$ on the Paulis of $R$ modulo phases.

## Description

Theorem C of the route file (Section 2.1). A rank-4 term is $s=(\mathbb 1\otimes J_s)\Omega$ with $J_s$ a Clifford encoder of $\mathcal O$ onto $V_s$ ([[S32803]], proof); $C_s\setminus S_s$ is the set of nontrivial logical operators of $V_s$, and $J_s$ identifies its classes with the $15$ nontrivial Pauli classes of $\mathcal O$ modulo $Z_L$. The functionals: for a junk stabilizer state $\zeta\in\mathcal O\cap W_3^\perp$ (there are four: $|111\rangle$ and $(|e_i\rangle-|e_j\rangle)/\sqrt2$), a Pauli $Q_L$ on $L$ with $\xi=Q_L\zeta$ not orthogonal to $W_3$, and any Hermitian Pauli $Q_R$, the map $s\mapsto(\langle\xi|\otimes\mathbb 1)(\mathbb 1\pm Q_L\otimes Q_R)s$ sends the target to $\langle\xi|W_3\rangle\phi$ and stabilizer states to stabilizer states or zero, so it kills at most $e$ terms. A rank-4 term is killed by one of the four phase choices exactly when $Q_R$ is a logical whose class maps $\zeta$ onto the line of $\xi$. The stabilizer classes of the three junk states $\zeta_{ij}$ are nine distinct classes, so every nontrivial class is served by at least two of them; double counting over the $36$ functionals with $Q_R=Q$ gives $18e$. For a single family (one junk state, one coset of its stabilizer), at most $4e$ terms have the logical class of $Q$ in that coset.

This is how the junk row (more precisely the junk space $\mathcal O\cap W_3^\perp$) enters: each functional pairs a decomposition row with a junk row through an $L$-Pauli. Families (F1), (F2) of [[S32802]] are the special case of $Z$-type $Q_R$. Corollaries: [[S33034]] (common frame, common junk basis, the $6e$ basis-free form of [[S32802]]).

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Sections 2.0 (Lemma J) and 2.1 (Theorem C).

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
