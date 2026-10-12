---
id: S0035
aliases: [S0035]
kind: proposition
title: chi(D^n_k) <= 2 for k <= 3 and n-k <= 3 (corrected Prop 4.5)
status: deprecated
superseded_by: S0371
date: 2026-09-14
round: writeup/dicke
uses: [S0001, S0004]
related: [S0034]
tags: [Dicke]
statement_sha: 22599c331c262284
---

## Statement

If $k\le3$ and $n-k\le3$ then $\chi(D^n_k)\le2$.

## Description

Replacement for the refuted [[S0034]]: the condition under which the draft's argument actually works. No proof pointer on `main` yet; the draft's proof of Prop 4.5 should be re-read and attached, or a referee should check it. Until then this is an open statement ("sorry").

## Evidence

None attached.

## History

- 2026-10-02 card created (seed).
- 2026-10-12 deprecated by the coordinator (ledger review): implied by the exact table [[S0371]] together with $\chi(D^n_k)=\chi(D^n_{n-k})$ (the cells with $k\le n/2$ are $(n,1)$ for $n\le4$, $(4,2)$, $(5,2)$ and $(6,3)$, all of rank $\le2$ there).
