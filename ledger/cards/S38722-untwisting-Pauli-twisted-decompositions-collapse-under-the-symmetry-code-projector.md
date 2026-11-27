---
id: S38722
aliases: [S38722]
kind: theorem
title: untwisting - if the C-slices of almost all terms are twisted by one abelian Pauli group G with chi(Pi_G Psi) >= chi(Psi), the map <sigma|_C (x) Pi_G kills about a third of the terms; Pauli-symmetric twisting of product families buys nothing
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38331, S38332, S38500]
assumes: []
concludes: []
related: [S38501, S38335, S38251, S38414, S0373, S38330, S38724]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md]
referees: [attacks/round59-bk-star/05-referee-04.md]
superseded_by:
tags: [W-tower, kill, twist, Pauli-symmetry, BK]
lean:
statement_sha: 5ec37da8c7e27e1e
---

## Statement

Let $C$ be a block of $m$ qubits, $R$ disjoint, $\Psi\ne0$ on $R$, and $G$ an abelian group of Hermitian Pauli operators on $R$ with $-I\notin G$; put $\Pi_G=|G|^{-1}\sum_{h\in G}h$ and assume $\chi(\Pi_G\Psi)\ge\chi(\Psi)$. Call a stabilizer state $t$ on $C\cup R$ $G$-twisted if there is a stabilizer state $s_t$ on $R$ such that for every $x\in\mathbb F_2^C$ the vector $(\langle x|_C\otimes I)t$ is a multiple (possibly $0$) of $hs_t$ for some $h\in G$. Let $T$ be a finite set of stabilizer states with $W_m\otimes\Psi\in\mathrm{span}\,T$, all but $\eta|T|$ of which are $G$-twisted. Then there is a stabilizer state $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$ such that $F=\langle\sigma|_C\otimes\Pi_G$ satisfies $F(W_m\otimes\Psi)=\langle\sigma|W_m\rangle\Pi_G\Psi$ and $Ft=0$ for at least $(\frac13-\frac\eta3-\frac{41}m)|T|$ elements $t\in T$. If $\eta=0$, moreover $|T|\ge(\frac32-\frac{61}m)\chi(\Psi)$.

## Description

Proof. $\Pi_G$ is a product of commuting Pauli projections, and $\Pi_Gh=\Pi_G$ for $h\in G$. So for $G$-twisted $t$, $(I\otimes\Pi_G)t=(\sum_x\lambda_t(x)|x\rangle)\otimes\Pi_Gs_t$ is a product across $C|R$, or $0$. The nonzero images span a space containing $W_m\otimes\Pi_G\Psi$. Apply the moreover clause of RB ([[S38332]], in the generalized form of [[S38500]], with the exact product kill probability $\frac13(1-2^{-m})$ and $\Pr[\langle\sigma|W_m\rangle=0]\le\frac{40}m$ from [[S38331]]) to that family and $\Pi_G\Psi$; it needs only $N(\sigma)\ge\chi(\Pi_G\Psi)\ge\chi(\Psi)$. Add the terms already killed by $\Pi_G$. For $\eta=0$ use [[S38724]](a).

Readings. (1) If $G$ is a symmetry group of $\Psi$, twisting a product, code-tree or gon decomposition by $G$-valued controlled Paulis yields decompositions of the same size whose terms are entangled across $C|R$ up to level $\log_2|G|$; the projector $\Pi_G$ undoes all of them. For $\Psi=W_m^{\otimes j}$ ($m\ge3$) the Pauli symmetry group is only $\langle-Z^{\otimes B}\rangle$ over the blocks $B$. (2) Non-Pauli Clifford symmetries cannot be controlled inside a stabilizer term: the $C$-slices of a stabilizer state differ by Paulis ([[S0373]], S38330). (3) Sanity check: for $T^{\otimes2}$ both optimal terms are twisted by $X$, but $\Pi_XT\propto|+\rangle$ has rank $1<\chi(T)$, so the theorem does not apply, consistent with $\chi(T^{\otimes2})=\chi(T)$. (4) A collapse-free (or stall) decomposition must have its twists outside every such $G$ on all but a $3\delta'+\frac{123}m$ fraction of its terms. Compare line 01's [[S38251]] (no single Pauli realizes a slice twist on more than $5\Delta$ terms at a stall).

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.4 (Theorem 5 and readings), §1.5(b) (P2).

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
