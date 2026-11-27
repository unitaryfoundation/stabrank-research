---
id: S38724
aliases: [S38724]
kind: theorem
title: spanning sets of W_m (x) Psi made of products across C|R have >= (3/2 - 61/m) chi(Psi) terms and lose >= (1/3 - 41/m) of them to one bra; so tensor products, code trees, Z_q-gons with any leaves and cell constructions never witness a TG-prime violation with delta < 1/2 - 61/m
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38331, S38332, S38500]
assumes: []
concludes: []
related: [S38373, S38441, S38370, S38371, S38090, S38222, S0319, S38190, S38501, S38722]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md]
referees: [attacks/round59-bk-star/05-referee-04.md]
superseded_by:
tags: [W-tower, adversary, junk-code, Zq-gon, product, kill, BK]
lean:
statement_sha: e4fe5c247a9cbe47
---

## Statement

Let $m\ge1$, $C$ a block of $m$ qubits, $R$ disjoint, $\Psi\ne0$ on $R$, and $T$ a finite family of stabilizer states on $C\cup R$, each a product across $C|R$, with $W_m\otimes\Psi\in\mathrm{span}\,T$. Then (a) $|T|\ge(\frac32-\frac{61}m)\chi(\Psi)$; (b) some stabilizer state $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$ satisfies $\langle\sigma|_Ct=0$ for at least $(\frac13-\frac{41}m)|T|$ members $t$ of $T$. In particular, for $0<\delta<\frac12-\frac{61}m$, no such family has fewer than $(1+\delta)\chi(\Psi)$ members.

## Description

Proof. (a) [[S38500]] gives the factor $\frac{3\cdot2^m}{2^{m+1}+1}(1-\frac{40}m)\ge\frac32(1-2^{-m-1})(1-\frac{40}m)\ge\frac32-\frac{60}m-\frac34 2^{-m}\ge\frac32-\frac{61}m$. (b) This is the moreover clause of RB ([[S38332]], generalized in S38500): $\max_{\sigma:\langle\sigma|W_m\rangle\ne0}\#\text{kills}\ge\sum_tp_t-|T|\Pr[\langle\sigma|W_m\rangle=0]$. Use $p_t=\frac13(1-2^{-m})$ (S38500) and $\Pr\le\frac{40}m$ ([[S38331]](iii)).

Why it matters (adversary landscape). In each of the following constructions of $W_m^{\otimes(j+1)}$, every term is a tensor product over the registers, hence a product across $C|R$ whenever the new block $C$ is a register:
- tensor products of per-block decompositions;
- binary code trees with block registers (S38090, S38222, [[S38370]]);
- $\mathbb Z_q$-gon nodes and multi-level gon trees with block registers and **arbitrary** leaf decompositions of the vertex and junk states, including the sum-free gons of [[S38373]]/[[S38441]];
- per-cell triangle constructions ($W_3$ cells, as behind [[S0319]]) whose junk is decomposed by products.

Applied with $\Psi=W_m^{\otimes j}$ and the *true* $\chi(\Psi)$, (a) shows that none of them can witness a violation of TG$'$ ([[S38190]]) with $\delta<\frac12-\frac{61}m$, at any height, and TG$'$ is existential in $\delta$. In particular a positive answer to S38373 gives no stall. Its height-3 decomposition has $q-1\ge(\frac32-\frac{61}m)\chi(W_m^{\otimes2})$ terms, so the equal upper bounds $q-1$ at heights 2 and 3 mean that the height-2 gon decomposition is suboptimal by a factor $\ge\frac32-\frac{61}m$, not that the tower stalls. This supersedes, for adversary purposes, the "surviving family" status of S38373 in the round-58 record. S38373 stays meaningful as an upper-bound question. By (b) every such family satisfies BK ([[S38335]]) at $C$ with $\delta'=\frac13-\frac{41}m$, so all known families pass the BK$^*$ test ([[S38501]]). The untwisted families are covered here; their Pauli-symmetric twists are covered by [[S38722]].

Restatement check: (a) is S38500 with explicit constants; the new content is the application to every product-leaf construction and to S38373.

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.4 (Theorem 4).

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
