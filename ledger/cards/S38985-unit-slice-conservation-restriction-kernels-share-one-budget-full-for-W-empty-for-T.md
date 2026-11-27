---
id: S38985
aliases: [S38985]
kind: proposition
title: unit-slice conservation - kernels of zero restrictions <0^S| on disjoint parts S_i of the block have unit parts in direct sum inside the space of span vectors vanishing at block zero; the budget is full for W after the parity projection and empty for T tensor T
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600, S38680]
assumes: []
concludes: []
related: [S38984, S38986, S38982, S38608, S38609, S37702]
proofs: [attacks/round59-bk-star/10-shared-moves.md]
referees: [attacks/round59-bk-star/13-referee-10.md]
superseded_by:
tags: [W-tower, partial-block, zero-restriction, kernel, conservation, W-versus-T]
lean:
statement_sha: f692e88c71c0b119
---

## Statement

Let $\Psi\ne0$ be a vector on a qubit set $R$, $C$ a disjoint set of $c\ge1$ qubits, $\Phi_c=\Psi\otimes W_c$, and $V$ a linear span of stabilizer states with $\Phi_c\in V$. Put $u(v)=(\langle e_a|_Cv)_{a\in C}\in\bigoplus_{a\in C}\mathcal H_R$, $Z(V)=V\cap\ker u$, $\mathrm{Loc}_S(V)=V\cap\ker\langle0^S|_S$ for $\emptyset\ne S\subseteq C$, and $B(V)=\dim\mathrm{Loc}_C(V)$.
1. $\mathrm{Loc}_S(V)\subseteq\mathrm{Loc}_C(V)$ and $u(\mathrm{Loc}_S(V))\subseteq\bigoplus_{a\in S}\mathcal H_R$.
2. For pairwise disjoint nonempty $S_1,\dots,S_p\subseteq C$: $\sum_i\dim u(\mathrm{Loc}_{S_i}(V))\le B(V)$, and $\sum_i\dim\mathrm{Loc}_{S_i}(V)\le B(V)+\sum_i\dim(\mathrm{Loc}_{S_i}(V)\cap Z(V))$.
3. $\dim Z(V)\le\dim V-\chi(\Psi)$.
4. If $\dim V=\chi(\Phi_c)$, then $V'=\frac12(I-Z^{\otimes C})V$ also has $\Phi_c\in V'$ and $\dim V'=\chi(\Phi_c)$, and $B(V')=\chi(\Phi_c)$.
5. If a vector $\phi$ on $C$ has $\langle0^C|\phi\rangle\ne0$, $\Psi'\ne0$, $\chi(\phi\otimes\Psi')=\chi(\Psi')$, and $V$ is a span of stabilizer states containing $\phi\otimes\Psi'$ with $\dim V=\chi(\phi\otimes\Psi')$, then $V\cap\ker\langle0^C|=0$.

## Description

Proof.
- (1) The points $x_C=0$ and $x_C=e_a$ ($a\notin S$) have $x_S=0$.
- (2) The spaces $u(\mathrm{Loc}_{S_i})$ lie in disjoint coordinate blocks, so their sum is direct; it lies in $u(\mathrm{Loc}_C)$, of dimension $\le B$. Then add $\dim(\mathrm{Loc}_{S_i}\cap Z)$.
- (3) $Z(V)\subseteq\ker\langle e_1|_C$, which maps $\Phi_c$ to $\Psi$; then LC (S38600).
- (4) S38680(4); odd vectors vanish at $x_C=0$.
- (5) $\langle0^C|$ maps $\phi\otimes\Psi'$ to $\langle0|\phi\rangle\Psi'$; by LC it is injective on $V$.

Reading.
- $\mathrm{Loc}_S$ is the kernel of the zero restriction of width $|S|$, a move ($\langle0^S|\Phi_c=\Phi_{c-|S|}$). The pair-supported parts $V^{\ne}_{ab}$ of R5 kernels (S38984) also lie in $\mathrm{Loc}_{\{a,b\}}$.
- So all *restriction-type* kernels draw on one budget $B(V)\le\chi(\Phi_c)$. Over a partition of the block into $r$-sets, their unit parts total at most $B$: on average $\le r\chi(\Phi_c)/c$ per part. This is exactly the PBIL scale $c_0rg/m$ at partial-block stalls.
- So this mechanism is budget-feasible; what PBIL needs from it is concentration in one part.
- Products ($V=V_\Psi\otimes$ pair states) saturate the budget with equality.
- W against T: for $W$ the budget is full after the parity projection, because $\langle0^C|$ is a stabilizer hyperplane through $W$ and the parity symmetry moves the whole span into it. For $T\otimes T$ (either qubit as $C$) it is empty, since $\chi(T^{\otimes2})=\chi(T)$ and $\langle0|T\rangle\ne0$. The mechanism is W-specific in exactly the sense of line 01 §1.4.
- The twisted-overlap part of R5 kernels is not covered: no conservation law is known for it.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.3, §1.5.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/13-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
