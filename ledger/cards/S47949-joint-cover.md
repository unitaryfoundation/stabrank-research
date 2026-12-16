---
id: S47949
aliases: [S47949]
kind: lemma
title: "A common outer fold can charge word-dependent choices by relative entropy"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47939, S47940]
assumes: []
concludes: []
related: [S47945]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/AVERAGE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_average.py, attacks/auto-S47922-two-sided/average.json]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based]
statement_sha: 3e22484682b07008
---

## Statement

In the outer cover of [[S47936]] with relative width $\alpha>0$, let $i$ specify a pair of lists of blocks to send directly and a profile for the remaining blocks. Let $Q$ be a word-independent prior on these choices with nonzero masses at least $2^{-O(m)}$. Suppose the number of words is at most exponential in $m$ and their possible positive charges $C_i$ take only polynomially many values per word. For any word-dependent distribution $K$ on valid choices of positive prior mass, one can use the charge
$$
  2^{\mathbb E_K \log_2 C_i+\alpha D_2(K\Vert Q)}
$$
for that word up to a common polynomial factor, where $D_2$ denotes relative entropy in bits. Here a choice must work on every group assigned to it with factor $C_i$, before the final fold over choices.

## Description

The lists can be chosen together. A right block may use information about all zero left blocks even when the prior sees only the ones sent directly.

## Evidence

AVERAGE.md, Section 1. Bin masses in powers of two, take a common cover in each bin and apply the fold inequality. Jensen bounds the resulting price.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
