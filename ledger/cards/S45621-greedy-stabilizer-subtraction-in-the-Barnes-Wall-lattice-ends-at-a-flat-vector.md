---
id: S45621
aliases: [S45621]
kind: theorem
title: greedy stabilizer subtraction in the Barnes-Wall lattice - every b in L_n is at most ||b||^2 lattice stabilizer states plus a flat remainder, so sqrt xi(b) <= ||b||^2 + sqrt xi(r); flat r has ||r||^2 < 2^(n+1) and ||r||^4/2 < xi(r) <= 2^n ||r||^2
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45620-flat-barnes-wall-vectors
uses: [S45101, S2301]
related: [S45620, S45100]
proofs: [attacks/auto-S45620-flat-barnes-wall-vectors/README.md#01-greedy]
referees: [attacks/auto-S45620-flat-barnes-wall-vectors/referees.md#03-referee-s45621]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: cfe979ab8ac50b75
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Call a nonzero $r\in L_n$ *flat* if $|\langle s,r\rangle|<\sqrt2$ for every unit stabilizer state $s$ on $n$ qubits. Let $n\ge0$ and $b\in L_n$.

1. There are $m\ge0$, vectors $t_1,\dots,t_m\in L_n$, each a unit stabilizer state times a unimodular scalar, and $r\in L_n$ such that $b=t_1+\dots+t_m+r$, $m\le\|b\|^2-\|r\|^2$, and $r$ is $0$ or flat.
2. Hence $\sqrt{\xi(b)}\le\|b\|^2+\sqrt{\xi(r)}$.
3. Every flat $r\in L_n$ has $\|r\|^2<2^{n+1}$ and $\|r\|^4/2<\xi(r)\le2^n\|r\|^2$. In particular, for $K>0$, a flat $r$ with $\|r\|^2\ge2^{n/K}$ has $\xi(r)\le\|r\|^{2(K+1)}$.

## Description

**Proof** (`README.md#01-greedy`). While the remainder has an overlap $z$ of modulus at least $\sqrt2$ with a unit stabilizer state $s$, take the phase $\omega s\in L_n$ ([[S45101]](3)) and a unit $\lambda$ of $\mathbb Z[i]$ with $\mathrm{Re}(\bar\lambda z)\ge|z|/\sqrt2\ge1$, and subtract $\lambda\omega s$. This lowers the squared norm by at least $1$. Part (3) uses the computational basis, Cauchy–Schwarz, and $\Lambda_S(r)\ge\|r\|^2/\max_s|\langle s,r\rangle|$.

So the hard vectors for BWX ([[S45100]]) are the flat ones: see [[S45620]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45620, run 56).
- 2026-12-03 refereed by a fresh-context referee (`03-referee-S45621.md`): Correct, no required fixes. Optional fixes applied in the proof file: the $\mathbb Z[i]$-module property is read off the definition of $L_n$, and the case $n=0$ is spelled out. Status refereed.
