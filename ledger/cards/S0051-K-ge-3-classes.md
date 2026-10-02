---
id: S0051
aliases: [S0051]
kind: theorem
title: K >= 3 class theorems (scale-rooted, kernel-free, bounded-rank components)
status: refereed
date: 2026-09-29
round: attacks/round24-k5
uses: [S0040, S0041, S0049]
proofs: [attacks/round24-k5/03-multiplicity.md]
referees: [attacks/round24-k5/08-referee-03.md]
tags: [capture, Dicke, class-theorem]
statement_sha: 31ba1ad37884fb2c
---

## Statement

For any multiplicity $K$, a leakage condition plus 2-adic depth $<2r$ gives $\max(M,M_U)\ge(1-\delta^2)N/(16rD_{k+r-1}(T))$ (03 Thm 4.1). Consequences: scale-rooted families (amplitudes bounded at each piece's own scale, non-expanding rooting) need $\tilde\Omega(n^k)$, superquadratic at $k=5$ for $K\le n^{3/5-\epsilon}$ (Cor 4.3); kernel-free components of size $n^\tau$ with arbitrary conditioning need $n^{5-5\tau}$ (Cor 4.4, with $5K$ in place of $3K$); bounded-rank components need $n^k/\mathrm{polylog}$ (Cor 4.5).

## Description

Referee 08: no Wrong, no Gaps; fixes to Cor 4.4's constant and Cor 4.5's range; Remark 4.7 must be used in flat-cost form (shell cost $\approx\frac83rn^4$). The $K=3$ doubling chain (Prop 3.1) is harmless at each piece's own scale. No transfer (padding). Open: can bounded-multiplicity flats double at constant dimension over $\gg T$ steps while reaching dense layer points?

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 08 on 03).

## History

- 2026-10-02 card created (backfill of round 24).
