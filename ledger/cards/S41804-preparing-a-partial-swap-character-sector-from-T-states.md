---
id: S41804
aliases: [S41804]
kind: lemma
title: Preparing a partial-swap character sector from m(2K+L) T states
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001]
related: [S41802, S41803, S41805]
proofs: [attacks/round65-exponent/exponent-proof.md#s41804-postselected-clifford-preparation-of-the-phased-witness]
referees: [attacks/auto-S41807-referee-partial-swap-chain/03-referee-S41804.md]
tags: [T-state, lower-bound, stabilizer-map, round65]
statement_sha: 776fd7b05b29f4e1
---

## Statement

Let $C_0\subseteq\mathbb F_2^L$ be a binary linear code whose word weights are divisible by eight, and let $H\subseteq C_0^m$ be a subspace for $m\ge1$. In each block, coordinate $i$ selects a group of $b_i\ge1$ disjoint pairs to swap between parties $A$ and $B$. Put $K=\sum_{i=1}^L b_i$ and $k=mK$. For a character $\sigma:H\to\{1,-1\}$, let $\mathcal S_\sigma$ be the labels of its simultaneous eigenspace in the real, normalized product Bell basis $B_v$, $v\in\mathbb F_2^{2k}$, where the pair labelled $(x,y)$ has Bell vector $2^{-1/2}\sum_{e=0}^1(-1)^{ye}|e,e+x\rangle$.

There is a Clifford circuit with stabilizer ancillas and Pauli postselection that takes $T^{\otimes m(2K+L)}$, up to a common nonzero scalar, to

$$
\widetilde U_\sigma=\sum_{v\in\mathcal S_\sigma}t_v\,|B_v\rangle_{AB}|v\rangle_C,
\qquad |t_v|=1.
$$

The three registers contain $k,k,2k$ qubits respectively.

## Description

Use $2b_i+1$ magic qubits per group. A word on this odd number of bits has a unique form $p_i+z_i{\bf1}$ with $p_i$ even and $z_i$ its parity. Postselect the commuting $Z$-type checks that put the full parity word $z$ in $H$, then decode $(p,z)$ by a binary change of basis. For $\omega=e^{i\pi/4}$ the surviving amplitude is proportional to

$$
\omega^{\sum_i |p_i|}
\omega^{\sum_i(2b_i+1)z_i}
(-1)^{\sum_i z_i Q_i(p_i)},\qquad Q_i(p)=|p|/2\bmod2,
$$

where the sums run over all groups in all blocks. Single-qubit Clifford phase gates reduce each coefficient $2b_i+1$ in the middle exponent to $1$ modulo eight. That factor is then $\omega^{|z|}=1$.

The polar form of $Q_i$ is the binary dot product on the even-weight subspace. It is nondegenerate because the orthogonal complement is spanned by the odd-weight all-ones word. In symplectic coordinates $Q_i=\sum_{j=1}^{b_i}x_{ij}y_{ij}$ up to a linear form. Controlled $Z$ gates cancel the latter in the exponent $z_iQ_i$. The remaining sign for each $z$ is its swap eigenvalue on the Bell label $v=(x_{ij},y_{ij})_{ij}$. Postselect the controls in an $X$-basis outcome whose sign agrees with $\sigma$ on $H$. Character orthogonality keeps exactly $\mathcal S_\sigma$. The first factor supplies the phases $t_v$. Copy the computational label with CNOTs and transform the other copy to the Bell basis with Clifford gates.

## Evidence

`attacks/round65-exponent/exponent-proof.md` gives the parity decoding and the character projection. The resource count is $\sum_i(2b_i+1)=2K+L$ per block.

## History

- 2026-11-27 Recorded the character-space preparation from the project's partial-swap argument.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/03-referee-S41804.md`, fresh-context subagent, agent B's pull request 21): Correct. Minor: the Statement does not name the swaps $S_h$ of [[S41802]] as the operators whose simultaneous eigenspace is meant. Status set to refereed.
