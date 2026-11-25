---
id: S0046
aliases: [S0046]
kind: conjecture
title: robust chi_delta(D^n_5) >= n^(2+eps), i.e. capture exponent a < 5/2
status: stated
priority: high
date: 2026-09-27
round: attacks/round23-capture
uses: [S0004, S0040, S0044]
related: [S0042, S0045]
tags: [Dicke, capture, lower-bound, open]
statement_sha: b5295ace32e0fa42
---

## Statement

For some $\epsilon>0$ and $\delta=n^{-O(1)}$: $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$. Equivalently (via [[S0044]]) $\mathrm{cap}_M(D^n_5)\le CM^aF(D^n_5)$ with $a<5/2$.

## Description

The robust form; implies the goal through [[S0042]]. Harder than [[S0045]] (which suffices since 2026-09-29). Residual after round 23: high-dimensional pieces ($\ge n^{1-2/k}$) Kraft-covered by phase-agreeing near-duplicates or triply covered regions; after round 24: crowded dimension ladders (under GPC) and the (R1)/(R2) residual of route 09 ([[S0058]]).

## Evidence

`attacks/round23-capture/REPORT.md` (Round-23 net result), `attacks/round24-k5/REPORT.md`.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: Direct Gilbert-Varshamov Shell-E_infinity + Perturbed Code-Capture proves unconditional constant-delta approximate and exact pure-Dicke rank chi_delta(D^N_k) >= c_delta N k_* log2(2N/k_*)/log2(2N) ([[S41443]]), hitting Omega(N^(1+beta)) with zero log loss across beta in [1/3, 1) (beating S40447, S2442, and S41320) and giving the first superlinear chi_delta(D^N_k) down to k_* = Theta_delta(log N), while fixed k = O(1) stays linear in N under code-capture splitting.

## History

- 2026-10-02 card created (backfill of round 23).
