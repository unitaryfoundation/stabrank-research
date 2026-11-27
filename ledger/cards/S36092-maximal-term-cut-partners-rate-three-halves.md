---
id: S36092
aliases: [S36092]
kind: proposition
title: maximal term cut on all faces of a block - if every face of a top-dimensional term in a block is cancelled by a single partner, two partners share a block-directed signed Pauli with it, giving a move of rate 3/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S34250, S35820, S35821, S36091]
assumes: []
concludes: []
related: [S36090, S35970, S36172, S36173, S35822, S36170, S33801]
proofs: [attacks/round54-second-layer/10-bounded-multiplicity.md]
referees: [attacks/round54-second-layer/16-referee-10.md]
superseded_by:
tags: [W-state, product, alignment, multi-face, move, rate, second-layer]
lean:
statement_sha: 6eea0e3c5f7aecf9
---

## Statement

Let $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $T$ a finite set of pairwise non-proportional stabilizer states and all $c_u\ne0$ (blocks $B_1,B_2$ of sizes $a,b$). Let $t\in T$ satisfy $\dim A_u\le\dim A_t$ for all $u\in T$, let $B$ be one of the blocks, $p=\dim\pi_B(A_t)$, and $I_B\subseteq B$ a set of $p$ coordinates whose restrictions to $A_t$ are affinely independent. For $\{i,j\}\subseteq I_B$ put $W_{ij}=A_t\cap\{x_i=x_j=1\}$, and call $u\in T\setminus\{t\}$ a cut partner at $W_{ij}$ if $W_{ij}\subseteq A_u$ and $c_tt+c_uu$ vanishes on $W_{ij}$. (a) No $u$ is a cut partner at all six faces $W_{ij}$, $\{i,j\}\subseteq F$, of any $4$-set $F\subseteq I_B$. (b) If $p\ge14$ and every $W_{ij}$, $\{i,j\}\subseteq I_B$, has a cut partner, then some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes three elements of $T$, and consequently $|T|\ge3+\gamma(a-2,b)$ if $B=B_1$, resp. $|T|\ge3+\gamma(a,b-2)$ if $B=B_2$, where $\gamma(a,b)=\chi(W_a\otimes W_b)$.

## Description

The first certificate of a move of rate above $1$ (three terms for two coordinates) from vanishing alone; it uses all faces of one block and the maximality of $t$, as line 12's barrier [[S36173]](b) requires (one face certifies rate $\le1$, [[S35970]]). Proof of (a): the six faces span $A_t$, so maximality forces $A_u=A_t$; the ratio $\theta=-(c_u/c_t)u/t$ is a stabilizer phase equal to $1$ on $\{|z_F|\ge2\}$; on each slice $\theta=\kappa i^{L}(-1)^q$ in four variables, squaring kills $L$, and a quadratic function vanishing on all points of weight $\ge2$ of $\mathbb F_2^4$ vanishes identically; so $u\propto t$. Proof of (b): by (a) there are two distinct cut partners; each has $\sigma\le4$ (the ratio is constant on a codimension-$2$ face, line 02 Lemma 3(a), [[S35820]]) and $e\le4$ (maximality); [[S36091]] gives $J\subseteq V_t$ of codimension $\le12$ of common $X$-parts, $\dim\pi_B(J)\ge2$ gives $v\in J$ with two ones in $B$ (two weight-one vectors add to weight two), and the move [[S35821]] with $\lambda=1$ removes the three terms with two coordinates of $B$.

Limits: maximality is necessary (a carving partner, [[S36090]], serves every face); one partner can serve a $K_4$-free set of faces (double stars, triangles), so the argument gives two partners, rate $\frac32$; $k$ distinct cut partners give rate $\frac{k+1}2$ once $p\ge8k-2$. The hypothesis is a model case: in general a face is killed by a combination of several aligned pieces, which is the open gap (G1) of the route file. At layer 1 the same argument shows optimal decompositions of $W_m$ never contain the configuration, consistent with [[S33801]].

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.7 (Proposition 7 and remarks).

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/16-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
