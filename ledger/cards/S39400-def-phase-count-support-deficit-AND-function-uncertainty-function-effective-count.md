---
id: S39400
aliases: [S39400]
kind: definition
title: phase count ph_D, support deficit def_D, AND function A(s), uncertainty function U(s), effective count K_eff^D of a stabilizer family on an affine domain
status: stated
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2303]
assumes: []
concludes: []
related: [S2306, S38330, S36660, S0067, S4532]
proofs: []
referees: []
superseded_by:
tags: [uncertainty-principle, full-support, quadratic-phases, AND, definition, round60]
lean:
statement_sha: 8077b010649d8f0f
---

## Statement

Let $D\subseteq\mathbb F_2^n$ be an affine subspace, $d=\dim D$. A *phase on $D$* is a function $D\to\mathbb C$ which, in some (equivalently every) affine coordinate system $D\cong\mathbb F_2^d$, is a nonzero multiple of a full-support stabilizer state of $d$ qubits. For $g:D\to\mathbb C$, $g\ne0$:
(1) $\mathrm{ph}_D(g)$ is the least $s$ such that $g$ is a linear combination of $s$ phases on $D$;
(2) $\mathrm{def}_D(g)=d-\log_2|\mathrm{supp}\,g|$;
(3) $A(s)=\max\{\ell\ge0:\mathrm{ph}_{\mathbb F_2^\ell}(\delta_0)\le s\}$ (so $\mathrm{ph}_{\mathbb F_2^\ell}(\delta_0)=\mathrm{fs}(|0^\ell\rangle)$), and $U(s)=\sup\{\mathrm{def}_D(g):\mathrm{ph}_D(g)\le s\}$, the supremum over all $n$, $D$ and $g\ne0$;
(4) for a finite family $T$ of stabilizer states on $n$ qubits, viewed as functions on $\mathbb F_2^n$ with affine supports $A_t$, $K^D_{\rm eff}(T)=\sum_{t\in T,\ A_t\cap D\ne\emptyset}2^{\,d-\dim(A_t\cap D)}$.

## Description

Vocabulary for round 60 (skeleton uncertainty). $\mathrm{ph}_D$ is the full-support stabilizer rank relative to the domain $D$; $\mathrm{def}_D$ measures how sparse the target is on $D$. $A$ is the AND function: [[S2303]](3) is $A(s)\le12\sqrt{s\log_2(2s)}$. $U$ is the support-uncertainty function: [[S2303]](2) is $U(s)\le12\sqrt{s\log_2(2s)}$. S39401 proves $A\le U<A+1$. Elementary values: $A(s)\ge\lfloor\log_2s\rfloor$ (expand $\delta_0$ in characters), $A(7^t)\ge6t$ (S4532). $K^D_{\rm eff}$ is the number of phases on $D$ obtained by expanding each term restricted to $D$ (a phase on a flat of codimension $c$ in $D$ is $2^c$ phases on $D$, cf. [[S38330]](b), [[S2306]]). For a W tower the natural domain is the product $O^J$ of odd cosets, on which $\mathrm{def}(W_m^{\otimes J})=J(m-1-\log_2m)$.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.1.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
