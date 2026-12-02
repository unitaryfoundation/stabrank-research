---
id: S43460
aliases: [S43460]
kind: question
title: Q SPLIT - does every span of k stabilizer states have a well-conditioned superspace basis or a balanced split into two spans of ceil(k/2) stabilizer states at Friedrichs cosine c with 1/(1-c) <= 2^(C k^gamma), for some gamma < 1/2
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S42120-span-robustness
uses: [S0001, S40887]
related: [S43461, S39565, S42120, S40642, S2301, S4580]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, question, open]
lean:
statement_sha: e94140682418c719
---

## Statement

For subspaces $A,B$ of $(\mathbb C^2)^{\otimes n}$ let $c(A,B)=\|P_AP_B-P_{A\cap B}\|$, the cosine of their Friedrichs angle. Let $\tau_{\rm stab}$ be as in [[S40887]]. Are there $\gamma<\frac12$ and $C$ such that every subspace $V$ spanned by $k\ge2$ stabilizer states of $(\mathbb C^2)^{\otimes n}$ (any $n$) satisfies (a) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, or (b) $V\subseteq A+B$ for subspaces $A$ and $B$ that are each spanned by at most $\lceil k/2\rceil$ stabilizer states of $(\mathbb C^2)^{\otimes n}$ and satisfy $1/(1-c(A,B))\le2^{Ck^\gamma}$?

## Description

**Why it matters.** A positive answer gives [[S39565]], hence the goal [[S41800]] through [[S41811]]. The reduction is [[S43461]].

**What it weakens.**
- Case (a) alone for every $V$ would give [[S39565]] directly: $\xi\le\tau_{\rm stab}$ on $V$ ([[S40887]]).
- The best general bounds on $\tau_{\rm stab}$ are $2^{O(k^{2/3}\log k)}$, and $2^{O(\sqrt{k\log k\log n})}$ with $n$ ([[S40887]]).
- Case (b) asks only for one balanced split of $V$ at a non-tiny angle. The halves need not be well conditioned: the recursion of [[S43461]] treats them in turn. Coefficients, residual norms and Gram eigenvalues of the spanning lists never enter.

**What is known.** The known hard spans all satisfy the hypothesis with polynomial loss: the growth gadget of [[S41605]], the compressed chain of [[S40641]] and [[S42820]], and tensor powers of the seed of [[S42214]] (notes `attacks/auto-S42120-span-robustness/01-split.md#3-the-known-hard-spans-satisfy-split-with-polynomial-loss`). A partition of a list whose Gram matrix has least eigenvalue $\mu$ gives $1-c\ge\mu/k$. Partition splits fail on lists with a near-dependency that crosses the partition, so $A$ and $B$ must be chosen freely.

## Evidence

None yet: a question. Notes in `attacks/auto-S42120-span-robustness/`.

## History

- 2026-12-02 stated by agent B (round `attacks/auto-S42120-span-robustness`), as the hypothesis of the angle-splitting recursion for the span robustness of [[S40642]]. Searched before stating: the `conditioning`, `superspace` and `rank-extent` tags and the cards around [[S40642]], [[S40887]] and [[S39565]]; none uses Friedrichs angles or balanced splits.
