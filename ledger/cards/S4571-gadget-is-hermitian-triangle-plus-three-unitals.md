---
id: S4571
aliases: [S4571]
kind: theorem
title: Structure of the E(6) gadget - Hermitian forms on F_4^3, a triangle and three unitals, part of the norm-form group on F_64, symmetry group of order 54
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4532, S4492, S4471]
assumes: []
concludes: []
related: [S0137, S4570, S4572, S4573]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U08.md]
superseded_by:
tags: [round40, gadget, hermitian, unital, spread, bent, delta-0]
lean:
statement_sha: 198db5d18eb0be1a
---

## Statement

Let $q_j$ be as in S4532, $f_j=q_j+q_6$ for $j\ne6$. Put $a=a_1\omega+a_2\omega^2$, $b=b_1\omega+b_2\omega^2$, $c=c_1\omega^2+c_2\omega$ in $\mathbb F_4$, with $a_1=x_0+x_1$, $a_2=x_0+x_3+x_4$, $b_1=x_5$, $b_2=x_2+x_4$, $c_1=x_0$, $c_2=x_2$. Let $N(y)=y\bar y$, $\mathrm{Tr}(y)=y+\bar y$, $G(a,b,c)=a\bar b+\omega^2b\bar c+c\bar a$. Then:

1. $f_1=N(a)$, $f_2=N(b)$, $f_5=N(c)$, and $f_3,f_4,f_7$ equal $N(a)+N(b)+N(c)+\mathrm{Tr}(\lambda G)$ for $\lambda=\omega,\omega^2,1$.
2. $G(x)=0$ iff at most one of $a,b,c$ is nonzero. All six $f_j$ are Hermitian forms on $\mathbb F_4^3$, three of rank 1 and three of rank 3, and each point of $PG(2,4)$ lies on exactly two of the six zero sets.
3. Each $\mathrm{Tr}(\lambda G)$, $\lambda\ne0$, is bent, and $G:\mathbb F_2^6\to\mathbb F_2^2$ has fibres of sizes $10,18,18,18$. Restricting to $c=0$ gives the five forms of S4471.
4. The group of $g\in GL_6(2)$ permuting $\{f_j\}$ has order 54, kernel $\mathbb F_4^*$ on the six functions, image $S_3\times\mathbb Z_3$. It contains $g_9(a,b,c)=(c,a,\omega^2b)$ of order 9.
5. Identify $\mathbb F_2^6=\mathbb F_{64}$ with $g_9$ multiplication by $\zeta$ of order 9, scaled so the punctured axes are $\mu_9$. Then $f_3,f_4,f_7$ are $\mathrm{Tr}_{8/2}(\gamma x^9)$, $\gamma$ the roots of $y^3+y^2+1$, and with $P_i=\mathbb F_4\zeta^i+\mathbb F_4\zeta^{i+1}$,
$$8\delta_0=2+\sum_{i=0}^2(2\cdot\mathbf 1_{P_i}-1)+\sum_{\gamma^3+\gamma^2+1=0}(-1)^{\mathrm{Tr}_{8/2}(\gamma x^9)}.$$

## Description

The gadget is not sporadic in appearance only: it is a self-polar triangle together with three Hermitian curves in $PG(2,4)$, each side tangent to each curve. Three rank-3 forms come from the norm-form group of S4492 at $c=3$. Why weight 4: on three nonzero coordinates, $a/b$, $\omega^2b/c$, $c/a$ have product $\omega^2\ne1$, so they are not the three distinct elements of $\mathbb F_4^*$, so they do not sum to 0.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Theorem 2.1, Proposition 2.4, Theorem 2.5. Reproves S4532 by hand.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U08.md`): Correct. All six $f_j$ expanded in $a,b,c$ by hand; Gram determinants, fibres, monomial count 54 (independently $\mu_9\rtimes C_6$) and the field identity rechecked at points of each pattern. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
