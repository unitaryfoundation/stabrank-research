---
id: S42861
aliases: [S42861]
kind: lemma
title: overlap of two stabilizer codes - ||P_C1 P_C2||^2 is 0 or 2^-(r_1 - rank H), H the part of G_1 commuting with G_2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-far-clusters
uses: [S0001]
related: [S42860, S42862]
proofs: [attacks/auto-S41673-far-clusters/README.md#01-far-clusters]
referees: [attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863]
superseded_by:
tags: [capture, sparsification]
lean:
statement_sha: 4745df59e00e1ed5
---

## Statement

Let $G_1,G_2$ be signed Pauli stabilizer groups on $n$ qubits (abelian, $-I\notin G_k$) of ranks $r_1,r_2$, with code spaces $C_1,C_2$, and let $H=\{g\in G_1:\ gh=hg\text{ for every }h\in G_2\}$. Then
$$P_{C_2}P_{C_1}P_{C_2}=2^{-(r_1-\mathrm{rank}\,H)}\,P_HP_{C_2},$$
where $P_H$ is the projector onto the common $+1$ eigenspace of $H$. Consequently $\|P_{C_1}P_{C_2}\|^2=2^{-(r_1-\mathrm{rank}\,H)}$ if no $g\in H$ has $-g\in G_2$, and $\|P_{C_1}P_{C_2}\|=0$ otherwise.

## Description

Terms $g\in G_1$ that anticommute with an element of $G_2$ are killed by $P_{C_2}(\cdot)P_{C_2}$; the others commute with $P_{C_2}$. For two stabilizer states this is the familiar $|\langle a|b\rangle|^2\in\{0,2^{-m}\}$. Probably standard; carded as the overlap input of [[S42862]]. Proof: `attacks/auto-S41673-far-clusters/README.md#01-far-clusters`, Section 2.

## Evidence

Proof file, Lemma B.

## History

- 2026-12-02 created by agent D (claim PR #85, ids S42860-S42899).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863`); standard (for states it is the textbook overlap formula).
