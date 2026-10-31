---
id: S1664
aliases: [S1664]
kind: lemma
title: Young-symmetric stabilizer states are 4-periodic in each block weight; their span lies in S_Y of dimension sigma(Y); local/global dichotomy
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0041, S0373, S1663]
related: [S0343, S1666, S1668, S1665]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md, attacks/round36-referee/referee-N86.md]
superseded_by:
tags: [symmetry, structure, Dicke]
statement_sha: 7bc791378466737d
---

## Statement

(a) Every $\mathrm{Sym}(m)$-invariant stabilizer state on $m\ge3$ qubits is $F(|x|)$ with $F\in V_m$, supported on one of $\{0\},\{\mathbf 1\},\{0,\mathbf 1\},E,O,\mathbb F_2^m$. (b) For every Young subgroup $Y$, every $Y$-invariant stabilizer state lies in $\mathcal S_Y$, so every stabilizer-spanned space of $Y$-invariant functions has dimension $\le\sigma(Y)$. (c) If $s$ is $\Omega$-symmetric, $|\Omega|=m\ge3$, $|\Delta|=c$, then either every nonempty slice $s(a,\cdot)$ has support of size $\ge2^{m-1}$ (global, $\dim\mathrm{supp}\,s\ge m-1$) or every nonempty slice lies in $\{0^\Omega,1^\Omega\}$ (local, $\dim\mathrm{supp}\,s\le c+1$). If $m>k$, a local piece meets $\Lambda_k$ in at most $\binom ck$ points (all with $x_\Omega=0$) and a global piece is constant on every cell $\{x_\Delta=a\}\cap\Lambda_k$.

## Description

(a) Invariant subspaces of $\mathbb F_2^m$ are $0,\langle\mathbf 1\rangle,E,\mathbb F_2^m$, which gives the six supports. Full support: the representation $\lambda i^{\sum c_jx_j}(-1)^{\sum_{j<l}d_{jl}x_jx_l}$ is unique, invariance makes it $\lambda i^{c|x|}(-1)^{d\binom{|x|}2}$, of period $4$. Support $E$: pull back along the affine bijection $y\mapsto(y,|y|\bmod2)$ to a full-support $\mathrm{Sym}(m-1)$-invariant state $G(|y|)$; $F(2j)=G(2j)=G(2j-1)$ forces $i^c=(-1)^d$ and $F(2j)=\lambda(-1)^{j(c+d)}$. $O$ likewise; points and GHZ vanish on the interior. This proves round 15's Corollary 2 for all $m\ge3$ (round 15 had a sketch and brute force for $m\le8$). (b) Fixing all coordinates outside one block gives $0$ or a $\mathrm{Sym}(B_j)$-invariant stabilizer state ([[S0373]](1)), so every coordinate line of the weight function lies in $V_{|B_j|}$; functions with this property for every direction form $\bigotimes_jV_{|B_j|}$. (c) The nonempty slices of a flat over a coordinate projection are translates of one subspace; the six support sizes are $1,1,2,2^{m-1},2^{m-1},2^m$.

## Evidence

Route file Lemmas 2.1, 2.2, 2.4. Brute-force check of (a) at $m=6,7$ in [[S1661]](a).

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed Correct by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 3): (a) re-derived for every $m\ge3$ (supports, full-support form, the $E$ and $O$ pull-backs giving $(c,d)\in\{(0,0),(2,1)\}$ resp. $c=0$; count $18$ = round 15 Prop 1; interior 4-periodicity = round 15 Cor 2, "symmetric rays see $|x|$ mod 4"), brute force re-run at $m=6,7$; (b) the tensor-intersection step and (c) the slice-size dichotomy checked. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N86.md`): Minor. Route Lemma 2.2 assumes $m\ge5$, the card seals $m\ge3$; the same proof works, since Lemma 2.1 holds at $m\ge3$ and $2^{m-1}>2$. Also the coset case of $\langle\mathbf 1\rangle$ is skipped; repaired in Notes. |
