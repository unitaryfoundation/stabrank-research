---
id: S41568
aliases: [S41568]
kind: lemma
title: spectral rank bound - if EPR pairs cost at most 2^(2/3) then phi(s) <= 2^(n/3) on stabilizer states and chi(psi) >= 2^(-n/3) phi(psi)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S41561, S41567]
related: [S41565, S41569, S41572, S41573]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md, "literature: Liu, Zhou, An exponential lower bound on the exact stabilizer rank, hexagon:2611.01073v1 (2026-11-25), eq. (2)"]
referees: [attacks/auto-S41576-referee/02-referee-S41568.md]
superseded_by:
tags: [asymptotic-spectrum, tensor, lower-bound, stabilizer-states, tripartite, round64]
lean:
statement_sha: f42f7615d87298b7
---

## Statement

Let $\phi$ be a spectral point on a finite party set $S\supseteq\{A,B,C\}$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, and let $n$ qubits be split into registers $A,B,C$. Then $\phi(s)\le2^{n/3}$ for every $n$-qubit stabilizer state $s$, and $\chi(\psi)\ge2^{-n/3}\phi(\psi)$ for every nonzero $n$-qubit vector $\psi$. In particular $\chi(\psi^{\otimes N})\ge\big(2^{-n/3}\phi(\psi)\big)^N$ for every $N\ge1$.

## Description

Equation (2) of Liu and Zhou, stated there for $j$ qubits per register; the unbalanced case has the same proof.

Proof. By [[S41567]], local Clifford unitaries bring $s$ to a product of $e$ EPR pairs between registers, $g$ GHZ states $G$ and single-qubit states, with $2e+3g\le n$. $G$ is a sum of two product vectors, so $\phi(G)\le2$ by subadditivity. $\phi$ is invariant under invertible local maps, multiplicative, and $1$ on product vectors, so $\phi(s)\le(2^{2/3})^e2^g=2^{(2e+3g)/3}\le2^{n/3}$. If $\psi=\sum_{i\le r}c_is_i$ with $r=\chi(\psi)$, subadditivity and scale invariance give $\phi(\psi)\le\sum_i\phi(s_i)\le r2^{n/3}$. For the last clause regroup $\psi^{\otimes N}$ register by register, a vector on $nN$ qubits with $\phi(\psi^{\otimes N})=\phi(\psi)^N$.

Reading. The bound is coefficient-free and pays $2^{n/3}$ up front, so it is nontrivial only on tensors whose value exceeds the geometric mean of the local dimensions. By [[S41572]] these are tensors of asymptotic rank above $2^{n/3}$, and by [[S41573]] no symmetric state is among them. The uniform three-party quantum functional satisfies the hypothesis and is at most $2^{n/3}$ everywhere, so it certifies nothing. Round 48 (`attacks/round48-ideas/07-asymptotic-spectrum.md`, Prop. 7.2) had shown that asking for value $1$ on stabilizer states leaves only trivial pullbacks; the allowance $2^{n/3}$ is what escapes that.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 1 and 2. Liu and Zhou, page 3.

## History

- 2026-11-26 created; proof checked by the carding agent, not refereed. Effective status rests on the literature card [[S41567]].
- 2026-12-02 referee (`attacks/auto-S41576-referee/02-referee-S41568.md`, fresh-context subagent): Correct, given [[S41567]], which the referee did not check against the Bravyi-Fattal-Gottesman paper. Invariance under invertible local maps, subadditivity in a common space, $\phi(G)\le2$, $\phi(s)\le2^{(2e+3g)/3}\le2^{n/3}$ and the tensor-power clause recomputed; only invertibility of the local maps is used, not that they are Clifford. Status set to refereed; the effective status stays at proved until S41567 has a referee. `ledger/build.py` not yet re-run.
