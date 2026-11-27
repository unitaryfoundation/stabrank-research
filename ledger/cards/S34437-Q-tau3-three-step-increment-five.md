---
id: S34437
aliases: [S34437]
kind: question
title: Q5 - is tau_3(l) >= tau_3(l-3) + 5 for all l >= 3, i.e. do the increments of tau_3 never follow the pattern 1, 2, 1
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S34433]
related: [S33624, S34438, S34439, S34440, S34435]
proofs: []
referees: []
superseded_by:
tags: [pencil, W-state, question, genericity]
lean:
statement_sha: a6d27ee2a718ab45
---

## Statement

Is $\tau_3(\ell)\ge\tau_3(\ell-3)+5$ for every $\ell\ge3$ (with $\tau_3(0)=0$)?

## Description

By [[S34433]] the increments of $\tau_3$ are $1$ or $2$ with no two $1$'s in a row, so three consecutive increments sum to at least $4$, with equality exactly for the pattern $1,2,1$. Q5 says that pattern never occurs. True at $\ell=3$ ($6\ge5$). A yes gives $\tau_3(\ell)\ge\frac53\ell$, hence [[S33624]] and R1 in the $\mathrm{Sym}(3)^{b/3}$-invariant-term class ([[S34439]]). The two-kill statement [[S34438]] implies it ([[S34440]]). The conjecture $\tau_3(\ell)=2\ell$ implies it. In killing language: at a $+1$ step one needs a stabilizer map of drop $3$ that kills two terms; drop-2 maps provably kill only one there ([[S34435]]).

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Section 58.9 and Section 2.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
