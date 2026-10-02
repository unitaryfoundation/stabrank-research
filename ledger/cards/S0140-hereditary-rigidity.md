---
id: S0140
aliases: [S0140]
kind: definition
title: hereditary rigidity (sub-sum form of minimality) and sub-webs
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041]
related: [S0057, S0203]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, definition]
statement_sha: fc7da6b25952da9e
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be an exact decomposition into stabilizer pieces $s_l=\tau_l\mathbf 1_{A_l}$ ([[S0041]]). A *sub-web* is $W\subseteq[M]$ with sum $w_W=\sum_{l\in W}b_ls_l$ and span $V_W=\mathrm{span}\{s_l:l\in W\}$. The decomposition is *hereditarily rigid* if $\chi(w_W)=|W|$ for every sub-web $W$, where $\chi$ is the stabilizer rank ([[S0001]]).

## Description

The sub-sum form of minimality (route 06 §0): a rank-attaining decomposition cannot contain a sub-web whose sum has a cheaper decomposition, else the sub-web could be replaced. [[S0141]] shows the notion is equivalent to rank-attainment and closed under exchange. All exchange lemmas of round 25 are statements of the form "a sub-web with property X has $\chi(w_W)<|W|$", i.e. violations of hereditary rigidity.

## Evidence

`attacks/round25-exchange/03-compression.md` §1 (Def 1.1).

## History

- 2026-10-02 created in round 25 by agent 03.
