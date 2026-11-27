---
id: S33590
aliases: [S33590]
kind: proposition
title: product rank of W_a (x) W_b - symmetric, monotone, subadditive; the product slope lambda_0(a) exists; Q18 at j = 0 iff lambda_0(a) >= c a; Schmidt rank <= 2^j costs at most a factor 2^j
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0301, S0030, S0317, S0319, S0373, S32941, S33372]
related: [S33375, S0339, S0350]
proofs: [attacks/round52-first-rungs/32-two-sided-products.md]
referees: [attacks/round52-first-rungs/37-referee-32.md]
superseded_by:
tags: [W-state, lower-bound, product-class, Schmidt-rank]
lean:
statement_sha: c617c363b9d16481
---

## Statement

For $j\ge0$ let $P_j(a,b)$ be the least number of terms of a decomposition of $W_a\otimes W_b$ into stabilizer states whose reduced states on the $a$ qubits of $W_a$ have rank at most $2^j$. Then (1) $P_j(a,b)=P_j(b,a)$, $P_j$ is nondecreasing and subadditive in each argument, and $\chi(W_a\otimes W_b)\le P_j(a,b)\le P_0(a,b)\le2^jP_j(a,b)$; (2) $\lambda_0(a)=\lim_{b\to\infty}P_0(a,b)/b=\inf_bP_0(a,b)/b$ exists, and for $c>0$ one has $P_0(a,b)\ge c\,ab$ for all $a,b$ iff $\lambda_0(a)\ge c\,a$ for all $a$; (3) $\lambda_0(1)=\lambda_0(2)=\frac12$, $\frac7{11}\le\lambda_0(3)\le\frac56$, and for $a\ge3$, $\max(\frac7{11},\frac3{4+9/(2a)})\le\lambda_0(a)\le\frac12\lceil a/2\rceil$; (4) $P_0(3k,3l)\le2kl+P_0(k,l)$, so $P_0(3^i,3^i)\le\frac{9^i+3}4$.

## Description

Line 32, Lemma 1. Restriction of a qubit to $|0\rangle$ and the odd projectors act on one side, keep stabilizer states and do not raise Schmidt rank; $W_{b+b'}=W_b\otimes|0\rangle+|0\rangle\otimes W_{b'}$ gives subadditivity; Fekete gives the slope. The factor $2^j$: a stabilizer state of Schmidt rank $2^j$ is $\sum_i\lambda_i\otimes(\langle\lambda_i|\otimes\mathbb 1)s$ over a stabilizer basis of its $L$-range, a sum of $2^j$ products of stabilizer states. So Q18 ([[S33375]]) is one question, linear growth of the product slope, and the Schmidt-rank classes follow from products with $c_j=2^{-j}c_0$. The lower bounds in (3) are [[S32941]] and [[S33372]] with monotonicity in $a$; the upper bounds are the pair product and the block recursion of [[S0319]], whose terms are all products.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 1.1 (Lemma 1) and Section 1.5.

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/37-referee-32.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
