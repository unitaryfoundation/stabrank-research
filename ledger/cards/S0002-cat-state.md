---
id: S0002
aliases: [S0002]
kind: definition
title: cat_m (even part of T^m, QPG)
status: stated
date: 2026-09-17
round: writeup/tclass/note.tex
uses: [S0001]
tags: [definition, T-state, cat]
statement_sha: 9fdbdd8dbabcae89
---

## Statement

For $m\ge1$, $|\mathrm{cat}_m\rangle$ is the normalised even-weight part of $T^{\otimes m}$:
$$|\mathrm{cat}_m\rangle\ \propto\ \sum_{x\in\mathbb F_2^m,\ |x|\ \text{even}} i^{\,|x|/2}\,|x\rangle .$$
In particular $|\mathrm{cat}_2\rangle\propto|00\rangle+i|11\rangle$.

## Description

The cat states of Qassim–Pashayan–Gosset (QPG 2021). $\mathrm{cat}_3$ is Clifford-equivalent to the $CS$ magic state and $\mathrm{cat}_4$ to the $CCZ$ state. QPG's exponent comes from $\chi(\mathrm{cat}_6)\le3$ ([[S0007]]). The odd-weight part of $T^{\otimes m}$ is the Galois conjugate picture used in [[S0016]].

## Evidence

Convention as used in `writeup/tclass/note.tex` (uniform-lift section) and `attacks/round15-symmetric/`.

## History

- 2026-10-02 card created (seed).
