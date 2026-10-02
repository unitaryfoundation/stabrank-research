---
id: S0034
aliases: [S0034]
kind: proposition
title: Dicke draft Prop 4.5, chi(D^n_k) <= 2 for n <= k+3 (REFUTED)
status: refuted
date: 2026-09-14
round: writeup/dicke
uses: [S0001, S0004]
proofs: [writeup/dicke/main.tex]
referees: [attacks/README.md]
superseded_by: S0035
tags: [Dicke, refuted]
statement_sha: 2acd6d6e36efc2aa
---

## Statement

For all $k\ge1$ and all $n$ with $n\le k+3$: $\chi(D^n_k)\le2$.

## Description

Proposition 4.5 of the Dicke draft (`writeup/dicke/main.tex`, branch `opus5`). **False for $k\ge4$**: $\chi(D^7_4)=3$ (exact computation). The error propagates to the draft's abstract, introduction, Prop 4.15 ([[S0036]]) and the barriers paper §4. Corrected statement: [[S0035]].

## Evidence

Refutation recorded in `attacks/README.md` (known defects) and the 2026-09-14 branch review.

## History

- 2026-10-02 card created (seed), already refuted.
