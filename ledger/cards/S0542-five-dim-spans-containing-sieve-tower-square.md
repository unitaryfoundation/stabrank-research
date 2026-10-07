---
id: S0542
aliases: [S0542]
kind: proposition
title: every 5-dimensional span containing the sieve tower square V2 x V2 has a_max <= 5, and <= 4 unless the new ray is i^lambda (-1)^q on odd x odd with lambda non-constant
status: proved
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0124, S0125, S0425, S0540, S0541]
assumes: []
concludes: []
related: [S0421, S0426, S0392]
proofs: [attacks/round28-amax/01-adversary.md#corollary-33]
referees: []
superseded_by:
tags: [exchange-depth, a-max, sieve-tower, round28]
lean:
statement_sha: 2dc191c928af4a91
---

## Statement

Let $V=V_2^{\otimes2}\subseteq\mathbb Q(i)^{2^8}$ be the sieve tower square ([[S0125]], $n_0=4$; $\dim V=4$, $a_{\max}(V)=4$), $O\subseteq\mathbb F_2^4$ the odd-weight flat, and $s\notin V$ a stabilizer state. Then $a_{\max}(V+\mathbb Q(i)s)\le5$. Moreover $a_{\max}(V+\mathbb Q(i)s)\le4$ unless $s=i^{\lambda}(-1)^{q}\mathbf 1_{O\times O}$ with $\lambda$ a non-constant affine $\{0,1\}$-valued function and $q$ quadratic on the $6$-flat $O\times O$.

## Description

The atoms of $V$ are the four cells of $(e_2(x),e_2(y))$ on $O\times O$ and the complement of $O\times O$; no stabilizer state outside $V$ is atom-constant (the atom-constant Clifford phases on $O\times O$ are $i^a(-1)^{be_2(x)+ce_2(y)}$, all in $V$; the only flat that is a union of atoms is $O\times O$), so $k_0(V,s)\le2$ by [[S0541]]. $k_0\ge1$ forces $\mathrm{supp}\,s$ to be a flat in the $\mathbb F_2$-span of $\mathbf 1_{T_1\times T_1},\mathbf 1_{T_1\times O},\mathbf 1_{O\times T_1},\mathbf 1_{O\times O}$ ($L_V\bmod\varpi$, basis of $L_V$ from [[S0124]]), i.e. $\mathrm{supp}\,s=O\times O$; $k_0=2$ forces the parity part $\lambda$ of $s$ to be constant on the cells, hence constant, and then $V+\mathbb Q(i)s$ is a real single-flat family of dimension $5$, $a_{\max}\le4$ by [[S0425]]. Otherwise $k_0\le1$ and [[S0540]] gives $\le5$. The remaining candidates ($63\cdot2^{21}$ states up to units) were sampled exactly ($3000$ samples, route file Computation 2.4(a')): every one gave $a_{\max}=4$; so no refutation of [[S0426]] at $M=5$ is known from the sieve tower square, but the case is not closed.

## Evidence

- Proof: `attacks/round28-amax/01-adversary.md`, Corollary 3.3; sampling in Computation 2.4(a'), `scripts/r28_01_adjoin.py 3000 1`, log `attacks/round28-amax/logs/r28_01_adjoin.log`.

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
