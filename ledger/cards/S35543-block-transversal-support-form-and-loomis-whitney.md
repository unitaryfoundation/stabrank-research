---
id: S35543
aliases: [S35543]
kind: proposition
title: block-transversal support form - S_k^bl <= S_k <= (k^k/k!) S_k^bl, three-block Loomis-Whitney with constant (4/3)^(3/2), three-block sieve support form; Loomis-Whitney is an equality at W_m^(x)3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34130]
assumes: []
concludes: []
related: [S34739, S34138, S35542]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [support-rank, product, third-layer, barrier]
lean:
statement_sha: ba4597bf5f81f22e
---

## Statement

Let $S_k(K)$ be the largest support of a nonzero vector supported on the weight-$k$ strings (any number of qubits) with $\chi\le K$, and $S^{\rm bl}_k(K)$ the same for vectors supported on $\Lambda_1(B_1)\times\cdots\times\Lambda_1(B_k)$ for disjoint nonempty blocks $B_b$ (all other qubits $0$). Then:

(a) $S^{\rm bl}_k(K)\le S_k(K)\le\frac{k^k}{k!}S^{\rm bl}_k(K)$;

(b) if $g$ is supported on $\Lambda_1(B_1)\times\Lambda_1(B_2)\times\Lambda_1(B_3)$ with support $H\subseteq B_1\times B_2\times B_3$ and $\chi(g)\le K$, then $|\pi_{12}H|\le\frac43S^{\rm bl}_2(K)$ (likewise for the other two pairs) and $|H|\le(\frac43)^{3/2}S^{\rm bl}_2(K)^{3/2}$;

(c) if a combination $f$ of $K$ stabilizer states, each of odd weight in every block, vanishes at every string whose three block weights are all $\equiv1\pmod4$ except the strings of $\Lambda_1(B_1)\times\Lambda_1(B_2)\times\Lambda_1(B_3)$, then $f\cdot\mathbf 1_{\{|x_{B_b}|\equiv1\,(4)\ \forall b\}}$ is supported on $\Lambda_1(B_1)\times\Lambda_1(B_2)\times\Lambda_1(B_3)$, agrees with $f$ there, and has $\chi\le8K$.

## Description

(a) Random $k$-colouring of the qubits keeps a fraction $k!/k^k$ of the edges rainbow; the block-parity projector $\prod_b\frac12(1-Z_{B_b})$ of [[S34130]] then keeps exactly the rainbow edges. So the growth exponents agree and PG($\beta$) of S34739, and line 01's DL$_3$, are equivalent to their block-transversal forms. (b) The random product bra $\bigotimes_{k\in B_3}(\langle0|+\omega_k\langle1|)$, $\omega_k$ uniform in $\{\pm1,\pm i\}$, projects onto the pair shadow with survival probability $\ge\frac34$ per pair; then the discrete Loomis–Whitney inequality. (c) On odd block weights $\frac12(1-iS_{B_b})$ is the indicator of $|x_{B_b}|\equiv1\ (4)$.

At $W_m^{\otimes3}$ the pair shadows are complete and the random projection is $(\sum_k\omega_k)W_m\otimes W_m$, so (b) returns exactly the bound for $\gamma(m,m)$: a shadow proof of S34138 would need the rank-level gain $S^{\rm bl}_3(K)\le K^{-\epsilon}S^{\rm bl}_2(CK)^{3/2}$ at that one vector (line 01, 1.7(d)).

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.4.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
