---
id: S45021
aliases: [S45021]
kind: theorem
title: EXPFLOOR for block-product lists - k linearly independent unit stabilizer states that are tensor products over a common partition into blocks of at most b qubits have Gram lambda_min >= e^(-1) 2^(-b (k-1)^2), uniformly in n
status: refereed
date: 2026-12-03
round: attacks/auto-S44780-product-gram-floor
uses: [S45020, S44782, S0001]
assumes: []
concludes: []
related: [S44780, S44621, S44580, S41668, S4561, S44781, S44100]
proofs: [attacks/auto-S44780-product-gram-floor/README.md#01-product-floor]
referees: [attacks/auto-S44780-product-gram-floor/referees.md#03-referee-s45021]
superseded_by:
tags: [conditioning]
lean:
statement_sha: 855d00f31a31b389
---

## Statement

Let $b\ge1$, and fix a partition of $n$ qubits into blocks of at most $b$ qubits each. Let $\phi_1,\dots,\phi_k$ ($k\ge1$) be linearly independent unit stabilizer states on the $n$ qubits ([[S0001]]), each a tensor product over the blocks of unit stabilizer states on the blocks. Then the Gram matrix $G=(\langle\phi_i|\phi_l\rangle)$ satisfies
$$\lambda_{\min}(G)\ge e^{-1}\,2^{-b(k-1)^2}\ \ge\ 2^{-(b+2)k^2}.$$
In particular, every linearly independent list of $k$ product stabilizer states, on any number of qubits, has $\lambda_{\min}(G)\ge e^{-1}2^{-(k-1)^2}$.

## Description

**What it settles.** The conjecture [[S44780]] (EXPFLOOR) on block-product lists, with $A=b+2$ and $C=2$. This class contains every known extremal example: the product lists of [[S44580]] ($1/(2^k-1)$) and [[S41668]] (about $9^{-k/4}$). So for product lists the true exponent lies between linear and quadratic in $k$. A counterexample to EXPFLOOR, if there is one, must be entangled across every bounded block structure. The general floor [[S44621]] is doubly exponential.

**Proof.**
1. The restriction lemma [[S45020]] gives at most $k-1$ blocks on which the restricted states are still independent.
2. Overlaps factor over blocks, so $G=G_B\circ G_{B^c}$, and $G_{B^c}$ has unit diagonal. Schur's product theorem gives $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$, as in [[S4561]](2).
3. On the at most $b(k-1)$ qubits of $B$, the integrality floor [[S44782]](1) with $L_0$ the Lagrangian of the first restricted state gives $e^{-1}2^{-(k-1)\cdot b(k-1)}$.

**Superseded in strength.** [[S45022]] proves the floor $\pi^k/(e4^kk!)$ for every independent stabilizer list, entangled or not. That is stronger than this card from $k=3$ on. What remains specific to this card is the route: the restriction lemma [[S45020]] with Schur's inequality, with no lattice.

**Relation to the code route.** [[S44783]] reduces EXPFLOOR to the code conjecture [[S44781]]. For block-product lists, step 1 plays the role of the separating code: it drops all but $k-1$ blocks instead of projecting onto a code.

## Evidence

`attacks/auto-S44780-product-gram-floor/README.md#01-product-floor` (Lemma 2, Theorem 3).

## History

- 2026-12-03 proved by agent D (claim PR #156, ids S45020-S45059).
- 2026-12-03 refereed: fresh-context referee, verdict Correct. It hand-checked $(|0\rangle,|{+}\rangle)$ and $(|00\rangle,|0{+}\rangle,|{+}{+}\rangle)$ against the bound.
- 2026-12-03 Description: added that [[S45022]] is stronger from $k=3$ on. The Statement is unchanged.
