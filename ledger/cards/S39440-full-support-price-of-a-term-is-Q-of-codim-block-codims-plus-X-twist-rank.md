---
id: S39440
aliases: [S39440]
kind: lemma
title: full-support price of a stabilizer state is exactly Q(codim); a W-tower term's codimension is block codimensions (missing units) plus cross-block X-twist rank
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S4483, S38330, S38850, S39220]
assumes: []
concludes: []
related: [S2303, S4481, S4532, S38251, S38252, S38253]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [full-support, W-tower, codimension, twist, price, round60]
lean:
statement_sha: 5f3e1a599678526c
---

## Statement

Let $Q(c)=\mathrm{fs}(|0^c\rangle)$ as in S4483. (a) Every stabilizer state $s$ on $\mathbb F_2^N$ whose support has codimension $c$ satisfies $\mathrm{fs}(s)=Q(c)$, and Hadamard-free (monomial) Cliffords preserve both $c$ and $\mathrm{fs}$.
(b) Let $O\subseteq\mathbb F_2^m$ be the odd strings and $t$ a stabilizer state on $J$ blocks $C_1,\dots,C_J$ of $m$ qubits with support $A\subseteq O^J$. Let $c_t$ be the codimension of $A$ in $O^J$, $c_{t,b}$ that of $\pi_b(A)$ in $O$, and $\kappa_t=\sum_b\dim\pi_b(A)-\dim A$. Then $c_t=\sum_bc_{t,b}+\kappa_t$; with $M_{t,b}$, $B_{t,b}$ the missing units and support code of S39220 in block $b$, $c_{t,b}=|M_{t,b}|-\dim B_{t,b}$, which is $0$ iff $M_{t,b}=\emptyset$ and lies in $[1,|M_{t,b}|]$ otherwise.
(c) With $\kappa_{t,b}=\dim\pi_bA+\dim\pi_{-b}A-\dim A$: $\max_b\kappa_{t,b}\le\kappa_t\le\sum_b\kappa_{t,b}$, and $\kappa_{t,b}$ equals the rank, modulo the common direction space of the $R$-slices, of the $X$-part of the twist $\tau_t$ of S38330 across $C_b\mid R$; in particular $\kappa_{t,b}\le r_{t,b}$, and $Z$-type twists contribute nothing.

## Description

The termwise cost of turning a W-tower decomposition into full-support $\mathbb Z_4$-quadratic phases is exactly $Q$ of the support codimension; no cleverer conversion of a single term exists. The codimension splits into hull-type missing units per block and support correlation between blocks, which is the $X$-part of the entanglement. Phase ($Z$-type) entanglement is free.

Proof. (a) Upper bound S4483. Lower bound: restrict a full-support decomposition to a $c$-flat meeting the support in one point; restrictions of phases are phases. Monomial Cliffords map flats to flats and phases to phases. (b) Dimension count and S39220(a). (c) $\kappa_t-\kappa_{t,b}$ is the cross-block codimension of $\pi_{-b}A$; $\sum_b\kappa_{t,b}-\kappa_t=\dim A-\sum_b\dim(A_0\cap V_b)\ge0$. In the normal form the $R$-slices are Pauli images of one state, so their supports are translates $v(x)+L$ with $v$ the $X$-part of the twist; $\kappa_{t,b}=\mathrm{rank}_L(v)\le\mathrm{rank}\,\tau_t$.

Reading: $K_{\rm eff}/K=\mathbb E_tQ(c_t)$ in the computational frame; refereed stall facts bound $|M_{t,b}|$ in mean only (S38251(a)) and entanglement only from below (S38252), so they do not bound this ratio. The lower bound in (a) is the round-51 sharpness statement S9041 (file `attacks/round51-restriction/23-codimension-ladder.md`, not in the ledger) transported by monomial Cliffords.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 1.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
