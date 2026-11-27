---
id: S39563
aliases: [S39563]
kind: lemma
title: twisted-translation recursion - for every decomposition of delta_0 and every twisted translation P, fs(n-1) <= |moved| + |moved with twist outside {0, lambda}|; every Pauli with nonzero X-part moves at least fs(n-1)/2 terms
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0039]
assumes: []
concludes: []
related: [S4454, S4455, S2301, S38609]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
superseded_by:
tags: [AND, derivative, Pauli, coefficient-free, full-support, round60]
lean:
statement_sha: a40d90918e500b37
---

## Statement

Let $\mathrm{fs}(n)=\mathrm{fs}(|0^n\rangle)$ and $\delta_0=\sum_{j=1}^sc_j\phi_j$ on $\mathbb F_2^n$ with all $c_j\ne0$ and $\phi_j$ phases (nonzero multiples of Clifford phases, [[S0039]]). Fix $y\ne0$, a phase $\phi_*$, and $(Pf)(x)=\phi_*(x)\overline{\phi_*(x+y)}f(x+y)$. Then $P\phi_j=\epsilon_j\chi_{z_j}\phi_j$ for some $\epsilon_j\in\{\pm1,\pm i\}$ and $z_j\in\mathbb F_2^n$, where $\chi_z(x)=(-1)^{z\cdot x}$. Put $M=\{j:(\epsilon_j,z_j)\ne(1,0)\}$. For every $\lambda\in\mathbb F_2^n$ with $\lambda\cdot y=1$,
$$\mathrm{fs}(n-1)\le|M|+|\{j\in M:z_j\notin\{0,\lambda\}\}|.$$
In particular $|M|\ge\mathrm{fs}(n-1)/2$; and if $s=\mathrm{fs}(n)$, then $s-|M|\le\mathrm{fs}(n)-\mathrm{fs}(n-1)+\min_{\lambda\cdot y=1}|\{j\in M:z_j\notin\{0,\lambda\}\}|$.

## Description

Proof: $\psi_j=\phi_j\bar\phi_*$ is a phase with some class $C_j$, and $P\phi_j/\phi_j=\psi_j(x+y)/\psi_j(x)=\frac{\psi_j(y)}{\psi_j(0)}(-1)^{(C_jy)\cdot x}$. Also $P\delta_0=\omega\delta_y$ with $|\omega|=1$, so $\delta_0-\omega\delta_y=\sum_{j\in M}c_j(1-\epsilon_j\chi_{z_j})\phi_j$. On $H=\ker\lambda$ ($0\in H$, $y\notin H$) the left side is $\delta_0^H$; a moved term with $z_j\in\{0,\lambda\}$ restricts to one phase (or zero), the others to at most two.

The coefficient-free, recursive counterpart of [[S4454]](3) ($|M|\log_2(4|M|)\ge(n-1)^2/32$ through norms): no Pauli fixes more than $s-\mathrm{fs}(n-1)/2$ terms. The last clause is a point-target analogue of stall rigidity: at a step with small increment $\mathrm{fs}(n)-\mathrm{fs}(n-1)$, a Pauli fixing many terms must move as many with twists spread outside every pair $\{0,\lambda\}$. The factor $2$ per moved term is paid on the tower ($y=e_1$, $\phi_*=1$: $z_j=e_2$ for all moved terms), so iterating gives no count beyond $s\ge\mathrm{fs}(n-1)$.

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.4.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/10-referee-05.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
