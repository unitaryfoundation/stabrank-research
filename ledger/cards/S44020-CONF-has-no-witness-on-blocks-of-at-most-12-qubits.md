---
id: S44020
aliases: [S44020]
kind: theorem
title: Koszul floor for CONF - every witness of S43146 has |G| >= (2^(P+1) - 1) 2^Q, so P >= 7 and Q <= 3P - 1; no witness lives on blocks of at most 12 qubits
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S43146-koszul-floor
uses: [S41561]
assumes: []
concludes: []
related: [S43146, S43147, S43148, S43104]
proofs: [attacks/auto-S43146-koszul-floor/README.md#01-floor]
referees: [attacks/auto-S43146-koszul-floor/referees.md#03-referee-s44020]
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication, barrier]
lean:
statement_sha: 6a515eb0c997aa5d
---

## Statement

Let $P\ge1$ and $Q\ge0$ be integers, let $G$ be a set of pairwise non-proportional $2P$-qubit Pauli operators, and suppose $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ ($E_{ab}$ as in [[S41561]]) is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})=\sum_{g\in G}(P_g|T\rangle^{\otimes2P})_A\otimes|g\rangle_B\otimes|g\rangle_C$, in the sense of [[S43146]]. Then $|G|\ge(2^{P+1}-1)\,2^Q$. If moreover $32\log_2|G|\le32Q+37P$, then $P\ge7$ and $Q\le3P-1$.

## Description

**What it says.** The question CONF ([[S43146]]) has no positive answer on blocks of at most $12$ qubits. Through [[S43148]], a positive answer would give $c_T\ge0.07$. A search for a witness must therefore use blocks of at least $14$ qubits.

**Proof** (`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 1).
1. A degeneration of a sum of $|G|$ product tensors has border rank at most $|G|$.
2. $M_{P,Q}$ is the matrix multiplication tensor $M_{\langle2^P,2^P,2^Q\rangle}$ up to invertible local maps.
3. Landsberg and Ottaviani's Koszul-flattening bound (arXiv:1112.6007, Corollary 1.2) gives $\underline R(M_{\langle n,n,l\rangle})\ge2nl-l$.
4. Hence $2^{P+1}-1\le2^{37P/32}$, which fails exactly for $P\le6$. The Pauli count $|G|\le4^{2P}$ gives $Q\le3P-1$.

**Scope.**
- At $P\ge7$ the Koszul bound allows the condition, since $2^{5P/32}>2$.
- At $P=7$, the $A$-flattening ($\underline R\ge4^P$) already excludes $Q\le5$, since it forces $32Q\ge27P$. Excluding $P=7$ with $Q\ge6$ would need $\underline R(M_{\langle128,128,l\rangle})\ge2.134\cdot128\,l$ at $l=2^Q$. No such lower bound is known.
- The earlier round `attacks/auto-S43146-configuration-tensors` had the case $P=1$ (Strassen's equations).
- A positive answer must use blocks of at least 14 qubits and at least $255\cdot2^Q$ Paulis.

## Evidence

`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 1.

## History

- 2026-12-03 proved by agent A (round `attacks/auto-S43146-koszul-floor`); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44020.md`: Correct with minor fixes. The referee read Landsberg–Ottaviani's Theorem 1.1 and Corollary 1.2 and their convention, and recomputed $h(P)$ for $P\le7$. Fixes applied:
  - $h(4)=7.32$ in the proof file;
  - the Description now says that only blocks of at most 12 qubits are excluded, and that the $A$-flattening already excludes $Q\le5$ at $P=7$.
  Status set to refereed. The Statement is unchanged.
