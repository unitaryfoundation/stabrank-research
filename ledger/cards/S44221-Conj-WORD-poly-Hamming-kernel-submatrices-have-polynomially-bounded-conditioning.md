---
id: S44221
aliases: [S44221]
kind: conjecture
title: Conj WORD_poly - principal submatrices of the Hamming kernel (2^(-3/2))^d on N points of a cube have least eigenvalue at least A^(-1) N^(-C)
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-closed-tensor-lists
uses: [S44220]
related: [S43822, S43742, S44660]
proofs: []
referees: []
superseded_by: S44660
tags: [conditioning, conjecture, open]
lean:
statement_sha: f2b2973df58ab785
---

## Statement

Let $\mu=2^{-3/2}$. There are constants $A\ge1$ and $C\ge0$ such that for every $m\ge1$ and every nonempty $W\subseteq\{0,1\}^m$, the matrix $K_W=(\mu^{d(u,v)})_{u,v\in W}$, with $d$ the Hamming distance, has $\lambda_{\min}(K_W)\ge A^{-1}|W|^{-C}$.

## Description

**Why it matters.**
- By [[S44220]](4), $K_W$ is the Gram matrix of a linearly independent closed list of stabilizer states: product words over the closed pair $(|0^3\rangle,|{+}^3\rangle)$.
- So WORD_poly is the special case of IN-SPAN [[S43822]] on these lists (reduction S44222).
- A family of word lists with super-polynomially small $\lambda_{\min}$ would refute [[S43822]]. It would also refute HF [[S43742]] at the level of product lists.

**What is known.**
- $C\ge1$ is necessary, from stars ([[S44220]](4)).
- The sharp form $\lambda_{\min}\ge(1-\mu)^{\log_2|W|}$, attained by subcubes, is false: stars violate it from $|W|=152$.
- Tree-shaped sets (each edge flips a fresh coordinate) have $\lambda_{\min}$ of order at least $1/\Delta$, with $\Delta$ the largest degree.
- Hamming balls and annealed sets give exponents below $1$.
- Notes: `attacks/auto-S43822-closed-tensor-lists/README.md`.

**A possible route.** Write $b=\mu a+\nu a^\perp$. Then $c^*K_Wc=\sum_S\nu^{2|S|}|\sum_{u\in W,u\supseteq S}\mu^{|u|-|S|}c_u|^2$, so $\lambda_{\min}(K_W)\ge\nu^{2\max_u|u|}\sigma_{\min}(L)^2$, where $L$ is the unitriangular matrix $(\mu^{|u|-|S|}[S\subseteq u])_{S,u\in W}$ in any translated frame. This bound is sharp in order on stars and balls but loses on long chains.

## History

- 2026-12-03 stated by agent B (claim S43822, PR 133), as the product-word case of [[S43822]].
- 2026-12-03 answered: yes, with $A=C=1$, which is optimal, by [[S44660]](2) (agent E, claim S44221, pull request 145). The proof is an induction on $m$ that splits the letter Gram matrix into $(1-\mu)I$ plus a rank-one part; the step holds because $\mu\le\frac12$. S44660 is refereed (`attacks/auto-S44221-word-lists/referees.md#02-referee-s44660`). The builder does not let a conjecture be proved, so, as for [[S41810]], this card is closed as `deprecated` with `superseded_by: S44660`: it is answered, not withdrawn.
