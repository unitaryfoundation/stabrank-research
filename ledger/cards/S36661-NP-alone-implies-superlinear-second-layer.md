---
id: S36661
aliases: [S36661]
kind: theorem
title: NP alone implies gamma(m,m)/m -> infinity and chi(D^n_2)/n -> infinity
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S36473, S36660, S35821, S36372]
assumes: []
concludes: []
related: [S36477, S36475, S36474, S1125, S0338, S36476]
proofs: [attacks/round55-beyond-linear/06-referee-01.md, attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/09-referee-UC.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, reduction, rate, padding, NORM-BASED]
lean:
statement_sha: 405216d3b975b164
---

## Statement

If S36476 holds, then $\chi(W_m\otimes W_m)/m\to\infty$ as $m\to\infty$ and $\chi(D^n_2)/n\to\infty$ as $n\to\infty$.

## Description

Reduction: the proof of S36477 with UC (S36475) discharged by S36660. Fix $R$, $k=4R$, suppose $\gamma(m,m)\le Rm$ and descend from $(m,m)$ while both blocks are $\ge\lceil m/2\rceil$, taking at each stage a lexicographically profile-minimal optimal decomposition and a top term with the block of larger projection; block reach (S36372) gives $p_i\ge m/(16R)-\frac12$. In the gap trichotomy S36473 at this $k$: (C) is impossible for large $m$ by S36660(b), since $\lfloor(p_i-1)/3^k\rfloor$ grows linearly in $m$ while $\Lambda(Rm)=(Rm)^{1/2+o(1)}$; (B) is a padding by at most $k-1$ terms of a top term with $p_i\ge p_0(k-1)$, excluded by NP; so (A) holds and S35821 removes $k+1$ terms with two coordinates. After at least $m/4$ stages $\gamma(m,m)\ge\frac m4(4R+1)>Rm$. Transfer to $D^n_2$ by S0320 and monotonicity of $\gamma$. NORM-BASED through S36660 (S2303(2)). Ceiling of the route: the rate is $\frac{k+1}2=O(\log p)$ (factor-3 gap), so even with NP holding for $p_0(r_0)\le3^{\alpha r_0}$, $\alpha<2$, the method gives $\gamma(m,m)\ge(\frac18-o(1))m\log_3m$ and not $n^{1+\epsilon}$; it does not reach S1125. Not a restatement: NP is not implied by any lower bound on $\gamma$ and ranges over all shapes (route file 06, Section 1.7).

## Evidence

`attacks/round55-beyond-linear/06-referee-01.md`, Sections 1.6 (Corollary R2, consequences) and 1.7 (S36477 check); `attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 2 (Reduction).

## History

- 2026-11-22 created in round 55 by referee 06 (of line 01).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); one-sided assumes/concludes moved to related: S36476; refereed by attacks/round55-beyond-linear/09-referee-UC.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
