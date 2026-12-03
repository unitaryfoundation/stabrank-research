---
id: S45261
aliases: [S45261]
kind: theorem
title: tree families of product stabilizer states have linear frames - k nodes of a decision tree, as subcube states with a common Z4 character, lie in the span of at most 4k-3 nodes with Gram floor 1/6; extent at most 6(4k-3), uniformly in n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S2301, S40887, S45260]
assumes: []
concludes: []
related: [S43742, S42120, S43822, S44580, S44100, S44380, S44460, S4543, S45262]
proofs: [attacks/auto-S43742-tree-lists/README.md#02-tree-frames]
referees: [attacks/auto-S43742-tree-lists/referees.md#09-referee-s45261]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, gram, block-product, product-list, laminar, NORM-BASED]
lean:
statement_sha: 50af3745d0c89a36
---

## Statement

A subcube of $\mathbb F_2^n$ is $Q=\{y:y_j=a_j\text{ for }j\in R\}$, with fixed set $R$. For $c\in\mathbb Z_4^n$ let $\chi_c(y)=\prod_ji^{c_jy_j}$ and $\phi^c_Q=|Q|^{-1/2}1_Q\chi_c\in(\mathbb C^2)^{\otimes n}$; up to a unimodular scalar this is the product stabilizer state with letter $|a_j\rangle$ on the qubits of $R$ and $(|0\rangle+i^{c_j}|1\rangle)/\sqrt2$ on the others. A decision tree on $n$ bits is a finite rooted tree in which every internal node $u$ carries a bit $j(u)$ carried by no proper ancestor of $u$ and has exactly two children, labelled by the values of $y_{j(u)}$; a node $u$ defines the subcube $Q_u$ fixed by the labels on the path from the root to $u$.

Let $\mathcal T$ be a decision tree on $n$ bits, $c\in\mathbb Z_4^n$, $U$ a set of $k\ge1$ nodes of $\mathcal T$, and $V=\mathrm{span}\{\phi^c_{Q_u}:u\in U\}$. Then there is a set $N$ of at most $4k-3$ nodes of $\mathcal T$ such that $V\subseteq\mathrm{span}\{\phi^c_{Q_d}:d\in N\}$ and the Gram matrix of $(\phi^c_{Q_d})_{d\in N}$ has least eigenvalue at least $\frac16$. Consequently $\tau_{\rm stab}(V)\le6(4k-3)$ ([[S40887]]) and $\xi(v)\le6(4k-3)\|v\|^2$ for every $v\in V$, with $\xi$ the extent of [[S2301]]. None of these bounds depends on $n$.

## Description

HF ([[S43742]]) with a linear frame, for product lists with three dependent rays on a qubit whose words are nodes of one decision tree. The lists of [[S44580]] are of this kind (nodes of a caterpillar), so the theorem covers the class on which sublists fail exponentially; [[S44100]] gives $2^{O(\log^2k)}$ for all product lists.

Proof (section `02-tree-frames` of the round README). Close $U$ under lowest common ancestors, $|M|\le2k-1$. A node of $M$ has at most two nearest $M$-descendants, one below each child. Drop the nodes $M_2$ with two, and add for each $x\in M$ the child $\mathrm{top}(x)$ of its nearest $M$-ancestor on the path to $x$ (unless it is in $M_2$). A dropped node is the sum of two tops, so the span is kept. In the new family every member has at least half of its subcube outside the other members below it, and [[S45260]] with $\theta=\frac12$ gives $\frac16$.

The frame is in general not inside $V$. Not covered: laminar families that are not tree families ([[S45262]] reduces those to zero sets of hitting families), non-laminar families, words with different characters, and alphabets of three mutually unbiased rays.

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#02-tree-frames`. Numerical check: `attacks/auto-S43742-tree-lists/check_tree_frame.py` (400 random trees with $n\le9$, $k\le14$ and random characters: least frame eigenvalue $0.184$, $|N|/k\le2.34$).

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`09-referee-S45261`): Correct, no required fixes, checked by hand including $k=1$, $U$ containing the root, and nodes that are both in $M$ and a top. The optional remark (the reduction to $c=0$ is by the diagonal Clifford $\bigotimes_jS^{c_j}$) was added to the proof. Status refereed.
