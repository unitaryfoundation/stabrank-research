---
id: S0040
aliases: [S0040]
kind: definition
title: capture cap_M, approximate rank chi_delta, fidelity F
status: stated
date: 2026-09-27
round: attacks/round23-capture
uses: [S0001]
tags: [definition, capture]
statement_sha: bdc22956e75ba812
---

## Statement

For a unit vector $\psi$ and $M\ge1$, $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer states, $P_S$ the orthogonal projector onto $\mathrm{span}\,S$. The approximate stabilizer rank is $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, and the stabilizer fidelity is $F(\psi)=\mathrm{cap}_1(\psi)$.

## Description

The capture form of approximate rank used throughout rounds 23–24. $\mathrm{cap}_M\le MF$ holds iff the $M$ states are orthonormal; the ratio $\mathrm{cap}_M/(MF)$ is the amplification. Kerdock-dual clusters amplify by $N^2$ on flats, so the central question is whether that can happen on the layer $\Lambda_k$ ([[S0044]]).

## Evidence

`attacks/round23-capture/README.md` (Target).

## History

- 2026-10-02 card created (backfill of round 23).
