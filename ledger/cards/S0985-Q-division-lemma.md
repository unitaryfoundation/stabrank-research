---
id: S0985
aliases: [S0985]
kind: question
title: Q - division lemma - if an R-combination of K stabilizer states is divisible by varpi, is the quotient an R-combination of P(n) K states?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0820]
related: [S0986, S0987, S0988, S0989, S0832, S0828, S0165]
proofs: []
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [question, integral-rank, relaxed, division, round29]
statement_sha: 4a77968f65d5a398
---

## Statement

For a function $P:\mathbb N\to\mathbb R_{\ge1}$, $\mathrm{DL}(P)$ is the statement: whenever $f=\sum_{l\le K}r_ls_l$ with $r_l\in R$ and $s_l$ stabilizer states on $n$ qubits, and $f\in\varpi R^{2^n}$, then $\chi_R(f/\varpi)\le P(n)\,K$. Is there a polynomial $P$ with $\mathrm{DL}(P)$? Weak form $\mathrm{wDL}(C)$: $\chi_R(f/\varpi)\le(nK)^C$.

## Description

Route 11's proposed "division lemma". Equivalent (up to $P\mapsto P+1$) to: every integral $t$ of depth $e^{\min}(V,t)\le1$ in a span $V$ has $\chi_R(t)\le P(n)\dim V$, i.e. relaxed depth $1$ is removable at a factor $P(n)$; it reduces to unit coefficients, which is the single-valuation-class (deepest carry) case of [[S0165]] ([[S0986]]). What it would give: [[S0986]] (an exchange rate, polynomial integral rank at bounded depth; for [[S0828]] only constants). Proved cases: [[S0987]]. Obstruction: [[S0988]] (the halved real dependency has shadow $e_2$, at most quadratic in $K$), Question [[S0989]].

## Evidence

`attacks/round29-depth/19-integral-rank.md` Section 1.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 checked by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`). The question is well posed. The depth-$\le1$ reformulation holds exactly, even without $P\mapsto P+1$: take $f=\varpi t$ over a lattice-maximal basis (S0101), and conversely $V=\mathrm{span}(s_l)$. Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
