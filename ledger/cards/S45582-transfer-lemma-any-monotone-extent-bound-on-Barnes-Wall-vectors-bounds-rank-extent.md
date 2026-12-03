---
id: S45582
aliases: [S45582]
kind: theorem
title: transfer lemma - if xi(b) <= Phi(n, ||b||^2) on every Barnes-Wall lattice L_n with Phi nondecreasing in the norm, then S_opt(k) <= 4k Phi(m(k), 9k/2) with m(k) = floor(2(k-1) log2(2k))
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S2301, S45101, S41162, S45103]
related: [S45100, S45580, S45581, S42120, S39565]
proofs: [attacks/auto-S45580-bwx-quasi-polynomial/README.md#01-transfer]
referees: [attacks/auto-S45580-bwx-quasi-polynomial/referees.md#03-referee-s45582]
superseded_by:
tags: [rank-extent, lattice, extent]
lean:
statement_sha: d50016a952b21c3b
---

## Statement

Let $L_n$ be the lattice of [[S45101]], $\xi$ the stabilizer extent of [[S2301]], and $\mathcal S_{\rm opt}(k)$, $\mathcal S_{\rm opt}(k,m)$ as in [[S41162]]. Let $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ be nondecreasing in its second argument, and suppose $\xi(b)\le\Phi(n,\|b\|^2)$ for every $n\ge1$ and every nonzero $b\in L_n$. Then $\mathcal S_{\rm opt}(k,n)\le2\,\Phi(n,9k/2)$ for all $k,n\ge1$, and $\mathcal S_{\rm opt}(k)\le4k\,\Phi\big(\lfloor2(k-1)\log_2(2k)\rfloor,\,9k/2\big)$ for all $k\ge2$.

## Description

**Proof** (`01-transfer.md`). NORM-BASED.
- The proof of [[S45103]] runs at one fixed $n$: Babai rounding in the $\mathbb Z$-span of the phase-corrected terms, which lies in $L_n$, followed by iterated rounding.
- It applies the extent bound only to lattice vectors $b_t$ with $1\le\|b_t\|^2\le9k/2$. So a bound $\Phi(n,\cdot)$ that depends on $n$ gives $\xi(v)\le\frac2k\Phi(n,9k/2)\|v\|^2$ on spans of $k$ independent stabilizer states.
- The qubit reduction [[S41162]](3a), $\mathcal S_{\rm opt}(k)\le2k\,\mathcal S_{\rm opt}(k,m(k))$, then caps $n$ at $m(k)$.

**Consequences.** BWX_poly ([[S45581]]) gives [[S42120]] ([[S45584]]), and BWX_qp ([[S45580]]) gives [[S39565]] ([[S45583]]).

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45580, PR 170, run 55).
- 2026-12-03 refereed by a fresh-context referee (`03-referee-S45582.md`): Correct. Status refereed.
