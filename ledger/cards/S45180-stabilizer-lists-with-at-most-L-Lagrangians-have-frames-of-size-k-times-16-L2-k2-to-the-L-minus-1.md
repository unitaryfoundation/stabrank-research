---
id: S45180
aliases: [S45180]
kind: theorem
title: Stabilizer lists with at most L distinct Lagrangians have frames of at most k (16 L^2 k^2)^(L-1) stabilizer states with Gram eigenvalues in (7/8, 9/8), uniformly in n - exponent 2L-1 in place of 3^(L-1), and HF_qp's conclusion with exponent a for lists with at most log_2^(a-1)(2k) Lagrangians
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-codimension-merges
uses: [S0001, S2301, S44620, S44860]
assumes: []
concludes: []
related: [S44101, S43742, S44100, S44102]
proofs: [attacks/auto-S44101-codimension-merges/README.md#01-codimension]
referees: [attacks/auto-S44101-codimension-merges/referees.md#01-referee-s45180]
superseded_by:
lean:
tags: [conditioning, gram, superspace, extent, stabilizer-geometry, NORM-BASED]
statement_sha: 6fbd4c7f060509d9
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases, as in [[S44620]]. Let $L\ge1$, and let $s_1,\dots,s_k$ ($k\ge1$) be unit stabilizer states on $n$ qubits such that $\{L_{s_1},\dots,L_{s_k}\}$ has at most $L$ elements. Then there is a set $U$ of unit stabilizer states on $n$ qubits with the following properties.

1. $\mathrm{span}\{s_1,\dots,s_k\}\subseteq\mathrm{span}\,U$.
2. $|U|\le k\,(16L^2k^2)^{L-1}$.
3. Every eigenvalue of the Gram matrix of $U$ lies in $(7/8,9/8)$.

Consequently every $v\in\mathrm{span}\{s_i\}$ has $\xi(v)\le\frac87|U|\,\|v\|^2$. If moreover $L\le\log_2^b(2k)$ for some real $b\ge0$, then $|U|\le2^{4\log_2^{b+1}(2k)}$.

## Description

**Proof** (`attacks/auto-S44101-codimension-merges/README.md#01-codimension`). NORM-BASED. The merge scheme of [[S44860]] with a different bookkeeping.
- A merged class is a set of $s$ sectors of an isotropic subspace $K$ (a stabilizer code), with frame a basis of those sectors from a Lagrangian containing $K$.
- Two sectors of isotropic $K_1,K_2$ have $\|\Pi_1\Pi_2\|^2\in\{0,2^{-a}\}$, with $a$ the rank of the symplectic pairing $K_1\times K_2$. So two classes have a cross Gram block of norm at most $\sqrt{s_1s_2}\,2^{-a/2}$.
- Sector counts only add under a merge (sum at most $k$), so the far-pair threshold stays at $2^a\ge16L^2k^2$. A merge at $a<\log_2(16L^2k^2)$ raises the codimension by at most $a$ beyond the sum of the two, since $\dim(K_1+K_2)\le n+a$.
- So a class built from $m$ Lagrangians has codimension at most $(m-1)\log_2(16L^2k^2)$, and block Gershgorin finishes.

**What it says.**
- For HF ([[S43742]]) on lists with a bounded number $L$ of Lagrangians: exponent $2L-1$ in place of $3^{L-1}$ ([[S44860]]), Gram floor $7/8$.
- For HF_qp ([[S44101]]): its conclusion with exponent $a$ and $A=4$ for lists with at most $\log_2^{a-1}(2k)$ distinct Lagrangians, for every $a\ge1$. [[S44860]] reached $1+\log_3\log_2(2k)$.

**What it does not say.** General lists have up to $k$ Lagrangians, and the bound is then $k^{\Theta(k)}$. The codimension of an intersection of $m$ pairwise close Lagrangians can really be linear in $m$ (block-$X$ Lagrangians, proof file, last paragraph); those lists are block-product and have quasi-polynomial frames by [[S44100]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 47); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45180`: Correct, no required fixes. It re-derived Lemmas A to D, the invariants, the size and Gram bounds, the no-repeated-rays remark, the extent and quasi-polynomial clauses, and the block-$X$ example, and checked $L=1$, $n=1$ and an $n=2$ case. Optional fixes 1 to 5 are applied: the construction runs with $m\le\min(L,k)$ from the start, "at most" for the codimension, the triangle step of Lemma B, the sign flip in Lemma A, disjoint blocks in the example. Status refereed.
