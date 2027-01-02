---
id: S47953
aliases: [S47953]
kind: lemma
title: "Counting the information revealed at successive rectangles"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936]
assumes: []
concludes: []
related: [S47949]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 896e33f406927f80
---

## Statement

Use the nested rectangles of [[S47936]] and natural logs. Suppose each zero block may be supplied directly at a step of its choice, with saving $ng_i$ at step $i$ for a block of length $n$. For a fixed class of words and any conditional law of valid labels given the word, its log charge before transport is at most the supremum over word distributions of
$$
 H(W)+\mathbb E |W|\ln q-\mathbb E\sum_{\rm selected} n g_i
   +\sum_{j=1}^L(\alpha_j-\alpha_{j-1})I(W;Y_j).
$$
Here $\alpha_0=0$, the other $\alpha_j$ are the relative increases of semiperimeter from the first rectangle, and $Y_j$ lists the selected blocks and step labels at levels $j$ and above.

## Description

Fix a word type in a tensor power. At each level extend the existing list by sampling from a conditional type. The log number of extensions needed per copy is bounded by the additional mutual information at that level. Fold back through the rectangles.

## Evidence

ENTROPY.md, Sections 1–2. The type argument takes tensor powers of a fixed code before varying the block count.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
