---
id: S42942
aliases: [S42942]
kind: theorem
title: capture exponent of T powers - f* is nondecreasing and supermultiplicative, polynomial bounds lose their constant, and chi_delta(T^m)^(a*) >= (1-delta^2) F^(-m)
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S0040, S4550, S2305, S42940]
assumes: []
concludes: []
related: [S41671, S41673, S41812, S41819]
proofs: [attacks/auto-S41673-capture-exponent/01-capture-exponent.md]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, lower-bound]
lean:
statement_sha: 40cd6da94f59468e
---

## Statement

Let $f^*$ be as in [[S42940]], $F=\cos^2(\pi/8)$ and $\beta=\log_2(1/F)$.
1. $1\le f^*(d)\le2^{12\sqrt{d\log_2(2d)}}$ for every $d\ge1$, and $f^*(2)\ge2$.
2. $f^*$ is nondecreasing.
3. $f^*(d_1d_2)\ge f^*(d_1)f^*(d_2)$ for all $d_1,d_2\ge1$.
4. If $f^*(d)\le Ad^C$ for every $d\ge1$, for some $A>0$ and real $C$, then $C\ge1$ and $f^*(d)\le d^C$ for every $d\ge1$.
5. Let $a^*=\sup_{d\ge2}\log_2f^*(d)/\log_2d$. Then:
   - $a^*\in[1,\infty]$ and $a^*=\lim_{k\to\infty}\frac1k\log_2f^*(2^k)$;
   - $f^*(d)\le d^{a^*}$ for every $d\ge1$;
   - $a^*$ is the least $C$ for which some $A$ satisfies the hypothesis of (4).
6. For every $m\ge1$ and $0\le\delta<1$, $\chi_\delta(T^{\otimes m})^{a^*}\ge(1-\delta^2)F^{-m}$, with $\chi_\delta$ as in [[S0040]].

## Description

(3) is the $T$-specific step: $\mathrm{cap}_{W_1\otimes W_2}(T^{\otimes(n_1+n_2)})=\mathrm{cap}_{W_1}(T^{\otimes n_1})\mathrm{cap}_{W_2}(T^{\otimes n_2})$, and a tensor product of stabilizer spans is a stabilizer span.
- (4) is the tensor-power trick, applied as $f^*(d)^j\le f^*(d^j)\le Ad^{Cj}$.
- (5) adds Fekete's lemma to (3).
- (6) bounds the capture of the span of an optimal list by $f^*(\dim W)F^m$, then uses (2) and (5).
- $f^*(2)\ge2$ comes from $\mathrm{span}(|+\rangle^{\otimes j},|{+i}\rangle^{\otimes j})$, which captures at least $2F^j/(1+2^{-j/2})$. (1) also uses [[S2305]](1) and [[S4550]].

SA_T ([[S41673]]) is $a^*=1$, and then (6) is the bound of [[S41671]] and [[S41812]].

Proof: `attacks/auto-S41673-capture-exponent/01-capture-exponent.md`, Theorem A.

## Evidence

Proof file, Theorem A.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
