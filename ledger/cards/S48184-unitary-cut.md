---
id: S48184
aliases: [S48184]
kind: lemma
title: "A rank inequality for two complementary cuts of a bipartite unitary"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48102, S48172]
proofs: [attacks/auto-S46744-shared-label/UNITARY.md, attacks/auto-S46744-shared-label/verify_unitary.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 29a6e663040850de
---

## Statement

Let $W:B\otimes C\to Y\otimes X$ be unitary in dimensions $bc=ld$. Let $r$ be its rank with row labels $(Y,B)$ and column labels $(X,C)$. In normalized Hilbert-Schmidt norm conjugate a traceless orthonormal basis at $B$ tensored with $I_C$ by $W$. Write $v$ for the total squared mass acting nontrivially on $X$ and $u$ for the part acting trivially on $Y$. Then $br/l-1\ge (2/b^2)(v+blu/r)$.

## Description

A rank factorization of the first cut makes the difference a sum of two squared norms. One is a commutator and the other removes the identity parts in two registers.

## Evidence

UNITARY.md, Sections 1-3. The verifier tests the rank inequality from both Gram matrices.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
