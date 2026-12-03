---
id: S44222
aliases: [S44222]
kind: theorem
title: reduction - a positive answer to IN-SPAN (S43822) gives WORD_poly (S44221) with the same exponent and A=1
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-closed-tensor-lists
uses: [S44220]
assumes: [S43822]
concludes: [S44221]
related: [S43823]
proofs: [attacks/auto-S43822-closed-tensor-lists/01-tensor-closure.md]
referees: []
superseded_by:
tags: [conditioning, reduction]
lean:
statement_sha: 0551cad89381c41d
---

## Statement

If [[S43822]] has a positive answer with constants $(A,C)$, then [[S44221]] holds with constants $(1,C)$: for every $m$ and nonempty $W\subseteq\{0,1\}^m$, $\lambda_{\min}\big((2^{-3d(u,v)/2})_{u,v\in W}\big)\ge|W|^{-C}$.

## Description

**Proof.**
- By [[S44220]](4), the word list of $W$ is a linearly independent closed list of $|W|$ stabilizer states with Gram matrix $K_W$.
- Its span is spanned by $|W|$ stabilizer states. On an independent closed list, the only basis of the span made of unit stabilizer states lying in it is the list itself, up to phases ([[S44220]](5)).
- So IN-SPAN gives $\lambda_{\min}(K_W)\ge A^{-1}|W|^{-C}$, and [[S44220]](3) removes $A$.

**Use.** WORD_poly is a concrete test of IN-SPAN: a matrix question about one explicit kernel on the cube, with no stabilizer enumeration needed.
- A super-polynomially ill-conditioned set $W$ refutes [[S43822]].
- A proof of WORD_poly settles IN-SPAN on product-word lists over the closed pair.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 133); awaiting a referee.
