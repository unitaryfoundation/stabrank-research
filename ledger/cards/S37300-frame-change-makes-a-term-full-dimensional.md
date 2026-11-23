---
id: S37300
aliases: [S37300]
kind: lemma
title: frame change - for an information set B' of pi_B(V_u), a Clifford on the other qubits makes u full-dimensional and preserves delta, pi_B', vanishing on Y_B' and zero-sum freeness
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001, S36780]
assumes: []
concludes: []
related: [S37020, S37024, S37140, S37141, S37301]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [Lagrangian, Clifford, frame, symplectic, W-state, product, second-layer]
lean:
statement_sha: 308b0fa3fa49dfdd
---

## Statement

Let $u$ be a stabilizer state on $N$ qubits with support $A_u=a_u+V_u$, $B$ a coordinate set, and $B'\subseteq B$ with $\pi_{B'}(V_u)=\mathbb F_2^{B'}$ (for instance an information set of $\pi_B(V_u)$, of size $\dim\pi_B(V_u)$). Let $c=[N]\setminus B'$ and let $\mathcal C_c$ be the set of Clifford unitaries $I_{B'}\otimes g_c$ with $g_c$ a Clifford unitary on the qubits of $c$. Let $\delta$ be the Lagrangian distance of S36780 and $Y_I=\{x\in\mathbb F_2^N:|x_I|\ge2\}$.
(a) Some $g\in\mathcal C_c$ maps $u$ to a nonzero multiple of a stabilizer state of support $\mathbb F_2^N$.
(b) For every $g\in\mathcal C_c$ and all stabilizer states $v,w$: $\delta(gv,gw)=\delta(v,w)$ and $\dim\pi_{B'}(V_{gv})=\dim\pi_{B'}(V_v)$; if $\phi:\mathbb F_2^N\to\mathbb C$ vanishes on $Y_B$, then $\phi$ and $g\phi$ vanish on $Y_{B'}$; and if $\phi=\sum_{v\in T}c_vv$ with all $c_v\ne0$ and no nonempty $N_0\subseteq T$ with $\sum_{N_0}c_vv=0$, then $g\phi=\sum_{v\in T}c_v\,gv$ has the same two properties.

## Description

The deficit $\Delta_u=\max_Td-d_u$ of the closure S37020(a), and with it the aligned ancestors of S37140, are frame artifacts. Proof of (a): let $L^0$ be the elements of the Lagrangian $L_u$ with zero $X$-part on $B'$; since $X(L_u)=V_u$ projects onto $\mathbb F_2^{B'}$, $\dim L^0=|c|$; the restriction $\mu$ of $L^0$ to the $c$-coordinates is injective (a kernel element is $Z^{z}$ with $z$ supported on $B'$ and $z\perp V_u$, so $z=0$), and its image is isotropic for the $c$-symplectic form because the $B'$-part of the form vanishes on $L^0$. So $\mu(L^0)$ is a Lagrangian of the $c$-qubits; a Clifford on $c$ sends it to the $X$-type Lagrangian, after which no nonzero stabilizer of $u$ is $Z$-type, i.e. $\dim V_{gu}=N$. (b): $g$ induces $\mathrm{id}_{B'}\oplus S$ on $\mathbb F_2^{2N}$, a linear bijection fixing the $X$-parts on $B'$; it acts on each fibre $\{x_{B'}\}\times\mathbb F_2^c$ separately, and $Y_{B'}$ is a union of fibres contained in $Y_B$; linearity and injectivity give the decomposition claims. Examples: $\mathbf 1_B\otimes\mathbf 1_{\{0\}}$ (T2 of round 55) becomes full-support under Hadamards on the $y$-qubits, while its aligned ancestor $\mathbf 1_B\otimes\mathbf 1$ becomes small; a staircase cut piece becomes full-support under Hadamards on its pinned qubits.

## Evidence

`attacks/round56-milestone/02-ull-adversary.md`, Section 1.1 (Lemma F).

## History

- 2026-11-23 created in round 56 by line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
