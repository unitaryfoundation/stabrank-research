---
id: S36477
aliases: [S36477]
kind: theorem
title: UC and NP imply gamma(m,m)/m -> infinity and chi(D^n_2)/n -> infinity
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S36473, S35821, S36372, S36475]
assumes: []
concludes: []
related: [S1125, S0338, S36472, S36474, S36334, S36095, S36476]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, reduction, rate]
lean:
statement_sha: abd2ffd22e6c42f2
---

## Statement

If S36475 (UC) and S36476 (NP) hold, then $\chi(W_m\otimes W_m)/m\to\infty$ and $\chi(D^n_2)/n\to\infty$.

## Description

Reduction. Fix $R$ and $k=4R$, suppose $\gamma(m,m)\le Rm$, and descend from $(m,m)$ while both blocks are $\ge m/2$, taking at each stage a lexicographically profile-minimal optimal decomposition $T_i$ and its top term $t_i$ with block $B_i$ of larger projection; block reach (S36372) gives $p_i\ge m/(16R)-\frac12$. Apply the gap trichotomy S36473 with this $k$: case (B) is a padding by $\le k-1$ terms, excluded by NP for large $m$; case (C) is an instance of UC with $G=G_k=\lfloor(p_i-1)/3^k\rfloor\to\infty$ and fewer than $Rm\le16R^23^k(G_k+2)$ pieces, impossible for large $m$ since $\nu(G)/G\to\infty$; so case (A) holds and S35821 removes $k+1$ terms with two coordinates. After $\ge m/4$ stages, $\gamma(m,m)\ge\frac m4(4R+1)>Rm$. Transfer to $D^n_2$ by S0320. UC alone and NP alone give nothing; their conjunction replaces BM_opt (S36094) and CL_opt (S36333) by one local statement (UC) and one statement about paddings (NP).

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 2 (Reduction).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); hypothesis now a theorem, moved to uses: S36475; one-sided assumes/concludes moved to related: S36476; refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
