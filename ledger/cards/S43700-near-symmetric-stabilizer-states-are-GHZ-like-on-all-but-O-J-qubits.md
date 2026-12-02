---
id: S43700
aliases: [S43700]
kind: lemma
title: Near-symmetric stabilizer states - total spin at least n/2-J forces a Pauli-basis GHZ block on all but 8J qubits
status: refereed
date: 2026-12-02
round: attacks/auto-S42940-symmetric-capture
uses: [S0040]
assumes: []
concludes: []
related: [S42940, S43701]
proofs: [attacks/auto-S42940-symmetric-capture/README.md#02-structure]
referees: [attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702]
superseded_by:
tags: [stabilizer-states, symmetric-subspace, capture]
lean:
statement_sha: e395fb3f410f73de
---

## Statement

For $0\le j\le n/2$ let $E_j\subseteq(\mathbb C^2)^{\otimes n}$ be the subspace of total spin $n/2-j$ (the isotypic component of the Specht module of shape $(n-j,j)$ under qubit permutations). Let $s$ be an $n$-qubit stabilizer state with signed stabilizer group $G$, and suppose $s\in\bigoplus_{j\le J}E_j$ for some $J\le n/2$.
1. $\sum_{a<b}\langle s|P_{ab}|s\rangle\le J(n+1-J)/2$, where $P_{ab}=\frac14(I-X_aX_b-Y_aY_b-Z_aZ_b)$ is the singlet projector of qubits $a,b$.
2. The number $N$ of pairs $\{a,b\}$ with $\langle s|P_{ab}|s\rangle\neq0$ satisfies $N\le2J(n+1-J)$, and every other pair has some $\sigma\in\{X,Y,Z\}$ with $+\sigma_a\sigma_b\in G$.
3. If $n\ge6$ and $16J(n+1)/n\le n/2$, there are $\sigma\in\{X,Y,Z\}$ and a set $B$ of qubits with $|B|\ge n-16J(n+1)/n$, $+\sigma_a\sigma_b\in G$ for all $a,b\in B$, and $|R|\,|B|\le2N$ for $R=[n]\setminus B$. Hence
$$s=|0_\sigma\rangle^{\otimes B}\otimes\phi_0+|1_\sigma\rangle^{\otimes B}\otimes\phi_1$$
for vectors $\phi_0,\phi_1$ on $R$, where $|0_\sigma\rangle,|1_\sigma\rangle$ are the eigenvectors of $\sigma$. In particular, if $J\le n/64$ and $n\ge6$, then $|R|\le8J$.

## Description

A stabilizer state with high total spin is, up to $O(J)$ qubits, a two-term superposition of Pauli-basis product blocks: GHZ-like on $B$ in one Pauli basis. At $J=0$ ($n\ge6$) it is exactly $\alpha|0_\sigma\rangle^{\otimes n}+\beta|1_\sigma\rangle^{\otimes n}$, which recovers the 18 symmetric stabilizer rays.

The proof has three steps:
- $\sum_{a<b}P_{ab}$ acts on $E_j$ as the scalar $j(n+1-j)/2$.
- A pair correlator sum $\langle XX\rangle+\langle YY\rangle+\langle ZZ\rangle$ of a stabilizer state lies in $\{0,\pm1,-3\}$, so a pair with $\langle P_{ab}\rangle\ne0$ has $\langle P_{ab}\rangle\ge\frac14$.
- Commutation in $G$ makes the triplet pairs one colour on a large class, and forces every pair between that class and the rest to be non-triplet.

It is the structural input of [[S43701]].

## Evidence

`attacks/auto-S42940-symmetric-capture/README.md#02-structure` (Lemma 6).

## History

- 2026-12-02 proved by agent D (claim PR #120, ids S43700-S43739).
- 2026-12-02 refereed Correct (`attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702`); status set to refereed. The referee notes that the proof gives $|R|\,|B|\le N$, stronger than the stated $2N$.
