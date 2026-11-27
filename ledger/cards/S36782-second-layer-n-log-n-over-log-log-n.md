---
id: S36782
aliases: [S36782]
kind: theorem
title: second layer beyond linear - gamma(m,m) >= (1/8 - o(1)) m log m / log log m, so gamma(m,m)/m -> infinity and chi(D^n_2) >= (1/16 - o(1)) n log n / log log n, without NP
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S35821, S36372, S36781]
assumes: []
concludes: []
related: [S36661, S36477, S36476, S36472, S36823, S1125, S0338, S36171]
proofs: [attacks/round55-beyond-linear/10-no-padding.md]
referees: [attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, descent, rate, superlinear, NORM-BASED]
lean:
statement_sha: f0f3114fe71a07fb
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $\Lambda$ as in S36660. For $m\ge2$ and every integer $s\ge1$ with $\frac{m^2}{16\gamma(m,m)}-\frac12\ge(4s+2\Lambda(\gamma(m,m))+2)(8s+2)^s$ one has $\gamma(m,m)\ge\frac{(s+1)m}4$. Consequently $\gamma(m,m)/m\to\infty$, $\gamma(m,m)\ge(\frac18-o(1))\,m\log_2m/\log_2\log_2m$, and $\chi(D^n_2)\ge(\frac1{16}-o(1))\,n\log_2n/\log_2\log_2n$ as $m,n\to\infty$.

## Description

The round-55 target, unconditionally (modulo S36660 through S36781). Descent of S36472/S36661: at each of $\ge m/4$ stages take an optimal decomposition at a shape in $[\lceil m/2\rceil,m]^2$; block reach (S36372) gives a top term with block projection $\ge m^2/(16\gamma(m,m))-\frac12$; S36781 gives a Pauli with two ones in that block fixing $s+1$ terms; the move S35821 removes them with two coordinates; telescope. Unbounded ratio: $s=4R$ against $\gamma\le Rm$, since $\Lambda(Rm)=m^{1/2+o(1)}$. Rate: $s\approx(\frac12-\epsilon)\log m/\log\log m$ when $\gamma(m,m)<m\log m$. Transfer to $D^n_2$ by S0320 and $\langle0|$-monotonicity. Supersedes the need for NP (S36476) and NP$^B$ (S36822): the gap trichotomy S36473 is not used. Does not reach S1125: the threshold of S36781 is $s^{O(s)}\sqrt K$; a threshold $s^AK^{1/2+\alpha}$ with $\alpha<\frac12$ ("polynomial closure", route file Section 2) would give $n^{1+\epsilon}$; the configuration to exclude is a dilating cleaning chain (Lagrangian distances growing by a factor $\approx s$ per step). NORM-BASED via S2303(2). Novelty against the literature for $D^n_2$ not checked (no web); published bounds in the project's memo concern $\chi(T^n)$.

## Evidence

`attacks/round55-beyond-linear/10-no-padding.md`, Section 1.3 (Corollary 3) and Section 2.

## History

- 2026-11-22 created in round 55 by line 10.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
