---
id: S45100
aliases: [S45100]
kind: conjecture
title: Conj BWX - Barnes-Wall lattice vectors have stabilizer extent polynomial in their norm, xi(b) <= A ||b||^(2C), uniformly in the number of qubits
status: stated
priority: high
date: 2026-12-03
round: attacks/auto-S39565-barnes-wall-reduction
uses: [S0001, S2301, S45101]
related: [S39565, S42120, S45102]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, lattice, conjecture]
lean:
statement_sha: c8abf05dc95a0db0
---

## Statement

Let $L_n\subset\mathbb C^{2^n}$ be the Barnes–Wall lattice of [[S45101]] ($L_0=\mathbb Z[i]$, $L_n=\{(a,a+(1+i)c)/\sqrt2:a,c\in L_{n-1}\}$), and $\xi$ the stabilizer extent of [[S2301]]. There are constants $A\ge1$ and $C\ge1$ such that for every $n\ge0$ and every nonzero $b\in L_n$, $\xi(b)\le A\|b\|^{2C}$.

## Description

**Why.**
- By [[S45103]], BWX$(A,C)$ gives polynomial rank-extent, $\mathcal S_{\rm opt}(k)\le A\,9^C(k/2)^{C-1}$. That is [[S42120]], with degree $C-1$, and with it the goal S41800.
- With $C\le4$, it also gives EXT_3 ([[S43110]]) and the goal S43105.
- The earlier reduction [[S45102]] gives only the quasi-polynomial form, through [[S39565]].
- By [[S45103]] and S42214, BWX can hold only with $C\ge2.263$.

**What it says.** A vector of $L_n$ is a $\mathbb Z[i]$-combination of phase-corrected stabilizer states, which are the minimal vectors ([[S45101]]). BWX asks that a lattice vector of squared norm $N$ also have a complex $\ell^1$ stabilizer decomposition of cost $\mathrm{poly}(N)$, with no dependence on $n$.

**Literature.** Kalra–Sinha (arXiv:2503.04101, Quantum 10, 2179 (2026)) define the Barnes–Wall norm $\mathcal N(\psi)$ of a state: the length of the shortest vector of the Barnes–Wall lattice proportional to $\psi$, with stabilizer states at norm 1. In their terms BWX reads $\xi(\psi)\le A\,\mathcal N(\psi)^{2C-2}$ for unit $\psi$ (with $\mathcal N$ a length). Their Theorem 7 bounds the approximate norm $\mathcal N_\delta$ by the approximate rank. In the part of the paper read verbatim (Sections 1–3, read 2026-12-03), no inequality between extent and $\mathcal N$ is stated or conjectured. Sections 4–7 were seen only in summary.

**Evidence (heuristic, not part of any proof).**
- **Integer vectors.** $e^{in\pi/4}\mathbb Z[i]^{2^n}\subseteq L_n$, and these vectors have $\xi(b)\le\|b\|_1^2\le\|b\|^4$.
- **Lower bound $C\ge\log_2(32/9)\approx1.83$.**
  - $(1+i)|{\rm CCZ}\rangle=(1+i)|{+}{+}{+}\rangle-e^{i\pi/4}|111\rangle$ lies in $L_3$ and has squared norm 2.
  - The recursion gives $L_n\otimes L_m\subseteq L_{n+m}$.
  - Extent is multiplicative on 3-qubit factors, and $\xi({\rm CCZ})=16/9$ (Bravyi et al. 2019).
  - So $((1+i)|{\rm CCZ}\rangle)^{\otimes m}$ has $\|b\|^2=2^m$ and $\xi=(32/9)^m$.
- **Depth heuristic.** For $u$ a unit vector, the least $j$ with $(1+i)^ju\in L_n$ (up to phase) is a $(1+i)$-adic depth, and $\|b\|^2=2^j$. So BWX says each unit of depth buys at most a constant factor of extent.
  - For cubic phase states $f=\sum_{i\le r}\ell_iq_i$ (linear times quadratic), $\xi\le4^r$. The depth seems to grow with the number of independent cubic terms, which is consistent with BWX, but this is unproved.
- **Dense approximants.** A lattice vector approximating a unit vector $u$ to constant accuracy has $N\gtrsim2^n$, since the covering radius grows like $\sqrt{2^n}$. So $\xi\lesssim N\xi(u)\lesssim N^2$.
- **Caveat for the owner.** BWX ties extent to $(1+i)$-adic depth in the Barnes–Wall lattice. It is a norm statement about extent, not a 2-adic depth route on $T$, but it is close in spirit to the parked depth routes.

## Evidence

Statement only; see `attacks/auto-S39565-barnes-wall-reduction/README.md`.

## History

- 2026-12-03 stated by agent B (claim S39565, PR 158).
