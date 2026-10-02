---
id: S0174
aliases: [S0174]
kind: theorem
title: a cheap decomposition's tower at scale T: a single class of lattice exponent > beta/kappa or kappa nested extra dependences with rank-attaining carries
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0047, S0054, S0162, S0164, S0165, S0173]
related: [S0056, S0057, S0106]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: []
superseded_by:
tags: [exact, 2-adic, Dicke, reduction]
statement_sha: 16a33cd9306fa83e
---

## Statement

Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be rank-attaining with $M\le n^{2+\epsilon}$, $T\le n^{3/5-\epsilon'}$, $\beta=\frac25(T+1-a_N)-3$, $K$ the multiplicity off $U_T$, and let $\kappa$ be the number of nonempty valuation classes of a minimal-depth solution of the off-$U$ system. Then the deep web off $U$ has $|W_{e^*-1}|\ge\beta/\log_2K$ pieces, and either some class $W_j$ has lattice exponent $a_{\max}(E_{W_j})>\beta/\kappa$, or $\kappa>\beta/\max(\text{free run})$ nested extra $\mathbb F_2$-dependences occur, each between a non-stabilizer carry and fresh high pieces, each carry rank-attaining in its class. If moreover $a_{\max}(E_W)\le C\log_2|W|$ for the classes of rank-attaining decompositions, then $\kappa\ge\beta/(C\log_2M)=\Omega(T/\log n)$.

## Description

What Cor 10.6 ([[S0053]]) and the pointwise closure ([[S0054]]) say about the shape of the tower of a cheap decomposition, once minimality is expressed through carries ([[S0165]]). An $\mathbb F_2$-dependence alone gives no layer-point count; the layer enters only through the closure cost, and the deep classes must cover $(1-o(1))N$ layer points off $U$ (Cor 10.2 restated).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Cor 4.2 and the reading after it.

## History

- 2026-10-02 created in round 25 by agent 04.
