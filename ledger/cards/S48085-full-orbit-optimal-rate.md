---
id: S48085
aliases: [S48085]
kind: theorem
title: "The full Pauli orbit attains the best asymptotic ratio even against the true worst stabilizer price"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S41561, S43147, S46740, S48082, S48084]
assumes: []
concludes: []
related: [S43105, S43146, S46743]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor]
statement_sha: c87f567069528525
---

## Statement

For $n\ge1$, every finite nonempty multiset $S$ of projective $n$-qubit Pauli labels with separate occurrence indices, and every $\phi$, put $t=d_\phi(B,C)$, $\gamma=\log_2\phi(L_T)-1-t$ and $K_S=\max_{s\text{ stabilizer}}\phi(\Lambda_Ss)$. Then
$$\phi(\Lambda_S(T^{\otimes n}))/K_S\le(2n+1)2^{n\gamma+1-t}.$$
For distinct labels the factor $2n+1$ can be removed. For the full set the ratio equals $2^{n\gamma}$. Thus the optimal asymptotic exponent of this ratio is $\sup_\phi\gamma$.

## Description

Combine [[S48082]] and [[S48084]] for a set of at least $2^n$ labels. For smaller sets use the number of labels as a rank bound. For a multiset, sort by decreasing multiplicity and group the positions from $2^j$ to $2^{j+1}-1$. Compare each numerator to the first $2^j$ positions in the denominator. The common multiplicity cancels. Even multiplicities growing faster than exponentially are allowed.

## Evidence

See the proof in Section 3. The comparison holds pointwise before taking a supremum.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
