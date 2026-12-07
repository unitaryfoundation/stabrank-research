---
id: S46824
aliases: [S46824]
kind: proposition
title: four Lagrangians need not split - for every n >= 2 the Lagrangians of |0^n>, |+^n> and of two graph-type states with matrices J (reversal) and JN (reversal times shift) admit no nontrivial orthogonal splitting, so there is no bounded block normal form for four stabilizer states
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43021-rank-three-fidelity
uses: [S0001]
related: [S46820, S43021, S46822]
proofs: [attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples]
referees: [attacks/auto-S43021-rank-three-fidelity/referees.md#06-referee-s46824]
superseded_by:
tags: [stabilizer-states, normal-form, barrier]
lean:
statement_sha: f10c3313be8c9d39
---

## Statement

Call Lagrangians $L_1,\dots,L_m\subseteq V=\mathbb F_2^{2n}$ *split* if $V=V'\oplus V''$ with $V',V''$ nonzero and symplectically orthogonal, and $L_j=(L_j\cap V')\oplus(L_j\cap V'')$ for every $j$. For $n\ge2$ let $J$ be the $n\times n$ reversal matrix over $\mathbb F_2$ ($Je_j=e_{n+1-j}$) and $N$ the shift ($Ne_j=e_{j+1}$ for $j<n$, $Ne_n=0$). Then the four Lagrangians
$$L_1=\{(0|z)\},\quad L_2=\{(x|0)\},\quad L_3=\{(x|Jx)\},\quad L_4=\{(x|JNx)\}$$
do not split. Hence for every $n\ge2$ there are four $n$-qubit stabilizer states (any states with these Lagrangians) such that no Clifford maps all four to tensor products over the same nontrivial partition of the qubits.

## Description

A barrier for the method of [[S46820]], not for [[S43021]]. Every triple of stabilizer states splits into pieces on one qubit or one pair (S46820), which makes rank three a bounded problem. This family shows that the same is false for four states, for every $n$. Its pairwise distances are all at least $n-1$, so its spans are covered by the near-orthogonality bound of [[S46822]]. Whether some non-split quadruples of unbounded size have all pairwise distances small is open. Those would be the rank-4 analogue of the chains named on S43021.

**Proof** (`01-agent-triples.md`, Proposition Q4).
- A splitting forces $V'=\{(u|z):u\in U',z\in Z'\}$ and $V''=\{(u|z):u\in U'',z\in Z''\}$ with $U'\oplus U''=Z'\oplus Z''=\mathbb F_2^n$.
- $L_3$ gives $JU'=Z'$ and $JU''=Z''$. $L_4$ then gives $NU'\subseteq U'$ and $NU''\subseteq U''$.
- Every nonzero $N$-invariant subspace contains $e_n$, so one of $U',U''$ is $0$, a contradiction.
- A tensor-product splitting of states after a Clifford gives a splitting of their Lagrangians ([[S0001]] for the states).

## Evidence

Proof file above, with the cases $n=2,3$ written out.

## History

- 2026-12-07 proved by agent B (claim S43021, run 98b, PR 201, ids S46820-S46859); awaiting a referee.
- 2026-12-07 fresh-context referee `06-referee-S46824`: Correct, no required fixes. It checked by hand that $J$ and $JN$ are symmetric, that a splitting is forced into the product form (using the half-dimension count), that $JU'=Z'$ and $NU'\subseteq U'$, and that $e_n$ lies in every nonzero $N$-invariant subspace. It also checked the $n=2,3$ cases and the distances. It did not referee the Description's remark that [[S46822]] covers this family. Novelty: standard, the symplectic analogue of the four-subspace problem (one indecomposable nilpotent Jordan block); still a valid barrier for [[S46820]]. Status refereed.
