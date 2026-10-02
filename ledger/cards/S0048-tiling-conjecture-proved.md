---
id: S0048
aliases: [S0048]
kind: theorem
title: tiling theorem (43 Conj 6.5 proved at every k)
status: refereed
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047]
proofs: [attacks/round24-k5/02-schur.md]
referees: [attacks/round24-k5/06-referee-02.md]
tags: [exact, capture, Dicke]
statement_sha: 8a86d3332a9319e8
---

## Statement

Let $\mathbb F_2^n\setminus P$ be covered by $M$ flats, either as a disjoint tiling or in the overlapping parity form ($\mathbf 1_{\mathbb F_2^n\setminus P}=\sum\pm\mathbf 1_{B_i}$). Then $|P\cap\Lambda_k|\le h_U(k)$ as in [[S0047]] with $U$ the union of the flats of dimension below $L=\lceil\log_2|P|\rceil+k$. In particular, $\mathbb F_2^n$ minus a pocket holding a constant fraction of $\Lambda_5$ needs $M=\Omega((n/\log n)^5)$ flats.

## Description

Proof: $\mathbf 1_O=1+\sum_{\mathrm{big}}\mathbf 1_{B_i}$ lies in $\mathrm{RM}(n-L,n)$, then the closure lemma. Settles round 23's top target (routes 43/49/55/57) with $\alpha=1$; the Schur-power chain ([[S0071]]) becomes a side question. It is a phase-free, exact statement about flats; it does not by itself bound $\chi$ because padding adds overlapping pieces ([[S0050]]).

## Evidence

`attacks/round24-k5/02-schur.md` Thm 3.1, Cor 3.3; `06-referee-02.md`.

## History

- 2026-10-02 card created (backfill of round 24).
