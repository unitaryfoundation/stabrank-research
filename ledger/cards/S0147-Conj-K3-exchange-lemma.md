---
id: S0147
aliases: [S0147]
kind: conjecture
title: K <= 3 exchange lemma: hereditarily rigid deep webs of multiplicity 3 have bounded depth (quadric chains)
status: claimed
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053, S0055, S0140, S0146]
related: [S0057, S0056]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open]
statement_sha: 9620ebec5b70dccf
---

## Statement

There is an absolute constant $C$ such that every hereditarily rigid ([[S0140]]) deep web $W$ (integral sum, all coefficients of negative valuation) with multiplicity $\mu_W\le3$ has depth $e\le C$.

## Description

Conjecture 2.9 of route 03. Known: $C=2$ when $\mu_W\le2$ without any minimality ([[S0053]]); the deep chain has $\mu=3$ and depth $2L$ but is not hereditarily rigid ([[S0055]], [[S0143]]). By [[S0146]] a counterexample is a *quadric chain*: a top rigid pair $\{s,(-1)^qs\}$ on a flat $A$ whose level set $\{q=1\}\cap A$ (not a flat) is partitioned into flats carried by pieces of valuation exactly two higher, proportional to $s$ on their intersections with $A$, which stick out of $A$ and are cancelled there by further pairs, and so on; it is the deep chain with the flats $X_t$ replaced by non-flat quadric level sets, which is what defeats the stabilizer-sub-sum compression at every tail. Deciding whether the smallest quadric chain (one top pair, one level of partners) is hereditarily rigid is the proposed first step (route 05 ground truth).

## Evidence

`attacks/round25-exchange/03-compression.md` §2.2, Question 2.8 and Conjecture 2.9.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-05 claimed by round 26 route 02 (`attacks/round26-towers/00-brief.md`).
