---
id: S37820
aliases: [S37820]
kind: theorem
title: third layer at least n^(32/25 - o(1)) with explicit ranges (corrects S37701) - chi(W_m^(x3)) >= m^(32/25) 2^(-O(sqrt log m)), chi(D^n_3) >= n^(32/25) 2^(-O(sqrt log n)) for n >= 3, layer k exponent 4/3 - (1/3)(2/5)^(k-1), and chi(W_a x D^b_2) for a >= 8, b >= 2
status: refereed
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S0314, S3796, S37385, S37700]
assumes: []
concludes: []
related: [S37701, S0348, S0622, S33303, S35691, S37702, S37703]
proofs: [attacks/round57-layer-three/02-increment-law.md, attacks/round57-layer-three/05-referee-02a.md]
referees: [attacks/auto-S37820-referee-third-layer/referees.md#01-referee-s37820]
superseded_by:
tags: [W-state, product, Dicke, lower-bound, polynomial, third-layer, NORM-BASED]
lean:
statement_sha: b8ad0dcdf679c150
---

## Statement

Let $\gamma_k(m)=\chi(W_m^{\otimes k})$ and put $e_1=1$, $e_k=\frac25(2+e_{k-1})$, i.e. $e_k=\frac43-\frac13(\frac25)^{k-1}$. Then $\gamma_3(m)\ge m^{32/25}2^{-O(\sqrt{\log m})}$ for every $m\ge1$, and $\chi(D^n_3)\ge n^{32/25}2^{-O(\sqrt{\log n})}$ for every $n\ge3$, with absolute constants in $O(\cdot)$. For each fixed $k\ge1$: $\gamma_k(m)\ge m^{e_k}2^{-O_k(\sqrt{\log m})}$ for every $m\ge1$ and $\chi(D^n_k)\ge n^{e_k}2^{-O_k(\sqrt{\log n})}$ for every $n\ge k$. Also $\chi(W_a\otimes D^b_2)\ge(a^2b^{6/5})^{2/5}2^{-O(\sqrt{\log(ab)})}$ for all $a\ge8$ and $b\ge2$, with an absolute constant.

## Description

Same content and proof as S37701 (line 02 of round 57, Corollaries D1, D2), with the ranges made explicit. S37701 states the $W_a\otimes D^b_2$ clause for $a\ge8$ only; for $b\in\{0,1\}$, $D^b_2=0$ and the clause is false for every constant, so $b\ge2$ is added (S37700 assumes $\Psi\ne0$); the Dicke clauses get $n\ge3$, $n\ge k$ (where $D^n_k\ne0$).

Proof. S37700 with $\Psi=W_m\otimes W_m$, $g=\gamma(m,m)\in[m^{6/5}2^{-O(\sqrt{\log m})},\lceil m/2\rceil^2]$ (S37385): use the lower bound on $g$ in the main factor $(m^2g)^{2/5}$ and the upper bound $g\le\lceil m/2\rceil^2$ in the penalty $2^{-O(\sqrt{\log(mg)})}$, so $\log(mg)=O(\log m)$ (the bound itself is not monotone in $g$ for small $mg$), giving $m^{(2+6/5)\cdot2/5}=m^{32/25}$; small $m$ are absorbed in the constant (left side $\ge1$). Layer $k$: $k=1$ is [[S0030]]; for $k\ge2$ induction with $\Psi=W_m^{\otimes(k-1)}$ (upper bound $\lceil m/2\rceil^{k-1}$ in the penalty), $\log(mg)\le k\log m$, from $\chi(W_m)=\lceil m/2\rceil$ (S0030); $e_2=\frac65$ is S37385, $e_3=\frac{32}{25}$, $e_4=\frac{164}{125}$, limit $\frac43$. Transfer: the block projection S3796, $\prod_{l=1}^k\frac12(I-Z^{B_l})$ on $k$ blocks of size $m$, maps $D^{km}_k$ exactly to $W_m^{\otimes k}$ (odd weight on each of $k$ blocks with total weight $k$ means weight one on each) and stabilizer states to stabilizer states or $0$; then $\langle0|$ on one qubit (S0314), $m=\lfloor n/k\rfloor$. $W_a\otimes D^b_2$: S37700 with $\Psi=D^b_2\ne0$ ($b\ge2$), $\chi(D^b_2)\ge b^{6/5}2^{-O(\sqrt{\log b})}$ (S37385), $\chi(D^b_2)\le\binom b2$.

Raises the third-layer exponent from $\frac65$ (restriction, S0314 with S37385) to $\frac{32}{25}$. NORM-BASED through S37700 (Lemma Q, S36820, S2303(2)). Vacuous at computable sizes. The descent behind it certifies at most $m^{4/3+o(1)}$ at any layer (a remark on the method, see S37700), so it does not approach S0622.

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.2; referee check `attacks/round57-layer-three/05-referee-02a.md`, Section 1.5 (ranges, cut, recursion).

## History

- 2026-11-23 created in round 57 by referee A of line 02 (file 05) as the corrected form of S37701 (ranges $b\ge2$, $n\ge3$, $n\ge k$ made explicit; S3796 cited for the cut).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-12-02 referee (`attacks/auto-S37820-referee-third-layer/referees.md#01-referee-s37820`), fresh-context subagent, agent D (pull request 58): Correct (hypotheses of [[S37700]] in all three applications, exponent recursion and closed form by hand, the cut of [[S3796]] re-derived, slice monotonicity from $n$ to $\lfloor n/k\rfloor$, small cases absorbed, constants absolute at $k=3$). Minor: "increasing in $g$" is false for small $mg$ (the step uses the lower bound on $g$ in the main factor and the upper bound in the penalty; Description reworded); [[S37385]] states no range (absorbed); $k=1$ is [[S0030]] alone (Description reworded). Status set to refereed.
