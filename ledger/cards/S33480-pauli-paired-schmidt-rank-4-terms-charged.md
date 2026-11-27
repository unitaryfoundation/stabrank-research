---
id: S33480
aliases: [S33480]
kind: lemma
title: pairs of Schmidt-rank-4 terms related by an L-local Pauli are charged like low-rank terms - 5 (|T| - t_4 + 2p) <= 56 (|T| - chi(phi))
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0326, S32800]
related: [S33250, S32940, S33251, S32941]
proofs: [attacks/round52-first-rungs/28-referee-14.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, entangled-terms]
lean:
statement_sha: 252199f07d95e972
---

## Statement

Let $\phi\ne0$ be a vector on $R$ and $T$ a decomposition of $W_3\otimes\phi$ into stabilizer states $s$ with $Z_Ls=-s$, $L$ the three $W_3$ qubits. Let $t_4$ be the number of terms whose reduced state on $L$ has rank $4$. Suppose these terms contain $p$ pairwise disjoint pairs $\{s,s'\}$ with $s'$ proportional to $(Q\otimes\mathbb 1)s$, where $Q$ is a Hermitian Pauli operator on $L$ that commutes with $Z_L$ and is not proportional to $\mathbb 1$ or $Z_L$. Then $5(|T|-t_4+2p)\le56(|T|-\chi(\phi))$. In particular, a decomposition of $W_3\otimes W_b$ by $N$ such rank-$4$ terms of $\mathcal D(3,b)$ ([[S0326]]) has at most $\frac{28}5(N-\lceil b/2\rceil)$ such pairs.

## Description

Corrected form of the pairing Remark of round 52 line 14 (Section 2.1 there; Description of [[S33250]]). That Remark says a pair of Clifford encoders $J,JP'$ is worth exactly two product terms. This holds only when the two coefficients agree up to sign. In general $c_1J+c_2JP'=(c_1+c_2)J\Pi_++(c_1-c_2)J\Pi_-$, which is two terms of Schmidt rank $2$.

Proof: $\Pi^Q_\pm=\frac12(\mathbb 1\pm Q)$ maps $s$ to two nonzero $Z_L$-odd stabilizer states of Schmidt rank $2$ (Pauli projections; $\operatorname{ran}_L(s)$ is the whole odd space, on which $Q$ is a non-scalar Pauli). Since $Q^2=\mathbb 1$, $\operatorname{span}\{s,Qs\}=\operatorname{span}\{\Pi^Q_+s,\Pi^Q_-s\}$. Replacing every pair gives a multiset of the same size with $2p$ fewer rank-$4$ terms. Theorem A ([[S32800]]) holds for multisets.

Consequence: a pure family of $\psi_{3,b}$ near slope $\frac12$ has only $o(b)$ such pairs. This does not show that a family below slope $\frac43$ must contain unpaired terms, and line 14's Section 3 claim to that effect is unproved.

## Evidence

`attacks/round52-first-rungs/28-referee-14.md`, Section 2.1 (Lemma P), with a counterexample to the original wording: $c_1t_{\rm id}+c_2(Z_2\otimes\mathbb 1)t_{\rm id}$ at $b=3$, $c_1\ne\pm c_2$, has Schmidt rank $4$.

## History

- 2026-11-21 created in round 52 by referee line 28 (review of line 14).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
