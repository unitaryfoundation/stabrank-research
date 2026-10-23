---
id: S0354
aliases: [S0354]
kind: theorem
title: "exact chi(D^n_5) >= n^(2+eps) gives chi(T^m) = Omega(m^(2+eps)), the goal"
status: refereed
priority: normal
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0303]
assumes: [S0045]
concludes: [S0023]
related: [S0302, S0043, S0352]
proofs: [writeup/series/01_transfer.tex]
referees: [attacks/round29-depth/09-referee-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [Dicke, transfer, T-state, exact, reduction]
lean:
statement_sha: f798ea3f85447175
---

## Statement

If there is $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$ ([[S0045]]), then $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$, hence $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$, which is the exact form of [[S0023]].

## Description

Reduction card for the working goal. Proof: [[S0303]] at $k=5$, $\alpha=2+\epsilon$ (that is, $m=4(n-h(n))$ in the exact transfer [[S0302]] and monotonicity of $\chi(T^{\otimes m})$ in $m$). Before this card the implication was prose in the Descriptions of [[S0043]] and [[S0045]].

## Evidence

`writeup/series/01_transfer.tex` (Theorem 1, Corollary 2, item 1).

## History

- 2026-10-03 card created; instance of S0303.
