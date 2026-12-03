---
id: S45620
aliases: [S45620]
kind: conjecture
title: Conj BWX_flat - flat Barnes-Wall vectors (every stabilizer overlap below sqrt 2) have extent polynomial in their norm, xi(r) <= A ||r||^(2C)
status: stated
priority: high
date: 2026-12-03
round: attacks/auto-S45620-flat-barnes-wall-vectors
uses: [S45101, S2301]
related: [S45100]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, lattice, conjecture]
lean:
statement_sha: e55b4cde817a5499
---

## Statement

Let $L_n\subset\mathbb C^{2^n}$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Call a nonzero $r\in L_n$ *flat* if $|\langle s,r\rangle|<\sqrt2$ for every unit stabilizer state $s$ on $n$ qubits. There are constants $A\ge1$ and $C\ge1$ such that for every $n\ge0$ and every flat $r\in L_n$, $\xi(r)\le A\|r\|^{2C}$.

## Description

The restriction of BWX ([[S45100]]) to flat vectors. Flat vectors are the vectors at which greedy subtraction of lattice stabilizer states stops: if $|\langle s,b\rangle|\ge\sqrt2$, a unit multiple of $s$ in $L_n$ lowers $\|b\|^2$ by at least $1$.

## Evidence

Claimed in run 56 (PR to follow); notes in `attacks/auto-S45620-flat-barnes-wall-vectors/README.md`.

## History

- 2026-12-03 stated by agent B (claim S45620, run 56).
