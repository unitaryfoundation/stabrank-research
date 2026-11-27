---
id: S39403
aliases: [S39403]
kind: proposition
title: calibration of absolute skeleton uncertainty - count forms are false at J = 1, compression of effective counts is false at J <= 2, and mixed-codimension families carry deficit one per uncontrolled term
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S0030, S39400]
assumes: []
concludes: []
related: [S39401, S39402, S38253, S38440, S39405, S39407]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [calibration, barrier, W-tower, uncertainty-principle, round60]
lean:
statement_sha: 37a575a780f348b3
---

## Statement

Notation of [[S39400]]; $O\subseteq\mathbb F_2^m$ is the odd-weight coset.
(a) For every $m\ge2$, $W_m$ has a decomposition $T$ into $\lceil m/2\rceil$ stabilizer states each supported on an affine subspace of dimension $\le1$, while $\mathrm{def}_O(W_m|_O)=m-1-\log_2m$.
(b) If every term of a decomposition $T$ of a vector $\Phi$ on $n$ qubits is supported on an affine subspace of dimension $\le e$, then $K^D_{\rm eff}(T)\ge2^{\mathrm{def}_D(\Phi|_D)-e}$ for every affine $D\subseteq\mathbb F_2^n$ with $\Phi|_D\ne0$. In particular the product decompositions of $W_m^{\otimes J}$, with $\lceil m/2\rceil^J$ terms, have $K^D_{\rm eff}\ge2^{\mathrm{def}_D-J}$.
(c) For $n\ge1$, $\delta_0=\mathbf 1_{\mathbb F_2^n}-\sum_{i=1}^n\mathbf 1_{A_i}$ on $\mathbb F_2^n$, where $A_i=\{x:x_1=\dots=x_{i-1}=0,\ x_i=1\}$ has codimension $i$. For each $0\le c\le n$ the terms of codimension $\le c$ have $K^{\mathbb F_2^n}_{\rm eff}=2^{c+1}-1$, and exactly $n-c$ terms have codimension $>c$, while $\mathrm{def}(\delta_0)=n$.

## Description

Proofs. (a) Pairs $e_{2i-1}+e_{2i}$ and, for odd $m$, $e_m$ ([[S0030]]); $|\mathrm{supp}\,W_m|=m$, $\dim O=m-1$. (b) Some term meets $D$ because $\sum_tc_tt|_D=\Phi|_D\ne0$, and it contributes $2^{\dim D-\dim(A_t\cap D)}\ge2^{\dim D-e}$; and $\dim D\ge\mathrm{def}_D$. (c) The flats $A_1,\dots,A_n$ partition $\mathbb F_2^n\setminus\{0\}$; $1+2+\dots+2^c=2^{c+1}-1$.

Consequences.
- (a) Any absolute form "$\mathrm{def}\le C|T|^\gamma$" that counts stabilizer terms is false for $\gamma<1$ at height $J=1$. The brief's "$K\gtrsim(mJ-J\log_2m)^{1/\gamma}$" holds only with $K=K_{\rm eff}$, and then it follows from QUP via [[S39401]].
- (b) Every compression "$\mathrm{def}_D\ge m^\theta$ and $K^D_{\rm eff}(T)\le|T|^a$" fails for large $m$ at $J\le2$, for all $\theta,a>0$: the pair decomposition at $J=1$ and the product decomposition at $J=2$ have at most $m^2/4+m$ terms, below the cap. So compression statements must start at height 3 (absolute form, [[S39405]]) or be restricted to stall steps ([[S39407]]).
- (c) A valid bound $\mathrm{def}(g)\le\Phi(K_{\rm eff}\text{ of controlled terms})+\beta\cdot\#(\text{uncontrolled terms})$ needs $\beta\ge1-\Phi(1)/n$. At a stall the forced structure controls all but a $\delta/\eta$ fraction of terms ([[S38440]]), which leaves far more than $n$ uncontrolled terms. A support argument must control every term that meets its domain (reading: SKETCH).

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.4.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
