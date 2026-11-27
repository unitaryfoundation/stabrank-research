---
id: S37021
aliases: [S37021]
kind: theorem
title: second layer n log n - gamma(m,m) at least (1/8-o(1)) m log_6 m and chi(D^n_2) at least (1/16-o(1)) n log_6 n
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S37020, S36660, S35821, S36372, S0030, S0320]
assumes: []
concludes: []
related: [S36782, S36781, S36823, S1125, S0338, S0339, S36960]
proofs: [attacks/round55-beyond-linear/17-polynomial-closure.md]
referees: [attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md]
superseded_by:
tags: [W-state, product, Dicke, superlinear, lower-bound, NORM-BASED, second-layer]
lean:
statement_sha: c7d000979b1c0ef9
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $\Lambda$ as in S36660. If $m\ge2$, $K^*=\gamma(m,m)$ and the integer $s\ge1$ satisfies $\frac{m^2}{16K^*}-\frac12\ge(2\Lambda(K^*)+2\log_2s+3)\,s\,6^s$, then $K^*\ge\frac{(s+1)m}4$. Consequently $\gamma(m,m)\ge(\frac18-o(1))\,m\log_6m$ and $\chi(D^n_2)\ge(\frac1{16}-o(1))\,n\log_6n$ as $m,n\to\infty$.

## Description

The descent of S36782 (optimal decompositions at each stage, top term, block reach $p_i\ge\frac{m^2}{16K^*}-\frac12$, R5 move S35821 with $s+1$ fixed terms per two coordinates of one block, at least $m/4$ stages) with the near-cluster closure S36781 replaced by its additive form S37020(b). The choice $s=\lfloor(\frac12-\epsilon)\log_6m\rfloor$ works whenever $K^*<m\log_2m$, because $6^s\le m^{1/2-\epsilon}$ and $\Lambda(K^*)=m^{1/2}2^{O(\sqrt{\log m})}$. Transfer to $D^n_2$ by the projection $\frac12(I-Z_{B_1})$ and monotonicity in $n$. In base 2 the constants are $\frac1{8\log_26}\approx0.048$ and $\frac1{16\log_26}\approx0.024$. Improves S36782 ($n\log n/\log\log n$) by a factor $\log\log n/\log6$; the order is now $n\log n$. Vacuous below $m\approx10^9$. NORM-BASED through Lemma Q (S36820) and S2303(2). Not the milestone S1125: the shell ratio 6 is a constant, see S37023-S37025.

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.2 (Corollary B); descent written out in `attacks/round55-beyond-linear/15-referee-10b.md` Section 1.3.

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
