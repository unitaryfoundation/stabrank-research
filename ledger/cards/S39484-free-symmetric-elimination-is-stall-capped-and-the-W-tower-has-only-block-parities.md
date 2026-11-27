---
id: S39484
aliases: [S39484]
kind: proposition
title: free elimination by symmetries is stall-capped - a Pauli code projector fixing Phi removes its killed terms at no norm cost, at a stall of W_m tensor Psi it kills at most Delta terms, and the Pauli symmetries of 1_(E^J) are only the J block parities
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38609]
assumes: []
concludes: []
related: [S38640, S38850, S38722, S39482, S39483]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [W-tower, stall, Pauli-symmetry, block-elimination, round60]
lean:
statement_sha: 623122a109033407
---

## Statement

(a) Let $\Phi=\sum_{t\in T}c_tt$ with $T$ a linearly independent set of normalized stabilizer states, $G$ an abelian group of signed Paulis without $-I$ with $g\Phi=\Phi$ for all $g\in G$, and $\Pi_G=\mathbb E_{g\in G}g$. Then $\Phi=\sum_{t:\Pi_Gt\ne0}c_t\Pi_Gt$ with $\Pi_Gt=2^{-a_t/2}t'$, $t'$ a normalized stabilizer state, $a_t\ge0$; hence $\Lambda_S(\Phi)\le\sum_{t:\Pi_Gt\ne0}|c_t|2^{-a_t/2}$.
(b) If moreover $\Phi=W_m\otimes\Psi$, $|T|=\chi(\Phi)<(1+\delta)\chi(\Psi)$ and $\Delta=|T|-\chi(\Psi)$, then $|\{t\in T:\Pi_Gt=0\}|\le\Delta$.
(c) Let $m\ge3$, $J\ge1$, $E=\{e_1,\dots,e_m\}\subseteq\mathbb F_2^m$, $B_1,\dots,B_J$ the blocks of $\mathbb F_2^{mJ}$. A Pauli $\theta X^uZ^w$ has $1_{E^J}$ as an eigenvector iff $u=0$ and $w\in\mathrm{span}\{1_{B_1},\dots,1_{B_J}\}$.

## Description

The brief of round 60 line 03 proposed to use $\Delta$-injectivity of Pauli projectors that fix $\Phi$ for cheap elimination. Such projectors are exactly the free eliminations: (a) removes every term they kill with no loss in the coefficient norm. $\Delta$-injectivity (S38609(a), S38640) is therefore an upper bound on free elimination, not a tool for it: at a stall it removes at most $\Delta<\delta|T|$ terms, a $(1+\delta)$ effect, for every symmetry group at once. The Pauli postselections $Q_g$ of the Sinha-Lovitz step do not fix $\Phi$, so $\Delta$-injectivity says nothing about them. In the quadratic-uncertainty picture the W-tower target $1_{E^J}$ has only the $J$ block parities as Pauli symmetries (the Choi state of its diagonal operator has, in addition, the trivial group $\{Z^w\otimes Z^w\}$ shared by all diagonals); these are already used by S38850(a) to restrict to odd cosets, so the symmetry saving of S39482(d) is available only on the parity directions of a cluster group.

Proof. (a) A code projector sends a stabilizer state to $0$ or to $2^{-a/2}$ times a normalized stabilizer state. (b) $\Pi_G$ is admissible with $\chi(\Pi_G\Phi)=\chi(\Phi)\ge\chi(\Psi)$, so $\dim(\mathrm{span}\,T\cap\ker\Pi_G)\le\Delta$ by S38609(a), and the killed terms are independent vectors of that kernel. (c) An eigenvector condition forces $\mathrm{supp}+u=\mathrm{supp}$, i.e. $E+u_b=E$ in each block; for $m\ge3$ and $u_b\ne0$ this forces $u_b=e_i+e_j$, and then $e_k+u_b$ has weight 3 for $k\notin\{i,j\}$. With $u=0$, $(-1)^{w\cdot x}$ is constant on $E^J$ iff each $w_b$ is constant on the units.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.5 (Proposition E).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
