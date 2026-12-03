---
id: S45020
aliases: [S45020]
kind: lemma
title: Restriction lemma - k linearly independent product vectors, with arbitrary (possibly dependent) letters, stay linearly independent on some set of at most k-1 tensor factors
status: refereed
date: 2026-12-03
round: attacks/auto-S44780-product-gram-floor
uses: []
assumes: []
concludes: []
related: [S4561, S4564, S44780, S44781]
proofs: [attacks/auto-S44780-product-gram-floor/README.md#01-product-floor]
referees: [attacks/auto-S44780-product-gram-floor/referees.md#02-referee-s45020]
superseded_by:
tags: [conditioning]
lean:
statement_sha: 68544a6f7d896c0c
---

## Statement

Let $V_1,\dots,V_N$ be finite-dimensional complex vector spaces. For $i=1,\dots,k$ and $j=1,\dots,N$ let $a_{ij}\in V_j$ be nonzero, and put $\phi_i=a_{i1}\otimes\cdots\otimes a_{iN}$. For $B\subseteq[N]$ put $a_i^B=\bigotimes_{j\in B}a_{ij}$, with $a_i^\emptyset=1\in\mathbb C$.

If $\phi_1,\dots,\phi_k$ are linearly independent, then there is a set $B\subseteq[N]$ with $|B|\le k-1$ such that $a_1^B,\dots,a_k^B$ are linearly independent. The bound $k-1$ cannot be lowered.

## Description

**Proof idea.**
- The rank $r(B)$ of the restricted list does not decrease when a factor is added: contract the new factor with a functional that vanishes on none of its letters.
- If no single factor raises $r(B)<k$, the kernel $R(B)$ is invariant under the diagonal matrices $\mathrm{diag}(w(a_{ij}))_i$ divided by a generic one, for every outside factor $j$. A rescaling of $R(B)$ then lies in the kernel of the full list, which contradicts independence.
- So a greedy choice reaches rank $k$ in at most $k-1$ steps from $r(\emptyset)=1$.

**Sharpness.** On $k-1$ qubits, take $|0\cdots0\rangle$ and the $k-1$ words with a single $1$.

**Why it matters.** [[S4561]] notes that only the coordinates on which a list of words stays *injective* matter, which suffices for alphabets of independent letters ([[S4564]]). Stabilizer letters are dependent: the six rays of a qubit span only $\mathbb C^2$. This lemma is the linear-independence version, and it keeps the count $k-1$. With Schur's inequality it gives the product case of [[S44780]] (S45021).

## Evidence

`attacks/auto-S44780-product-gram-floor/README.md#01-product-floor` (Lemma 1).

## History

- 2026-12-03 proved by agent D (claim PR #156, ids S45020-S45059).
- 2026-12-03 refereed: fresh-context referee, verdict Correct. It tested dependent letters ($|000\rangle,|111\rangle,|{+}{+}{+}\rangle$), repeated letters, and a four-word list that needs all three factors.
