---
id: S37742
aliases: [S37742]
kind: proposition
title: ceilings of the closure at layer three - Theorem CC is silent once K >= a^2/4608, Lemma P and CC certify at most pi <= a terms per move, so closure descents prove at most (3/2) m^2, and any Lemma Q threshold N^lambda caps the layer exponents at 2/(1+lambda)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S36660, S37381, S37384, S37740]
assumes: []
concludes: []
related: [S0622, S37741, S37743]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: [attacks/round57-layer-three/07-referee-03.md]
superseded_by:
tags: [third-layer, closure, barrier, W-state]
lean:
statement_sha: a5141331d2be2068
---

## Statement

Let $\phi=W_a\otimes\Phi$, $B=A$ the $W_a$ block, $(T,c)$ a zero-sum free decomposition of $\phi$ with $K$ terms, $\Lambda$ as in [[S36660]]. (i) Theorem CC ([[S37384]]) at a term $u$ yields a block Pauli fixing $u$ and $k\ge1$ further terms only if $\pi^A_u\ge4H_1+2>48\sqrt{2K}$; so for $K\ge a^2/4608$ it yields nothing at any term. (ii) A block Pauli certified by Lemma P ([[S37381]]) for $u$ and $N$ fixes at most $\pi^A_u-2\le a-2$ terms besides $u$, and Theorem CC certifies $k$ only if $kH_k\le\pi^A_u$; hence a descent on $W_a\otimes W_b\otimes W_c$ with $a,b,c\le m$ whose R5 moves are certified by Lemma P or Theorem CC proves a lower bound of at most $\frac32m^2$. (iii) If Lemma Q held with threshold $N^{\lambda+o(1)}$, $0\le\lambda\le\frac12$, the proof of [[S37740]] would give $K^{2+\lambda+o(1)}\ge a^2\chi(\Phi)$ and layer exponents $\beta_k=\frac{2+\beta_{k-1}}{2+\lambda}$ ($\beta_1=1$), increasing to $\frac2{1+\lambda}\le2$.

## Description

The brief's two ceilings for $W_a\otimes W_b\otimes W_c$ in exact form: (i) uses $\Lambda(N)\ge12\sqrt{2N}$ and $\pi\le a$; (ii) is the term $|N\setminus\{u\}|$ in Lemma P and the spacing $H$ of Theorem AC; (iii) is bookkeeping. Consequence: a local or polylogarithmic UC threshold alone cannot give $2+\epsilon$ at any layer (at $\lambda=0$ the third layer would be $\frac74$); superquadratic needs moves fixing $\gg m$ terms. The cap in (ii) is a cap of the certificate and of the forcing, not of Paulis: S37743 shows a block Pauli fixes a constant fraction of any cluster of small spanning-tree cost, however large.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.2 (Proposition C).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
