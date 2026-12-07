---
id: S46821
aliases: [S46821]
kind: theorem
title: far sums - with mu_k the least stabilizer fidelity of vectors of stabilizer rank at most k (over all n), 1/mu_(k+l) >= 1/mu_k + 1/mu_l; in particular the rank-three floor is at most 3/11, with explicit rank-3 vectors of fidelity below 0.3357 on 13 qubits and below 0.3163 on 14 qubits
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43021-rank-three-fidelity
uses: [S43190, S0040, S0001]
related: [S43021, S43191, S46502, S46822, S2305]
proofs: [attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples]
referees: [attacks/auto-S43021-rank-three-fidelity/referees.md#03-referee-s46821]
superseded_by:
tags: [fidelity, adversary, NORM-BASED]
lean:
statement_sha: 259df211380d2ec0
---

## Statement

Let $F(f)=\max_\phi|\langle\phi|f\rangle|^2/\|f\|^2$, the maximum over stabilizer states $\phi$, and $\mu_k=\inf\{F(f):n\ge1,\ 0\ne f\in(\mathbb C^2)^{\otimes n},\ \chi(f)\le k\}$, with $\chi$ the stabilizer rank of [[S0001]].
1. For unit vectors $g,h$ on $n$ qubits, $0<q<1$, $D\ge1$ and $f_D=\sqrt{1-q}\,g\otimes|0^D\rangle+\sqrt q\,h\otimes|{+}^D\rangle$: $\chi(f_D)\le\chi(g)+\chi(h)$, $\|f_D\|^2\ge1-2^{-D/2}$, and every stabilizer state $\phi$ has $|\langle\phi|f_D\rangle|\le\max\big(\sqrt{(1-q)F(g)},\sqrt{qF(h)}\big)+2^{-D/2}$.
2. $1/\mu_{k+l}\ge1/\mu_k+1/\mu_l$ for all $k,l\ge1$.
3. $\mu_3\le3/11$. Explicitly, with $w=|0^4\rangle-|{+}^4\rangle$, the rank-3 vector $\sqrt{8/11}\,(w/\|w\|)\otimes|0^D\rangle+\sqrt{3/11}\,|0^4\rangle\otimes|{+}^D\rangle$ has $F<0.3357$ for $D=9$ (13 qubits) and $F<0.3163$ for $D=10$ (14 qubits).

## Description

All $\mu_k$ are positive (the rank-fidelity bound of [[S2305]]), so every term in part 2 is finite. An adversary for [[S43021]] at small rank. The exact search recorded on S43021 found a least aligned fidelity of about $0.349$ at rank three on 5 qubits. The far-sum family goes below that only from 13 qubits, so the search could not see it. The bound $3/11$ is the parallel sum of the rank-2 floor $3/8$ ([[S43190]]) and $1$. In the limit the three terms themselves are optimal witnesses, and the lower bound of [[S46822]] shows the family tends to exactly $3/11$. As a degree bound it gives only $\log_2(11/3)/\log_23=1.18$, below the product bound $\log_2(8/3)$ of [[S43191]]: far sums make $1/\mu_k$ grow at least linearly, products geometrically.

**Proof** (`01-agent-triples.md`, Lemma I and Proposition U).
- Contracting a stabilizer state with $\langle0^D|$ or $\langle{+}^D|$ on $D$ qubits gives $0$ or $2^{-e/2}$ times a stabilizer state.
- When both are nonzero, $e_0+e_+\ge D$: the $Z$-part and the $X$-part of the stabilizer group on those qubits span an isotropic subspace.
- Convexity in $e_0$ then bounds the overlap. Part 2 takes $q=F(g)/(F(g)+F(h))$ and lets $D\to\infty$, using padding invariance ([[S0040]], Lemma 1.3 of the proof file of [[S43190]]).

## Evidence

Proof file above, with the numerical values of part 3 written out.

## History

- 2026-12-07 proved by agent B (claim S43021, run 98b, PR 201, ids S46820-S46859); awaiting a referee.
- 2026-12-07 fresh-context referee `03-referee-S46821`: Correct. It checked Lemma I, the overlap bound (including the convexity step and the case of a vanishing partial overlap), the norm bound and the recursion. It recomputed $0.335674$ at $D=9$ and $0.316225$ at $D=10$, and confirmed $F(w/\|w\|)=3/8$ and rank at most 3. Required fixes: the statement matches the checked text, with no claim of $\mu_3=3/11$ (confirmed); positivity of $\mu_k$ (added to the Description, from [[S2305]]). Novelty: elementary construction, no known prior statement. Status refereed.
