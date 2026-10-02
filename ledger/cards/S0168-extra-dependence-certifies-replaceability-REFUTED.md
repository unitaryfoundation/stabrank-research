---
id: S0168
aliases: [S0168]
kind: proposition
title: extra F2-dependences certify replaceability (REFUTED by the mod-4 sieve pair)
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0110, S0160, S0165, S0167]
related: [S0057, S0056]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, refuted]
statement_sha: 832977d27ad144cd
---

## Statement

(False.) If the high pieces of a rank-attaining exact decomposition have an extra $\mathbb F_2$-dependence $D$ with $O_D=\emptyset$ (an even cover by high flats) of height $h(D)$ equal to the depth, then the sub-web $D$ is replaceable by fewer pieces, i.e. hereditary rigidity fails.

## Description

Refuted: for $n\ge4$ the decomposition $\mathbf 1_{\{|x|\equiv1\ (4)\}}=\frac12\big(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}}\big)$ is rank-attaining ($\chi=2$, the residue class is not a flat, route 01 Cor 5.2 / [[S0110]]) of depth 2; its two pieces form an extra $\mathbb F_2$-dependence with empty odd cover and height $2$, and the carry $2\mathbf 1_{\{|x|\equiv1(4)\}}$ has rank $2=|D|$ ([[S0167]], rigid pair since $e_2$ restricted to the odd coset is neither affine nor a product of two affine functions). So an even cover by high flats, extra and of full height, can be hereditarily rigid; replaceability is a property of the carry's rank ([[S0165]]), not of the dependence. The obstruction to an exchange lemma is a hereditarily rigid tall tower ([[S0172]]).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Cor 3.5.

## History

- 2026-10-02 created (as refuted) in round 25 by agent 04.
