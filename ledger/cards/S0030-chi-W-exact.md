---
id: S0030
aliases: [S0030]
kind: theorem
title: chi(W_n) = ceil(n/2)
status: refereed
date: 2026-09-08
round: attacks/round3-W
uses: [S0001, S0004, S0031]
proofs: [attacks/round3-W/01-restriction-linear.md, writeup/wstate/main.tex]
referees: [attacks/round3-W/REPORT.md]
tags: [W-state, exact-values, lower-bound]
statement_sha: 2f79b8a6474af6eb
---

## Statement

$\chi(W_n)=\lceil n/2\rceil$ for every $n\ge1$.

## Description

Lower bound from the projection–separation lemma [[S0031]] and Lemma B ($\Pi_{\pm Q}$ applied to $g_n=\mathbf 1_{E_n\cup\{0\}}$ followed by one coordinate restriction leaves $g_{n-2}$), giving $\chi(g_n)\ge\min(n+1,\chi(g_{n-2})+1)$; upper bound by blocking into blocks of four with a first block of three. Linearity-blind arguments cap at $2\lceil\log_2n\rceil$ here, so the lemma's single use of linearity is essential. Verified by coordinator, W2, W3 and exhaustively for $n\le7$.

## Evidence

`attacks/round3-W/REPORT.md`; paper `writeup/wstate/main.tex` (Thm 1).

## History

- 2026-10-02 card created (seed).
