---
id: S37660
aliases: [S37660]
kind: theorem
title: MW(theta) with theta > 4/5 implies S0622 at k = 3, given the proved second layer n^(6/5)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0004, S33285, S37385]
assumes: [S37910]
concludes: [S0622]
related: [S33304, S33305, S33306, S33307, S37663, S37666, S33303]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: [attacks/round57-layer-three/08-referee-01.md]
superseded_by:
tags: [Dicke, third-layer, product, reduction, super-quadratic]
lean:
statement_sha: 418cf0ef62b76987
---

## Statement

If [[S33303]] holds with some $\theta>\frac45$ and constant $c>0$, then $\chi(D^n_3)\ge n^{\theta+6/5}\,2^{-O(\sqrt{\log n})}$ for all $n\ge4$. Hence [[S0622]] holds at $k=3$ with exponent $2+\epsilon$ for every $\epsilon<\theta-\frac45$.

## Description

Reduction card. Split $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ ([[S33285]](1)) at $a=\lfloor n/2\rfloor\le\lceil n/2\rceil$, then MW$(\theta)$, then the proved second layer $\chi(D^b_2)\ge b^{6/5}2^{-O(\sqrt{\log b})}$ ([[S37385]]). The threshold $\frac45$ is exactly $2-\frac65$. Compared with [[S33305]] (which needs S0338, a quadratic second layer) and [[S33307]] (which needs $\theta=1$), this uses only what is proved now. The same deduction works for the $W$-product form $\chi(W_a\otimes W_b\otimes W_c)\ge c\,a^\theta\gamma(b,c)$ via $\chi(D^{3m}_3)\ge\gamma_3(m)$ (see [[S37663]]). Caveat ([[S37664]](b)): MW$(\theta)$ at $\Phi=W_b$ in place of $D^b_2$ is a second layer of exponent $1+\theta$.

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 1.4 (Reduction R).

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 hypothesis corrected to S37910 (MW with theta > 4/5) per the round-57 referee; S33303 kept in related.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
