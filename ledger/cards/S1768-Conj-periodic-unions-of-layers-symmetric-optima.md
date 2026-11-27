---
id: S1768
aliases: [S1768]
kind: conjecture
title: Conj - for n >= 7 a union of layers with 4-periodic interior has rank equal to its symmetric rank and only symmetric optimal decompositions, so e_min is n-independent and <= 2
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S1664, S1669]
related: [S1660, S1762, S1763, S1764, S1765, S1766, S0371, S0403, S0727]
proofs: []
referees: []
superseded_by:
tags: [conjecture, symmetric-target, exchange, Dicke, ground-truth]
statement_sha: dae3bad3c1bde50d
---

## Statement

Let $n\ge7$ and $S\subseteq\{0,\dots,n\}$ with $j\in S\iff j+4\in S$ whenever $1\le j<j+4\le n-1$, and let $\sigma(S)$ be the least number of $S_n$-invariant stabilizer states with a linear combination equal to $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$. Then $\chi(t_S)=\sigma(S)$ and every optimal decomposition of $t_S$ consists of $S_n$-invariant stabilizer states. Consequently $e^{\min}(V,t_S)\le2$ for every rank-attaining span, and $e^{\min}(t_S)$ equals the least depth of a symmetric $\sigma(S)$-term span containing $t_S$, a quantity depending only on $S$ through its residue pattern and on $n\bmod4$.

## Description

Such $t_S$ are exactly the unions of layers in the 6-dimensional span of the 18 symmetric stabilizer states ([[S1664]]), so $\sigma(S)\le6$; the consequence is [[S1669]]. Evidence (route file Section 4.14, `scripts/r30_08_symspan.py N --cmp`): $\chi(t_S)=\sigma(S)$ holds for all 63 periodic targets at each of $n=5,6,7,8$; at $n=7$ and at $n=8$ all 51 periodic targets with $\sigma\le3$ have only symmetric optimal decompositions (complete lists, [[S1766]], [[S1767]]; the $n=8$ case was predicted from $n=7$ and then computed), while at $n=5$ (16 targets) and $n=6$ (6 targets, e.g. the sieve $\mathbf 1_{|x|\equiv1(4)}$, [[S0403]] for its $n\ge7$ uniqueness) non-symmetric optima still exist, which is why $n\ge7$ is assumed. The unique-optimum layer cells $D^6_2,D^7_3,D^8_4$ ([[S0371]]) and the sieve for $n\ge7$ are instances. Open at $n=7,8$: the 12 periodic targets with $\sigma=4$ ($\chi=4$ known; lists incomplete). If true, every deep union of layers outside this family must be non-periodic, and those are where [[S0727]] and [[S0925]] are really tested ([[S1765]]).

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Section 4.14.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
