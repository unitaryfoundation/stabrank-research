---
id: S0150
aliases: [S0150]
kind: definition
title: exchange-stable and totally deep rank-attaining decompositions; e_min of a sub-sum
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0140, S0141]
related: [S0101, S0107]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, definition]
statement_sha: 6c47c638b824f3de
---

## Statement

For a rank-attaining decomposition $B$: $t=\sum_{l\le M}b_ls_l$ let $\vec e(B)$ be the multiset $\{\max(0,-v(b_l))\}_l$ sorted in descending order. $B$ is *exchange-stable* if no sub-web $W$ admits a rank-attaining decomposition of $w_W$ of depth $<e(b|_W)$. $B$ is *totally deep* if $v(b_l)<0$ for every $l$. For any vector $w$, $e^{\min}(w)$ is the minimum depth over rank-attaining decompositions of $w$ (for integral $w$ this is [[S0100]]'s $e^{\min}$).

## Description

Route 03 Def 3.1. Exchange-stability is the strongest form of "minimality has been used": no sub-web can be improved by [[S0141]]'s exchange. Lex-minimal depth vectors are exchange-stable ([[S0151]]); the deep part of an exchange-stable decomposition is a totally deep web of a modified target ([[S0152]]). Totally deep webs are the deep webs of [[S0107]] made into whole decompositions.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.1.

## History

- 2026-10-02 created in round 25 by agent 03.
