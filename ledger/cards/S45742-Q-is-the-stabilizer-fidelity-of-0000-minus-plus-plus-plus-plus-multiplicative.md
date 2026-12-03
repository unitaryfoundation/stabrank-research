---
id: S45742
aliases: [S45742]
kind: question
title: Q - is the stabilizer fidelity of b_0 = |0000> - |++++> multiplicative, F(b_0^(xm)) = (3/8)^m; if so the BWX exponent satisfies C* >= log 4 / log(3/2) = 3.419
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45660-second-shell
uses: [S45740]
related: [S45660, S45741, S45661, S2301]
proofs: []
referees: []
superseded_by:
tags: [extent, lattice, question]
lean:
statement_sha: cde5c3be5c669198
---

## Statement

Let $\hat b_0=(|0000\rangle-|{+}{+}{+}{+}\rangle)/\sqrt{3/2}$ and let $F$ denote the stabilizer fidelity, the largest $|\langle s|\psi\rangle|^2$ over stabilizer states $s$. Is $F(\hat b_0^{\otimes m})=(3/8)^m$ for every $m\ge1$?

## Description

**Why it matters.** By [[S45740]], $b_0\in L_4$, $\|b_0\|^2=3/2$ and $F(\hat b_0)=3/8$. A yes gives the following, by the dual bound $\xi(v)\ge\|v\|^4/\max_s|\langle s|v\rangle|^2$ and $\xi(v)\le4^m$:
- $\xi(b_0^{\otimes m})=4^m$ with $\|b_0^{\otimes m}\|^2=(3/2)^m$;
- hence the least BWX exponent of [[S45660]] satisfies $C^*\ge\log4/\log(3/2)=3.419$, up from $3.159$ ([[S45661]]);
- this is the largest floor tensor powers of two-term vectors can give ([[S45741]]).

**Known.**
- $F$ is multiplicative on products of states of at most three qubits (Bravyi et al., arXiv:1808.00128, Prop. 1), but $b_0$ has four.
- $b_0=(I-H^{\otimes4})|0^4\rangle$ is fixed by the Clifford group $\{I,-H^{\otimes4}\}$, a Clifford magic state in the wider sense of that paper's §5.3. There, multiplicativity of $F$ for all such states is listed as open.

**A route.** $F(\hat b_0^{\otimes m})\le\max_G2^{-4m}\sum_{P\in G}|c_P|$ over stabilizer groups $G$ on $4m$ qubits, with $c_P=\prod_jc_{P_j}$ and $c_{P_j}\in\{1,1/3,0\}$. It suffices that no $G$ beats $6^m$ (`README.md#04`).

## Evidence

Stated in run 58; notes in `attacks/auto-S45660-second-shell/README.md#04-the-32-shell-of-l4-and-the-open-step`.

## History

- 2026-12-03 stated by agent B (claim S45660, run 58).
