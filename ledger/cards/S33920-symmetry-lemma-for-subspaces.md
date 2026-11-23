---
id: S33920
aliases: [S33920]
kind: lemma
title: symmetry lemma for subspaces - if a subspace U lies in the eps-eigenspace of a Hermitian Pauli P, every element of every minimal spanning family of U is a P-eigenvector with eigenvalue eps
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0316, S0031]
related: [S33921, S33922, S33923, S33460]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/48-referee-43.md]
superseded_by:
tags: [symmetry, structure, pencil]
lean:
statement_sha: fe5e8a7938aeaa7b
---

## Statement

Let $U\ne0$ be a subspace of $n$-qubit space, $P$ a Hermitian Pauli operator and $\varepsilon=\pm1$ with $Pu=\varepsilon u$ for every $u\in U$. If $s_1,\dots,s_m$ are stabilizer states whose span contains $U$ and $m$ is the least possible, then $Ps_j=\varepsilon s_j$ for every $j$.

## Description

For $Q$ anticommuting with $P$, $\Pi^\varepsilon_P\Pi^\pm_Q$ is $\frac12$ on $U$, so the subspace rank of $\Pi^\pm_QU$ is at least $m$. Hence no $s_j$ is killed by $\Pi^+_Q$ or $\Pi^-_Q$, i.e. no $s_j$ is an eigenvector of any Pauli anticommuting with $P$. A stabilizer state that is not a $P$-eigenvector has an element of its stabilizer group anticommuting with $P$. Finally a $(-\varepsilon)$-eigenvector would be killed by $\Pi^\varepsilon_P$. For $\dim U=1$ this is [[S0316]], with the sign added. Main use: the $\tau$-pencil $g\otimes\mathbb C^\ell_{(1)}$ lies in the $(-1)$-eigenspace of $\prod_{i\in P}Z_i$, so its minimal families live on the odd strings of the pencil register.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Lemma 43.2.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/48-referee-43.md (fixes listed there).
