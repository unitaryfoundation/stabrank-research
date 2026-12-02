---
id: S41802
aliases: [S41802]
kind: lemma
title: "A sparse price sum for partial swaps lower-bounds every character projector"
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S41801]
related: [S41803]
proofs: [attacks/round65-exponent/exponent-proof.md#s41802-a-rectangle-projector-with-nearly-the-price-of-the-identity, attacks/round65-exponent/partial-swap-geometry.svg]
referees: [attacks/auto-S41807-referee-partial-swap-chain/01-referee-S41802.md]
tags: [asymptotic-spectrum, partial-swap, projector]
statement_sha: 4da129abd6f40872
---

## Statement

Fix $0<u<1$, $v=\sqrt{1-u^2}$, $W=2(u+v)$, and $\lambda=2(1-v)/(u+v)$. Place two $k$-qubit input registers at $(u,v),(-u,v)$ and their respective outputs at the antipodal points. Let $H\le\mathbb F_2^k$ act on the registers by the operators $S_h$ that swap input qubits across the registers at precisely the coordinates where $h_j=1$. For any character $\sigma:H\to\{\pm1\}$, define its projector $\Pi_\sigma=|H|^{-1}\sum_{h\in H}\sigma(h)S_h$, viewed as a four-leg tensor on these sites. If
$$
 E=\sum_{0\ne h\in H}2^{-\lambda |h|}<1,
$$
then $\Pi_\sigma\ne0$ and its raw Euclidean price obeys
$$
 P(\Pi_\sigma)\ge4k+W\log_2(1-E).
$$
If one coordinate controls several disjoint swaps together, $|h|$ denotes the Hamming weight after expanding that coordinate into the elementary swap slots.

## Description

The identity has two antipodal wires per pair, hence price $4k$. Each selected swap replaces two wires of length $2$ by two of length $2v$. Thus $P(S_h)=4k-4(1-v)|h|$. For the spectral point on the rectangle, this gives $F(S_h)/F(I)=2^{-\lambda |h|}$. Apply subadditivity of $F$ to $I=|H|\Pi_\sigma-\sum_{h\ne0}\sigma(h)S_h$. Invariance under nonzero scalars gives $F(\Pi_\sigma)\ge (1-E)F(I)>0$.

## Evidence

The proof note derives the four-terminal estimate directly from the partial-swap character identity and [[S41801]].

## History

- 2026-11-27 Added in round 65 for the explicit lower bound on the exact stabilizer-rank exponent.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/01-referee-S41802.md`, fresh-context subagent, agent B's pull request 21): Correct; constants $W$, $\lambda$ and $P(S_h)=4k-4(1-v)|h|$ checked, subadditivity and $\Pi_\sigma\ne0$ from the spectral-point axioms of [[S41561]]. Status set to refereed.
