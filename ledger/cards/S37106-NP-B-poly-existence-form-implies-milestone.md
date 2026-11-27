---
id: S37106
aliases: [S37106]
kind: theorem
title: NP-B-poly in existence form with exponent A implies chi(W_m x W_m) >= m^(1+epsilon) and chi(D^n_2) >= n^(1+epsilon) for every epsilon < min(1/7, 1/(A+1))
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S36821, S36660, S35821, S36372]
assumes: [S37105]
concludes: [S1125]
related: [S36822, S36823, S36661, S37101, S37102, S37104]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md, attacks/round55-beyond-linear/11-polynomial-gap.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, reduction, padding, NORM-BASED, milestone]
lean:
statement_sha: 6049a6c5a0aeb2c1
---

## Statement

If S37105 holds with constants $A\ge1$ and $p_*$, then for every $\epsilon$ with $0<\epsilon<\min\{\frac17,\frac1{A+1}\}$ there is $m_0$ such that $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all $m\ge m_0$, and $\chi(D^n_2)\ge n^{1+\epsilon}$ for all sufficiently large $n$.

## Description

Reduction, NORM-BASED through S36821(b) as S36823 is. Proof: the descent inequality of S36823 (Proposition D of `11-polynomial-gap.md`) with one step replaced. At each stage it needs an optimal decomposition, a top term and its block of larger projection; block reach (S36372) gives projection at least $\frac{m^2}{16K}-\frac12$ for every top term of every optimal decomposition at the current shape; the polynomial trichotomy S36821(b) gives (A) or (B) at any top term of any optimal decomposition; the move S35821 needs only optimality. Profile-minimality served only to invoke S36822 against (B). Take instead the decomposition and top term supplied by S37105 at the current shape: (B) fails there, so (A) holds, and the count, the parameter choice $k=\lfloor m^\beta\rfloor$ and the transfer by S0320 are unchanged. Checked against Section 1.5 of `11-polynomial-gap.md`: in Proposition D profile-minimality appears only in the choice of $T_i$ and is used only to exclude (B). Purpose: S37101 closes the LNP0 route to S1125; this card records the weakest padding statement found that still reaches S1125.

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Section 1.5 (Theorem 5); `attacks/round55-beyond-linear/11-polynomial-gap.md`, Section 1.5.

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
