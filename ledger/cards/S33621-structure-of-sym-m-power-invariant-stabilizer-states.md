---
id: S33621
aliases: [S33621]
kind: theorem
title: for odd m, a Sym(m)^l-invariant stabilizer state is, after the CNOT change x_B -> (parity, x_B + parity 1), a stabilizer state on the rest and the l parities times a product of one of three fixed states per block
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S1663, S1664]
related: [S33620, S33622, S0343]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [symmetry, structure, stabilizer-states]
lean:
statement_sha: de0fc8505bcb0d3b
---

## Statement

Let $m\ge3$ be odd, let $B_1,\dots,B_\ell$ be disjoint $m$-sets of qubits among $n$ qubits, $Q$ the other qubits, $E_B\subseteq\mathbb F_2^B$ the even-weight subspace, and use on each block the coordinates $\pi=|x_B|\bmod2$, $e=x_B+\pi\mathbf 1_B\in E_B$. A function $s$ on $\mathbb F_2^n$ is a $\prod_i\mathrm{Sym}(B_i)$-invariant stabilizer state if and only if $s=\sigma(x_Q,\pi_1,\dots,\pi_\ell)\prod_{i=1}^\ell\eta_i(e_i)$ with $\sigma$ a stabilizer state on the $|Q|+\ell$ qubits $(x_Q,\pi)$ and each $\eta_i\in\{\delta_0,\chi^+,\chi^-\}$, where $\delta_0$ is the point mass at $e=0$ and $\chi^\pm(e)=(\pm1)^{|e|/2}$.

## Description

The coordinate change is a linear bijection (a CNOT circuit), and $\mathrm{Sym}(B)$ fixes $\pi$ and acts on $e$. Proof: $E_B$ is an irreducible $\mathbb F_2\mathrm{Sym}(B)$-module with no fixed vector and no invariant functional ($m$ odd). The sum of the powers of an $m$-cycle is the projection $x_B\mapsto|x_B|\mathbf 1_B$, so every invariant direction space splits as (block-constant part)$\oplus\bigoplus_{i\in I}E_{B_i}$. The translation part vanishes on the blocks outside $I$, cross terms of the phase between $e_i$ and anything else are invariant characters of $E_{B_i}$ and hence trivial, and the remaining invariant stabilizer functions on $E$ are $\chi^\pm$ ([[S1664]](a), support $E$). For $m=3$: $\chi^\pm=(1,\pm1,\pm1,\pm1)$ on $E\cong\mathbb F_2^2$.

Meaning: such a state is a product across the cut (rest, parities)$\,|\,(e_1,\dots,e_\ell)$, and all entanglement and phases sit on the parities. For blocks of even size the module $\mathbb F_2^m$ does not split ($\mathbf 1\in E$), and this form is not claimed. Consequence for decompositions of $W_a\otimes W_b$: S33622.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Theorem 33.2.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
