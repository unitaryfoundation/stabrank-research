---
id: S46501
aliases: [S46501]
kind: lemma
title: separated clusters - stabilizer lists in clusters of Lagrangian radius R whose centres are D apart with 2^(D/2) >= 2k 2^R have a frame of at most k 2^R stabilizer states with Gram floor 1/2, so fidelity >= 1/(2k 2^R) and extent <= 2k 2^R on the span
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43106-one-witness
uses: [S44620, S45420, S44860, S0040]
related: [S43106, S43110, S43742, S43021]
proofs: [attacks/auto-S43106-one-witness/README.md#01-agent-witness]
referees: [attacks/auto-S43106-one-witness/referees.md#03-referee-s46501]
superseded_by:
tags: [fidelity, extent, conditioning, NORM-BASED]
lean:
statement_sha: 92738b597d928bf6
---

## Statement

Let $s_1,\dots,s_k$ be $n$-qubit stabilizer states with Lagrangians $L_i$ (stabilizer groups modulo phases), and let $d(L,L')=n-\dim(L\cap L')$. Let $\{1,\dots,k\}=C_1\sqcup\dots\sqcup C_p$, with centre Lagrangians $\Lambda_1,\dots,\Lambda_p$ such that $d(\Lambda_a,L_i)\le R$ for $i\in C_a$, $d(\Lambda_a,\Lambda_b)\ge D$ for $a\ne b$, and $2^{D/2}\ge2k2^R$. Then $V=\mathrm{span}\{s_i\}$ lies in the span of at most $k2^R$ stabilizer states whose Gram matrix has least eigenvalue at least $\frac12$. Consequently every unit $v\in V$ has stabilizer fidelity $F(v)\ge\frac1{2k2^R}$ and extent $\xi(v)\le2k2^R$.

## Description

A one-scale corollary of known pieces. The frame is the one in [[S45420]](1): the supports of the $s_i$ in the eigenbasis of their centre, at most $2^R$ states per term. The Gram floor is the far-pair Gershgorin step of [[S44860]], with the overlap law of [[S44620]](1).

What it adds over those cards:
- separation is required of the centres only;
- the condition is $2^{D/2}\ge2k2^R$, with no dependence on the number $p$ of clusters (the route through [[S44860]] needs $2^D\ge4p^2K^2$).

When $R\le2\log_2k+O(1)$ and the decomposition is minimal, FID_3 ([[S43106]]) and EXT_3 ([[S43110]]) hold on this class. Iterating over several scales gives only quasi-polynomial bounds, the stall recorded on [[S43742]].

**Proof** (`README.md#01-agent-witness`, Theorem SC; NORM-BASED).
- The frame $T$ has at most $k2^R$ states, is orthonormal inside each block, and has cross overlaps at most $2^{-D/2}$.
- Gershgorin gives $\lambda_{\min}\ge1-k2^R2^{-D/2}\ge\frac12$.
- Then $F\ge\lambda_{\min}/|T|$, and $\xi\le|T|\,\|a\|_2^2\le2|T|$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43106, run 92, PR 193, ids S46500-S46539).
- 2026-12-07 refereed by a fresh-context referee (`03-referee-S46501.md`): Correct. The referee found it is a short corollary of [[S45420]] and [[S44860]], so it is carded as a lemma that cites them. Fixes applied:
  - read the FID_3/EXT_3 consequence with $k=\chi(v)$;
  - add [[S44620]] and [[S45420]] to `uses`;
  - optional: the centre need not belong to its cluster, as the Statement already allows.

  Status refereed.
