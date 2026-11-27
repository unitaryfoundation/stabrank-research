---
id: S33805
aliases: [S33805]
kind: theorem
title: barrier - the fractional odd-Hamming system is twist-diverse - every Pauli of X-weight >= 4 has sharing weight < 2, X-weight 2 or odd has 0
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33563]
assumes: []
concludes: []
related: [S33565, S33801, S33802, S33803, S33280]
proofs: [attacks/round52-first-rungs/39-twist-rigidity.md]
referees: [attacks/round52-first-rungs/44-referee-39.md]
superseded_by:
tags: [Dicke, third-layer, barrier, Hamming-code]
lean:
statement_sha: 5d201a544d75098c
---

## Statement

Let $n=2^k-1\ge15$, let $s_H$ be the odd Hamming term of [[S33563]] (all amplitudes $+1$), and give each of its distinct coordinate relabelings $\pi(s_H)$ the same weight so that the total weight is $n-2$. For every Hermitian Pauli operator $Q$ on $n$ qubits and $\lambda\in\{\pm1\}$, the total weight of the relabelings with $Q\pi(s_H)=\lambda\pi(s_H)$ is $0$ if the $X$-weight of $Q$ is odd or equal to $2$, is $0$ if $Q=\pm Z^z$ with $1\le|z|\le3$, and is less than $2$ if the $X$-weight of $Q$ is at least $4$.

## Description

$Q$ can stabilize $\pi(s_H)$ only if its $X$-support lies in the even Hamming subcode $\pi(V_H)$ (even words, minimum distance $4$); diagonal $Z^z$ needs $z$ in its dual, the simplex code plus $\mathbf 1$, of minimum weight $\frac{n-1}2$. For even $w\ge4$ the probability over relabelings that a fixed $w$-set is a codeword is $A_w/\binom nw$ with $A_w=\frac1{n+1}\big[\binom nw+(-1)^{w/2}n\binom{(n-1)/2}{w/2}\big]$ (classical weight enumerator), and Vandermonde gives $n\binom{(n-1)/2}{w/2}\le\binom nw$ for $n\ge15$, so the probability is at most $\frac2{n+1}$ and the weight at most $\frac{2(n-2)}{n+1}$.

Meaning. Line 31 showed that this system covers every triple with weight $1$ and meets every slice, so it satisfies covering and all slice-count constraints at weight $n-2$. With this card it also satisfies every stabilizer-sharing constraint of [[S33801]] with any proved floor ($\le n-4$; the proved layer-3 floors are about $\frac n2$, [[S33280]]), and it is diverse in the sense of [[S33803]]. So no combination of these linear constraints proves more than $n-2$ terms, and the few-twist mechanism [[S33802]] does not see it. What separates it from a decomposition is exact junk cancellation; TD, like HW [[S33565]], needs a junk argument.

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Section 1.6 (Proposition 1.6).

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/44-referee-39.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
