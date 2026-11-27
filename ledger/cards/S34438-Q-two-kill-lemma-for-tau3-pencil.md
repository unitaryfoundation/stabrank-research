---
id: S34438
aliases: [S34438]
kind: question
title: TK (two-kill) - does every minimal family of W_3 (x) C^l_(1) have a term killed at excess >= eps(l-1), or two independent terms killed by one map of excess >= eps(l-3)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34430, S34433]
related: [S34431, S34435, S34436, S34437, S34440]
proofs: []
referees: []
superseded_by:
tags: [pencil, question, kill-count, entangled-terms]
lean:
statement_sha: e857bce529739240
---

## Statement

Write $U_\ell=W_3\otimes\mathbb C^\ell_{(1)}$, $\epsilon(\ell)=\tau_3(\ell)-\ell$, and $\mathrm{ex}(W)=\chi_{\rm sub}(W)-\dim W$. Is it true that for every $\ell\ge3$ and every set $F$ of $\tau_3(\ell)$ stabilizer states whose span $V$ contains $U_\ell$, at least one of the following holds: (i) some $s\in F$ is annihilated by a linear map $\Phi$ sending stabilizer states to multiples of stabilizer states or $0$ with $\mathrm{ex}(\Phi U_\ell)\ge\epsilon(\ell-1)$; (ii) two elements of $F$ with linearly independent images in $V/U_\ell$ are annihilated by one such map $\Phi$ with $\mathrm{ex}(\Phi U_\ell)\ge\epsilon(\ell-3)$?

## Description

The killing-lemma form of the missing step. [[S34430]] turns (i) into a $+2$ increment at $\ell$ and (ii) into $\tau_3(\ell)\ge\tau_3(\ell-3)+5$, so TK implies [[S34437]] ([[S34440]]). Every term has a killer of drop $\le2$ ([[S34431]]), but at a $+1$ step drop-2 killers kill one term each ([[S34435]]), so (ii) needs drop-3 maps (for instance projections onto two coincidence conditions $x_a=x_c$, $x_{a'}=x_{c'}$ combined with one stabilizer of each term, or half-space restrictions $w\cdot x=0$ with $|w|=3$) whose kernels contain two hard terms. The natural family ($2\ell$ product terms) satisfies (ii) with restrictions $x_i=x_j=0$.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Section 58.9.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
