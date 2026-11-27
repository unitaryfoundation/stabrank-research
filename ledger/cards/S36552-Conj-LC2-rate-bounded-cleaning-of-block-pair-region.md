---
id: S36552
aliases: [S36552]
kind: conjecture
title: Conj LC2 - a linearly independent configuration whose sum vanishes on the whole pair region of a block, with a maximal term of block projection p and no block-directed Pauli holding k terms in an eigenspace, has omega(p) terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36373, S36550, S36551, S36553, S35863, S35861, S35867, S1125, S0338]
proofs: []
referees: []
superseded_by:
tags: [conjecture, second-layer, local-to-global, rate, G1, round55]
lean:
statement_sha: 0577ed5d188383b7
---

## Statement

For every integer $k\ge3$ there is a function $f_k$ with $f_k(p)/p\to\infty$ such that the following holds. Let $T$ be a finite linearly independent set of stabilizer states on $n$ qubits, $c_u\ne0$ coefficients, $B\subseteq[n]$, and suppose $g=\sum_{u\in T}c_uu$ vanishes at every $x\in\mathbb F_2^n$ with $|x_B|\ge2$. Let $t\in T$ have maximal support dimension in $T$, and $p=\dim\pi_B(A_t)$. If no Hermitian Pauli operator whose $X$-part has at least two ones in $B$ has $k$ elements of $T$ in one of its eigenspaces, then $|T|\ge f_k(p)$.

## Description

The local-to-global statement forced by the halved-carving barrier [[S36550]]. Statements that see only the cleaning data of one top term certify rate at most $\frac32$. LC$_2$ asks instead that the whole configuration vanish on the pair region $\{|x_B|\ge2\}$, so the displaced translate $X^wt$ of [[S36550]] must be cleaned too. There is no target and no optimality: $g$ is any vector supported on $\{|x_B|\le1\}$.

Status of special cases. If every term meeting the pair faces of $t$ contains $A_t$, it holds with $f(p)\ge cp^2/\log p$ ([[S36551]], NORM-BASED). Aligned cleaners violate the rate hypothesis or are exponentially many ([[S36371]]). Staircases have rate $\frac p2$, and carving chains of length $k$ have rate $\ge\frac{2k+1}2$. Open: deficient partial cleaners (the middle class of [[S36093]]).

Layer-1 case ($B=[n]$, $g$ a weighted $W$ with origin): **rate-bounded giant webs**. Must a decomposition of a weighted $W_p$ that contains a term of dimension $\ge\epsilon p$, and in which no Pauli of $X$-weight $\ge2$ fixes $k$ terms, have $\omega(p)$ terms? Compare QJ [[S35863]], which drops the rate condition and keeps $\Lambda_1$-avoidance. An $O(p)$ rate-bounded giant web would refute LC$_2$.

Restatement check. [[S0338]], [[S0339]] and [[S1125]] concern $W_a\otimes W_b$ and $D^n_2$ only. A cheap configuration for another vector supported on $\{|x_B|\le1\}$ contradicts none of them, so none of them implies LC$_2$. It implies $\chi(D^n_2)/n\to\infty$ ([[S36553]]). Possible overlap with round-55 line 01: coordinator to merge.

## Evidence

`attacks/round55-beyond-linear/03-superlinear-adversary.md`, Section 2.

## History

- 2026-11-22 created in round 55 by line 03.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
