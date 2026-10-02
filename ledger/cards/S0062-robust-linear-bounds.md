---
id: S0062
aliases: [S0062]
kind: theorem
title: robust linear bounds chi_delta(W_n), chi_delta(D^n_k) at every delta < 1
status: refereed
date: 2026-09-27
round: attacks/round23-capture
uses: [S0004, S0040]
proofs: [attacks/round23-capture/08-k1-calibration.md, writeup/wstate/main.tex]
referees: [attacks/round23-capture/16-referee-08.md]
tags: [W-state, Dicke, capture, lower-bound]
statement_sha: a216f608b375695e
---

## Statement

For every $\delta<1$: $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3}$ and $\chi_\delta(D^n_k)\ge(1-\delta^2)\,n/(32k^2)$.

## Description

Round-23 route 08 ($k=1$ calibration), refereed by 16 (high priority, including the claimed refutations in the papers). The W paper has been updated with it; Dicke paper edits are pending (`19-paper-edits.md` Part II). Approximate rank at constant $\delta$ is linear on both families: the capture programme must use the layer's higher-order structure to go beyond.

## Evidence

`attacks/round23-capture/REPORT.md` (Round-23 net result).

## History

- 2026-10-02 card created (backfill of round 23).
