---
id: S0058
aliases: [S0058]
kind: theorem
title: cell closure (route 09): n^(5/2) class and the exact depth certificate
status: refereed
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047, S0049]
proofs: [attacks/round24-k5/09-ladders.md]
tags: [exact, capture, class-theorem]
referees: [attacks/round37-referee/referee-R22.md]
statement_sha: 03e52381595636e8
---

## Statement

(Lemma 2.1, Thm 2.2) Every small phase cell has an exact $\mathbb Z[i]$ inclusion–exclusion identity equal to $4^{|J|-1}\mathbf 1_\alpha$ off $U$, built from high Clifford pieces; with 02 Lemmas 5.1–5.2 this gives $N\mathrm{cap}\le3+6r\sum_uD_{k+r-1}(t_u)$, $r=2K_\Lambda-1$. (Cor 2.3) If $K_\Lambda\le c\log n/\log\log n$ and $M_{\ge3}\le n^{5-2c-\eta}$ then $M\ge n^{5/2-c-o(1)}$. (Thm 2.4 / Cor 2.5, exact) layer points are certified by local 2-adic depth: a cheap exact decomposition needs either $\ge n^{4+2\epsilon+\eta}$ low triple intersections or $N/2$ layer points each covered by $\gtrsim\log n/\log\log n$ locally deep high pieces.

## Description

Plausible, unrefereed (the user paused the round before a referee was launched). To check: that the dropped low terms vanish off $U$, and that 02 Lemma 5.2 extends to $\mathbb Z[i]_{(1+i)}$ coefficients. Also Lemma 1.1 (pure merging ladders cannot double at constant dimension) and Prop 1.2 (growth 1 gives leakage $\Gamma\ge2^{(L-b-1)/2}$ at $K=3$, so no $K\ge3$ class theorem from $\Gamma$ alone).

## Evidence

`attacks/round24-k5/09-ladders.md`; `REPORT.md` (Route 09 hand-back).

## History

- 2026-10-02 card created (backfill of round 24); awaiting referee.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Minor. Lemma 2.1, Thm 2.2, Cor 2.3, Thm 2.4, Cor 2.5 rederived, with 02 Lemmas 5.1-5.2 over $\mathbb Z[i]_{(1+i)}$. Text needs Setting 2.0 and the $T'$ hypothesis; "locally deep" means depth among $J(y)$, not per piece. |
