---
id: S45624
aliases: [S45624]
kind: theorem
title: flat Barnes-Wall vectors carry the BWX exponent - BWX_flat (S45620) fails for every C < 1 + log2(12/5)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45620-flat-barnes-wall-vectors
uses: [S45622, S45103, S42214, S45101]
related: [S45620, S45100, S45621]
proofs: [attacks/auto-S45620-flat-barnes-wall-vectors/README.md#02-reduction]
referees: [attacks/auto-S45620-flat-barnes-wall-vectors/referees.md#06-referee-s45624]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: 606681ecfc9a83ad
---

## Statement

For every $A\ge1$ and every $C$ with $1\le C<1+\log_2(12/5)=2.2630\ldots$ there are $n\ge0$ and a flat vector $r\in L_n$, in the sense of [[S45620]], with $\xi(r)>A\|r\|^{2C}$. In particular $\xi(r)/\|r\|^4$ is unbounded over flat vectors.

## Description

**Proof** (`README.md#02-reduction`, Theorem 4). If BWX_flat held with $(A,C)$, then [[S45622]] would give BWX with $C'=\max(C,2)<1+\log_2(12/5)$. Then [[S45103]] would give $\mathcal S_{\rm opt}(k)\le A'9^{C'}(k/2)^{C'-1}$, against $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$ from [[S42214]]. The last sentence follows by taking $C=2.1$, since $\|r\|\ge1$.

So the lower bound on the exponent of BWX is already forced on flat vectors. The proof is not constructive: no explicit flat vector with $\xi(r)>\|r\|^4$ is known.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45620, run 56).
- 2026-12-03 refereed by a fresh-context referee (`06-referee-S45624.md`): Correct, no required fixes. Optional fix applied: [[S45101]] added to `uses` (for $\|r\|\ge1$). Status refereed.
