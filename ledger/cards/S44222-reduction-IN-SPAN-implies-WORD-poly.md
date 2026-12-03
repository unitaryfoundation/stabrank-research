---
id: S44222
aliases: [S44222]
kind: theorem
title: reduction - a positive answer to IN-SPAN (S43822) gives WORD_poly (S44221) with the same exponent and A=1
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-closed-tensor-lists
uses: [S44220]
assumes: [S43822]
concludes: [S44221]
related: [S43823]
proofs: [attacks/auto-S43822-closed-tensor-lists/README.md#01-tensor-closure]
referees: [attacks/auto-S43822-closed-tensor-lists/referees.md#04-referee-s44222]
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
- Its span $V$ is spanned by $k=|W|$ stabilizer states, so IN-SPAN gives a basis of $V$ made of $k$ unit stabilizer states lying in $V$ with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$.
  - By closedness each basis element is $\theta\,w_u$ for some $u\in W$ and $|\theta|=1$.
  - The elements are linearly independent, so the indices are distinct, and there are $k$ of them. So the basis is the word list permuted and rephased.
  - Its Gram matrix is $P^*D^*K_WDP$ with $P$ a permutation and $D$ a diagonal unitary, which has the same eigenvalues as $K_W$.
- So $\lambda_{\min}(K_W)\ge A^{-1}|W|^{-C}$. Tensor powers of word lists are word lists ($K_{W^r}=K_W^{\otimes r}$ for $W^r\subseteq\{0,1\}^{mr}$), so applying this to $W^r$ and letting $r\to\infty$ removes $A$, exactly as in [[S44220]](3).

**Use.** WORD_poly is a concrete test of IN-SPAN: a matrix question about one explicit kernel on the cube, with no stabilizer enumeration needed.
- A super-polynomially ill-conditioned set $W$ refutes [[S43822]].
- A proof of WORD_poly settles IN-SPAN on product-word lists over the closed pair.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 133); awaiting a referee.
- 2026-12-03 fresh-context referee `04-referee-S44222.md`: Correct with minor fixes. It confirmed independence, closedness and the Gram matrix of word lists, the in-span basis argument, and the removal of $A$ inside the word family, with no problem at $k=1$ or in $m$.
  - Fixes applied in the Description: the in-span basis argument is now written out instead of cited to a proof step of [[S44220]], and the remark that tensor powers of word lists are word lists is added.
  - Status set to refereed.
