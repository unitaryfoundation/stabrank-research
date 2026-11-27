---
id: S1346
aliases: [S1346]
kind: theorem
title: level counting does not collapse on MOD_3 and majority - log2(4r) >= (c0 sqrt(n) - C0) / 2^floor(D/2) - 2 at depth D
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1340, S4200]
related: [S0060, S0341, S0392, S0620, S1342, S1345, S1348, S1349]
proofs: [attacks/round29-depth/37-orthogonal-targets.md, "literature: Smolensky STOC 1987 and Razborov Mat. Zametki 41 (1987) - every F2 polynomial of degree <= c0 sqrt(n) disagrees with MOD_3 resp. majority on an absolute fraction eps0 of inputs"]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [exact, 2-adic, level-counting, targets, Razborov-Smolensky, round29]
lean:
statement_sha: f6eda341ad5c46da
---

## Statement

There are absolute constants $c_0,C_0>0$ such that for all large $n$: if $f\in\{t_{3,0},\mathrm{maj}_n\}$ is written $f=\sum_{i\le r}c_is_i$ with $c_i\in\mathbb Q(i)^\times$, $s_i$ primitive stabilizer states, and depth $D=-\min_iv_\pi(c_i)$ ($\pi=1+i$), then $\log_2(4r)\ge(c_0\sqrt n-C_0)\,2^{-\lfloor D/2\rfloor}-2$. In particular $r\ge2^{c_0\sqrt n-C_0-4}$ if $D\le1$; every decomposition with $r\le n^C$ terms has $D\ge\log_2n-2\log_2\log_2n-O_C(1)$; and every decomposition of depth $D\le(1-\delta)\log_2n$ has $r\ge2^{c\,n^{\delta/2}}$.

## Description

Sketch, route 37 Proposition 3.1. (1) Item 3 of [[S0346]] holds for every $0/1$ target: its proof (carry lemma, Note 8f) uses only $\bar f=\mathrm{d}_D(\pi^Df)$. So $\bar f$ is an $\mathbb F_2$-sum of $\le(4r)^m$ indicators of intersections of $\le m=2^{\lfloor D/2\rfloor}$ of the sets $A_i,H_i,Q_i,H_i\cap Q_i$, each of the form $\mathbf 1_F\cdot g$ with $F$ a flat and $\deg g\le2m$. (2) Razborov's random product $\prod_{t\le s}(1+\sum_{i\in R_t}\ell_i)$ approximates $\mathbf 1_{\{\ell_1=\dots=\ell_c=0\}}$ with pointwise error $2^{-s}$; with $s=\lceil m\log_2(4r)\rceil+O(1)$ one gets an $\mathbb F_2$-polynomial of degree $\le m\log_2(4r)+2m+O(1)$ agreeing with $\bar f$ outside a fraction $\epsilon_0/2$. (3) Smolensky (STOC 1987) for MOD$_3$ and Razborov (1987) for majority: agreement $1-\epsilon_0$ needs degree $\ge c_0\sqrt n$. Route 37 left this `stated` because Smolensky's constants are quoted and Note 8f (private) is unrefereed; route 40 checked that only the existence of $c_0,\epsilon_0$ is used, and re-derived the one ingredient of Note 8f that is used (the carry lemma, l. 276-301, and the digit identity of a primitive state): item 3 of S0346 holds for every $f\in R^{2^n}$ with $\bar f=\mathrm{red}(f)$, in particular for every $0/1$ target. The number of terms enters through $L\le\sum_{1\le i\le m}\binom{4r}i\le(4r)^m$, so the bound is on $\log r$. The $D\le1$ case is the folklore Razborov-Smolensky lower bound for $\oplus\circ\wedge\circ\oplus$ circuits.

Contrast with the layer: $\rho_2(\mathbf 1_{\Lambda_k})$ is polynomial ([[S0060]]) and at $k=2$ the counting inequalities are met by $r=n/2+O(\log n)$ at depth $2$ (S0346(4)); here the bound is exponential at every fixed depth. Closure is void on these targets ([[S1345]]); T-count is linear ([[S1342]]). The price is the depth bar: superpolynomial conclusions need $D\le(1-\delta)\log_2n$, a logarithmic allowance where the layer route allows $n^{1-2/k-\delta}$ ([[S0620]]). The universal lever cannot supply it, since $A(M)\ge\log_2M$ ([[S0392]]); see [[S1348]].

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 3 (c'), Proposition 3.1 and consequences; `writeup/series/08f_filtration.tex` l. 125-143 and 276-301 (S0346 item 3 and the carry lemma).

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct after fix by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1346). Statement (unbuilt) amended: old "with $s_i$ primitive stabilizer states and depth", new "with $c_i\in\mathbb Q(i)^\times$, $s_i$ primitive stabilizer states, and depth" (depth is defined only for $\mathbb Q(i)$ coefficients). Steps re-derived: S0346 item 3 for every $0/1$ target via the carry lemma; Razborov's random-product approximation; the arithmetic giving $\log_2(4r)\ge(c_0\sqrt n-C_0)2^{-\lfloor D/2\rfloor}-2$ and the three corollaries. Literature-dependent on Smolensky/Razborov (existence of $c_0,\epsilon_0$ only); `proofs` names it. Status set to refereed (from `stated`); effective status is bounded by S0346 (`proved`).
- 2026-10-30 Round 36: uses S0346 item 3 for a general 0/1 target; S4200(3) seals exactly that. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
