---
id: S47997
aliases: [S47997]
kind: lemma
title: "Bounds on individual savings strengthen the common price inequalities"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47994, S47995]
assumes: []
concludes: []
related: [S47996]
proofs: [attacks/auto-S47962-cat-contraction/QUADRATIC.md, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/quadratic.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: cd18058b6febf60a
---

## Statement

For a pair with costs $a,b$, initial expansion price $J$, and children $k$ of multiplicities $N_k$, let $0\le l_i\le d_i$ be known lower bounds on the savings. Put $u=\min(a,l_i)$, $w=\min(b,l_j)$. Then $(b-w)d_i+(a-u)d_j-\sum_k N_k d_k\ge ab-J-uw$.

## Description

Apply the product relation with positive parts to both factors. For identical states the smaller root gives a starting bound. To improve the bounds, assume the total is below a fixed target and increase one coefficient budget at a time. Each nonnegative combination gives a new lower bound on the selected saving.

## Evidence

Equations (1)–(3) and the test in Section 2 of QUADRATIC.md.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
