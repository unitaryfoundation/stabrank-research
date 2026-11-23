---
id: S38940
aliases: [S38940]
kind: definition
title: imitation rank iota_r(m) - least stabilizer rank of a vector on m qubits that agrees with W_m at every x of Hamming weight at most r
status: stated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38645, S38646, S38941, S38942, S38945, S38947]
proofs: []
referees: []
superseded_by:
tags: [W-state, imitation-rank, weight, relaxed-rank, definition]
lean:
statement_sha: 4ecaf3f2b0b52739
---

## Statement

For integers $r,m\ge1$ let $B_r=\{x\in\mathbb F_2^m:|x|\le r\}$ and
$$\iota_r(m)=\min\{\chi(\varphi):\ \varphi\in\mathbb C^{2^m},\ \langle x|\varphi\rangle=\langle x|W_m\rangle\ \text{for every }x\in B_r\}.$$
A vector $\varphi$ with this property is an $r$-imitator of $W_m$; its values at weights $>r$ are unconstrained.

## Description

The single-block version of the relaxed rank $\rho_r(m;\Psi)$ of S38646: $\rho_r(m;|0\rangle)=\iota_r(m)$ (S38942). Introduced as the "main risk" of Conj CG in round 59 line 02. Values: $\iota_1=\iota_2=1$ (odd-coset state), $\iota_3=\iota_4=2$ ($f_4$, referee 08 R2-R3), $\iota_r(m)=\lceil m/2\rceil$ for $m\le r$ (S0030), $\iota_5(m)\to\infty$ with $\iota_5(m)>\frac14\log_2\log_2m-2$ (S38945).

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.0; `attacks/round59-bk-star/02-entangled-regime.md` §2 check (7).

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
