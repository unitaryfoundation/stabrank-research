---
id: S41577
aliases: [S41577]
kind: lemma
title: delta-preserving transfer - chi_(delta_1)(T^m) >= chi_(delta_1 + eps)(psi) for every unit psi and m >= tau_eps(psi), the eps-approximate T-count
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
related: [S4233, S0302, S41576]
proofs: [attacks/round64-spectral-point/02-approximate-rank.md]
referees: [attacks/auto-S41584-referee/01-referee-S41577.md]
superseded_by:
tags: [transfer, T-state, approximate-rank, round64]
lean:
statement_sha: 3668e258a5311aca
---

## Statement

For a unit vector $\psi$ on $n$ qubits and $\epsilon\ge0$ let $\tau_\epsilon(\psi)$ be the least $t$ such that some Clifford circuit $C$ with $t$ $T$ gates on $n+\lambda$ qubits, $\lambda\ge0$ arbitrary, has $\|C|0^{n+\lambda}\rangle-\psi\otimes|0^\lambda\rangle\|\le\epsilon$ (infinite if there is none). Then for all $\delta_1,\epsilon\ge0$ with $\delta_1+\epsilon\le1$ and every $m\ge\tau_\epsilon(\psi)$:
$$\chi_{\delta_1}(T^{\otimes m})\ \ge\ \chi_{\delta_1+\epsilon}(\psi).$$
In particular $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$.

## Description

The general transfer principle whose Dicke case is sealed in [[S4233]] (there with $\delta_1=\epsilon=\delta'/2$; the proof pointer of that card is outside the repository). Stated separately so that it can be used for other targets, and with the two errors kept apart: for an exact Clifford+$T$ state $\epsilon=0$ and nothing is lost in $\delta$.

Proof. With $t=\tau_\epsilon(\psi)$, gate teleportation turns $C$ into an instrument on the magic register: stabilizer maps $K_b$, $b\in\{0,1\}^t$, with $\sum_bK_b^\dagger K_b=\mathbb 1$ and $K_bT^{\otimes t}=2^{-t/2}e^{i\theta_b}C|0\rangle$. If $v$ is in a span of $r$ stabilizer states with $\|v-T^{\otimes t}\|\le\delta_1$, then $\sum_b\|K_b(v-T^{\otimes t})\|^2\le\delta_1^2$, so some branch has $\|K_bv-K_bT^{\otimes t}\|\le\delta_12^{-t/2}$. Rescaling, $w=2^{t/2}e^{-i\theta_b}K_bv$ is in a span of $r$ stabilizer states and within $\delta_1$ of $C|0\rangle$, hence within $\delta_1+\epsilon$ of $\psi\otimes0^\lambda$; contracting with $\langle0^\lambda|$ gives the claim for $m=t$. For $m>t$ measure the $m-t$ extra magic qubits in the $Z$ basis and average over the branches in the same way.

The point of the averaging is that a single postselected branch has amplitude $2^{-t/2}$ and would turn an error $\delta$ into $\delta2^{t/2}$; the instrument as a whole is an isometry.

## Evidence

`attacks/round64-spectral-point/02-approximate-rank.md`, Section 1.

## History

- 2026-11-26 created; searched the object index of [[S0040]] first: [[S4233]] is the only transfer card there and its Statement is restricted to $D^n_k$. Not refereed.
- 2026-12-01 referee (`attacks/auto-S41584-referee/01-referee-S41577.md`, fresh-context subagent): Correct. Gate-teleportation gadget recomputed for one $T$ gate (factor $2^{-1/2}$, phase $1$ or $e^{i\pi/4}$ in both outcomes); $\sum_bK_b^\dagger K_b=\mathbb 1$ needs a sum over the last outcome first, a sentence the proof file omits; the rescaling by $2^{t/2}$ is legitimate because S0040 allows a non-unit approximant; the hypothesis $\delta_1+\epsilon\le1$ is unused and harmless. Status set to refereed; `ledger/build.py` not yet re-run.
