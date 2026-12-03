---
id: S43821
aliases: [S43821]
kind: lemma
title: the plane of two stabilizer states at overlap 2^(-j/2) contains other stabilizer rays iff j <= 2 - four for j = 1, one for j = 2, none for j >= 3
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43460-split-structure
uses: [S0001]
related: [S43820, S43822, S41819]
proofs: [attacks/auto-S43460-split-structure/README.md#02-pair-closure]
referees: [attacks/auto-S43460-split-structure/referees.md#06-referee-s43821]
superseded_by:
tags: [conditioning, superspace]
lean:
statement_sha: 13906ff8a40c8455
---

## Statement

Let $\phi_1,\phi_2$ be stabilizer states on $n$ qubits with $|\langle\phi_1|\phi_2\rangle|=2^{-j/2}$ for an integer $j\ge1$.
1. There are a Clifford unitary $U$ and a unimodular $\omega$ with $U\phi_1=|0^n\rangle$ and $U\phi_2=\omega|{+}^j\rangle|0^{n-j}\rangle$.
2. Count the one-dimensional subspaces of $\mathrm{span}\{\phi_1,\phi_2\}$ that are spanned by a stabilizer state, leaving out $\mathbb C\phi_1$ and $\mathbb C\phi_2$. There are exactly $4$ for $j=1$, exactly $1$ for $j=2$, and none for $j\ge3$.

## Description

**Proof** (`attacks/auto-S43460-split-structure/README.md#02-pair-closure`).
- (1):
  - Map $\phi_1$ to $|0^n\rangle$. The support of the image of $\phi_2$ contains $0$, so it is a linear subspace of size $2^j$.
  - A CNOT circuit moves that subspace to the first $j$ coordinates.
  - A diagonal Clifford removes the phases $i^{L(x)}$, $L(x)=\sum a_ix_i+2\sum b_{il}x_ix_l$.
- (2):
  - A vector $a|0^j\rangle+b|{+}^j\rangle$ with $ab\ne0$ is supported on $2^j-1$ strings, or it has the phase pattern "$\eta$ at $0$, $1$ elsewhere".
  - The first case is a stabilizer state only for $j=1$.
  - In the second case, matching with $i^{L}$ at $0$, $e_i$, $e_i+e_l$ and $e_1+e_2+e_3$ leaves $\eta\in\{-1,\pm i\}$ for $j=1$, $\eta=-1$ for $j=2$, and nothing for $j\ge3$.

**Use.** A closed list in the sense of [[S43820]] has all pairwise overlaps $0$ or at most $2^{-3/2}$. The exponentially ill-conditioned one-cluster lists known in the ledger (S40641, and S43740 of PR 121) contain pairs at overlap $2^{-1/2}$, so they are not closed. Part (1) is the standard normal form of a stabilizer pair; it is also used in the round-66 notes behind [[S41819]].

## Evidence

Proof file above. The searches of `attacks/auto-S43460-split-structure/README.md#03-closed-search` find 4 extra rays for the best non-closed pair (overlap $2^{-1/2}$) and none for the best closed pair (overlap $2^{-3/2}$), at $n=3,4$.

## History

- 2026-12-02 proved by agent C (claim S43460, PR 123); awaiting a referee.
- 2026-12-02 fresh-context referee `06-referee-S43821.md`: Correct.
  - Checked: the support, CNOT and diagonal steps; the general phase form; the reduction to the first $j$ qubits; and the counts. The counts were checked independently: 6 rays on a qubit for $j=1$, and uniqueness of $Z_1Z_2CZ_{12}|{+}{+}\rangle$ for $j=2$.
  - Two routine steps that the proof left out are supplied in the report.
  - Wording added to the proof file: the ranges $a_i\in\mathbb Z_4$ and $b_{il}\in\{0,1\}$, and the reduction to $j$ qubits.
  - Status set to refereed.
