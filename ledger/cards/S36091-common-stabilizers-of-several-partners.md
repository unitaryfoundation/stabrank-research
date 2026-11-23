---
id: S36091
aliases: [S36091]
kind: lemma
title: common stabilizers of several partners - k terms aligned with t share one signed Pauli with t for all X-parts in a subspace of codimension at most sum of sigma plus sum of e minus max e; low multiplicity forces partners larger than t
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S35970, S36090, S36092, S35821, S35824]
proofs: [attacks/round54-second-layer/10-bounded-multiplicity.md]
referees: [attacks/round54-second-layer/16-referee-10.md]
superseded_by:
tags: [alignment, Pauli-stabilizer, multiplicity, structure, second-layer]
lean:
statement_sha: 669e596e0d2e4809
---

## Statement

Let $t,u_1,\dots,u_k$ ($k\ge1$) be stabilizer states on $n$ qubits with supports $A_t,A_{u_j}$ (directions $V_t,V_{u_j}$, $d_t=\dim V_t$) and $A_t\cap A_{u_j}\ne\emptyset$. Let $I_j\subseteq V_t$ be the set of $X$-parts of the Hermitian Pauli operators fixing both $t$ and $u_j$ (a linear subspace), $\sigma_j=d_t-\dim I_j$ and $e_j=\dim(V_t+V_{u_j})-d_t$. There is a linear subspace $J\subseteq I_1\cap\dots\cap I_k$ with
$$\dim J\ \ge\ d_t-\sum_j\sigma_j-\Big(\sum_je_j-\max_je_j\Big)$$
such that every $v\in J$ is the $X$-part of a Hermitian Pauli operator fixing all of $t,u_1,\dots,u_k$. Moreover $e_j\le\dim V_{u_j}-\dim I_j$; hence if $\dim V_{u_j}\le d_t$ for all $j$, then $\dim J\ge d_t-2\sum_j\sigma_j$.

## Description

By [[S34250]](a), $I_j=\mathrm{Inv}(u_j/t)$ on $A_t\cap A_{u_j}$. Proof: the diagonal part $\Delta_t\cong V_t^\perp$ of $\mathrm{Stab}(t)$ meets $\mathrm{Stab}(u_j)$ in a subgroup of index $2^{e_j}$ (sign compatibility is automatic at a common point); with a homomorphic section $v\mapsto Q_0(v)$ of $\mathrm{Stab}(t)\to V_t$, the $\delta\in\Delta_t$ with $Q_0(v)\delta\in\mathrm{Stab}(u_j)$ form a coset $c_j(v)+H_j$, $c_j$ a homomorphism, and a common element exists iff $(c_j(v))_j$ lies in the image of $\Delta_t\to\prod_j\Delta_t/H_j$, whose cokernel has dimension $\le\sum e_j-\max e_j$. For $e_j$: $V_t\cap V_{u_j}\supseteq I_j$.

Reading: two strongly aligned partners (small $\sigma$) can avoid sharing a Pauli with $t$ only by sticking out of $A_t$ (large $e$), i.e. by being larger than $t$. This is the mechanism of the BM counterexample [[S35970]] ($\sigma=1$, $e=D$, $J=0$) and of carving ([[S36090]]). For a term of maximal dimension in a decomposition, $k$ partners with $2\sum\sigma_j\le d_t-3$ force a Pauli of $X$-weight $\ge3$ fixing $k+1$ terms, i.e. a move of [[S35821]] removing $k+1$ terms. Used in [[S36092]].

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.2 (Lemma 2, with checks against S35970, carving, padding, staircases).

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/16-referee-10.md (fixes listed there).
