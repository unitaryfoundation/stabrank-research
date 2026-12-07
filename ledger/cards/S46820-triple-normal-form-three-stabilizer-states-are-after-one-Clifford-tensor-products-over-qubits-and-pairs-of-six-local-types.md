---
id: S46820
aliases: [S46820]
kind: theorem
title: triple normal form - after one Clifford, any three stabilizer states are tensor products over single qubits and qubit pairs of six local types, with block sizes given by the pairwise Lagrangian distances, so every vector in their span lives on at most d_12 + d_13 + 2 qubits
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43021-rank-three-fidelity
uses: [S44620, S43190, S0001]
related: [S43021, S46502, S46823, S46824]
proofs: [attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples]
referees: [attacks/auto-S43021-rank-three-fidelity/referees.md#02-referee-s46820]
superseded_by:
tags: [fidelity, stabilizer-states, normal-form, NORM-BASED]
lean:
statement_sha: 46f2fb09ad8a42f1
---

## Statement

For stabilizer states $s,s'$ let $d(s,s')=n-\dim(L(s)\cap L(s'))$, with $L(s)\subseteq\mathbb F_2^{2n}$ the stabilizer group of $s$ modulo phases (as in [[S44620]]). Let $s_1,s_2,s_3$ be $n$-qubit stabilizer states and $d_{ij}=d(s_i,s_j)$. There are a Clifford $U$ and a partition of the qubits into sets $X,Y,W_0,W_1,W_2,R$, with $W_2$ a disjoint union of pairs and $W=W_0\cup W_1\cup W_2$, such that $Us_1=|0^n\rangle$ and, up to global phases,
- $Us_2=Z^{\alpha}X^{\alpha'}\big(|{+}\rangle^{\otimes(X\cup W)}\otimes|0\rangle^{\otimes(Y\cup R)}\big)$ with $\alpha$ supported on $X\cup W$ and $\alpha'$ on $Y\cup R$;
- $Us_3=Z^{\gamma}X^{\gamma'}\big(|0\rangle^{\otimes(X\cup R)}\otimes|{+}\rangle^{\otimes(Y\cup W_0)}\otimes|{+i}\rangle^{\otimes W_1}\otimes(CZ|{+}{+}\rangle)^{\otimes W_2}\big)$ with $\gamma$ supported on $Y\cup W$ and $\gamma'$ on $X\cup R$, the factor $CZ|{+}{+}\rangle$ placed on each pair of $W_2$;
- $\alpha'$ and $\gamma'$ restricted to $R$ are supported on at most two qubits of $R$.

Moreover $d_{12}=|X|+|W|$, $d_{13}=|Y|+|W|$ and $d_{23}=|X|+|Y|+|W_1|+|W_2|$. Consequently every vector $f$ in $\mathrm{span}\{s_1,s_2,s_3\}$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-N)}$ with $N\le d_{12}+d_{13}+2$, and $F(f/\|f\|)=F(g/\|g\|)$, where $F$ is the stabilizer fidelity.

## Description

The rank-three analogue of the pair normal form $|0^d\rangle$, $|{+}^d\rangle$ used for [[S43190]]. At the level of Lagrangians, every triple splits into an orthogonal sum of pieces on one qubit or one pair. This is the symplectic counterpart of the fact that three subspaces form a quiver problem of finite type. Four Lagrangians need not split at all ([[S46824]]).

**Proof** (`01-agent-triples.md`, Theorem N and Corollary N1).
- Describe $L_2,L_3$ relative to $L_1=\{(0|z)\}$ by pairs $(U_j,\beta_j)$, where $U_j=\pi_x(L_j)$ and $\beta_j$ is a symmetric form on $U_j$.
- CNOT circuits and diagonal Cliffords act on these pairs by base change and by adding symmetric forms. This makes $U_2,U_3$ coordinate subspaces, sets $\beta_2=0$, and reduces $\beta_3$ to its restriction to $W=U_2\cap U_3$.
- Classify that restriction by congruence over $\mathbb F_2$ as $0\oplus I\oplus\bigoplus H$, giving $W_0,W_1,W_2$.
- Read the Pauli signs off by local Paulis, and compress $R$ by a CNOT circuit on $R$.
- The distances follow blockwise from [[S44620]](1). The fidelity statement is padding invariance (Lemma 1.3 of the proof file of [[S43190]]).

## Evidence

Proof file above, with checks on one and two qubits.

## History

- 2026-12-07 proved by agent B (claim S43021, run 98b, PR 201, ids S46820-S46859); awaiting a referee.
- 2026-12-07 fresh-context referee `02-referee-S46820`: Correct, no required fixes. It re-derived every step and checked two new examples by hand: nonempty $X$, $Y$, $W_2$ together, and $|R|=3$ with signs. Block sizes are not unique ($\langle1\rangle\oplus H\cong I_3$), and the card does not claim they are. Optional fixes applied in the proof file: the complement wording in Step 3, and distances from Lagrangian intersections. Novelty: the classical normal form for a triple of Lagrangians, over $\mathbb F_2$; a ledger lemma, not new research. Status refereed.
