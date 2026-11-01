---
id: S4530
aliases: [S4530]
kind: question
title: Q - is the peak kernel of every span of s full-support phases at most s squared
status: refuted
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4460]
assumes: []
concludes: []
related: [S4461, S4464, S4465, S4492, S2303, S3444]
proofs: []
referees: []
superseded_by: S0067
tags: [question, full-support, peak-kernel]
lean:
statement_sha: dd128a07a67bceb7
---

## Statement

Is $K_V\le s^2$ for every span $V$ of $s$ full-support phases, with $K_V$ the peak kernel of [[S4460]]?

## Description

A yes gives $\mathrm{fs}(|0^n\rangle)\ge2^{n/2}$, because $\delta_0\in V$ forces $K_V=2^n$. It is exact on down-sets of product phases (S4464), and S4492 and the tower attain it. Any bound $K_V\le2^{s^{1/2-\epsilon}}$ already gives $\mathrm{fs}(|0^n\rangle)\ge n^{2+\epsilon'}$. S4461 shows $\lambda_{\min}$ cannot be the tool. A first target is $K_V=O(s)$ on Sidon spectra, and the tower model $G_{ab}=(-\frac12)^{|a+b|}$ for arbitrary subsets.

## Evidence

`attacks/round39-fullsupport/L02-report.md`, `attacks/round39-fullsupport/L01-report.md`.

Refuted in round 39: S4532 is a counterexample, with $s=7$ and $K_V=64$.

Refuted in round 39: the counterexample is in `attacks/round39-fullsupport/`, under this card.

## History

- 2026-10-31 created in round 39 by the coordinator from the next steps of lines L01 and L02.
- 2026-10-31 False: S4532 has $s=7$, $K_V=64>49$. The question it should have been is the exponent $\sigma$ of S0067.
