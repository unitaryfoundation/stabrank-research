---
id: S0023
aliases: [S0023]
kind: conjecture
title: super-quadratic lower bound on chi(T^n)
status: stated
priority: goal
date: 2026-09-05
round: attacks/00-brief.md
uses: [S0001]
related: [S0006, S0045, S0043, S0042]
tags: [T-state, lower-bound, open, goal]
statement_sha: 30c19d5756a6b82a
---

## Statement

There is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank); the approximate version asks the same for $\chi_\delta(T^{\otimes n})$ at some fixed $\delta>0$.

## Description

The project's goal. Best known: $\Omega(n)$ exact (Peleg–Shpilka–Volk; Labib), $\tilde\Omega(n^2)$ approximate for a range of $\delta$ (Mehraban–Tahmasbi, STOC 2024). Barrier catalogue (round 7, `attacks/round2/18-certificate-barrier.md`, `19-annihilator-barrier.md`): dual certificates of stabilizer rank $r$ cap at $(r/2)n^2$; linearity-blind arguments cap at $n$.

## Evidence

`attacks/00-brief.md`, `LITERATURE.md`.

## History

- 2026-10-02 card created (seed).
- 2026-10-02 working reduction recorded: exact $\chi(D^n_5)\ge n^{2+\epsilon}$ ([[S0045]]) suffices via the exact transfer [[S0043]].
- 2026-10-03 reduction cards wired (`assumes`/`concludes`): [[S0354]] from [[S0045]] (replaces the prose pointer to the deprecated [[S0043]]), [[S0352]] from [[S0351]], [[S0042]] from [[S0046]], [[S0361]] from [[S0066]] (stated only). See Weights in `FRONTIER.md`.
