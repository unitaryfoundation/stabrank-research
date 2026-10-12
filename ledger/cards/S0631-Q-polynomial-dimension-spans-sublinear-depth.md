---
id: S0631
aliases: [S0631]
kind: question
title: Q - do stabilizer spans on n qubits of dimension <= n^(2+eps) have a_max <= n^(1-delta) for some delta, eps > 0?
status: deprecated
priority: high
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100]
assumes: []
concludes: []
related: [S0630, S0632, S0634, S0392, S0426, S0562, S0667]
proofs: []
referees: []
superseded_by: S0667
tags: [exact, 2-adic, exchange, lattice, qubits]
statement_sha: 9b3b69c653b352d7
---

## Statement

Are there $\delta>0$ and $\epsilon>0$ such that for all large $n$, every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ with $\dim V\le(4n)^{2+\epsilon}$ has $a_{\max}(V)\le n^{1-\delta}$ ([[S0100]])?

## Description

The qubit form of what the universal exchange route needs: a positive answer gives the goal by [[S0632]]. It is weaker than any law $A(M)\le CM^\theta$ with $\theta<\frac12$ (put $M\le(4n)^{2+\epsilon}$) and allows depth growing with $n$ at rate $n^{1-\delta}$. A bound linear in $n$ is useless ([[S0634]], remarks), and a bound in $n$ alone without the dimension restriction is false for $a_{\max}$: sieve towers $V_2^{\otimes m}$ ($a_{\max}=2m$ on $5m$ qubits, [[S0125]]) and $V_4^{\otimes m}$ ($4m$ on $4m$ qubits, [[S0546]]) have linear depth, but exponential dimension. Every known polynomial-dimension example has depth $O(\log n)$; sign chains ([[S0562]], depth $6$ at $M=12$ on $7$ qubits) are the test case. Weaker sufficient variant: only spans rank-attaining for a $0/1$ vector $t$, with $e^{\min}(V,t)$ in place of $a_{\max}(V)$, and only $t=\mathbf 1_{\Lambda_k}$ for one $k>2/\delta$.

Referee note (route 09, `attacks/round29-depth/09-referee-01.md` §8): the $V_4^{\otimes m}$ value $4m$ is [[S0546]] (rigidity of $V_4$) with [[S0124]] (additivity for a rigid, hence Pauli-pair-free, factor) and [[S0123]]; frontmatter of this question checked (kind question, status stated, no proofs).

## Evidence

`attacks/round29-depth/01-general-k.md` §5 (Corollary 5.4) and §7.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 answered **no** the same day by round 29 route 03 (referee route 12): two-strand sign chains have dimension $4L+2$ on $n=L+3+\lceil\log_2(L+1)\rceil$ qubits and $a_{\max}=2L+2\ge2n-2\lceil\log_2n\rceil-4$ ([[S0663]], [[S0667]]), far above $n^{1-\delta}$ at polynomial (even linear) dimension. Deprecated, superseded by [[S0667]]. The reduction [[S0632]] stands with a false hypothesis; the surviving forms are the layer-specific [[S0624]] and the enlargement laws [[S0745]], [[S0746]].
