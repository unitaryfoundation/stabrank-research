---
id: S38291
aliases: [S38291]
kind: theorem
title: cross-height relations of the W tower - r_kj(m) <= r_j(m^k), r_(j+1)(m) <= chi(W_m^(x)(j-1) tensor W_(m^2)), r_3(m) <= gamma(m, m^2), r_(j+1)(m) >= chi(W_m^(x)j tensor W_a^(x)floor(log_a m)); the height-three route needs gamma(a, a^2) >= a^(2+eps)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0301, S38290]
assumes: []
concludes: []
related: [S38190, S38192, S0350, S38018, S37700, S38293]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, merging, cross-height, unbalanced-product]
lean:
statement_sha: a9d44ecc2f1f2d0f
---

## Statement

Let $r_j(m)=\chi(W_m^{\otimes j})$ and $\gamma(a,b)=\chi(W_a\otimes W_b)$. For all integers $m,j,k\ge1$ and $a\ge2$:
(i) $r_{kj}(m)\le r_j(m^k)$;
(ii) $r_{j+1}(m)\le\chi(W_m^{\otimes(j-1)}\otimes W_{m^2})$ for $j\ge1$; in particular $r_3(m)\le\gamma(m,m^2)$;
(iii) $r_{j+1}(m)\ge\chi(W_m^{\otimes j}\otimes W_a^{\otimes\lfloor\log_am\rfloor})$, and $r_j(m)\ge\chi(W_3^{\otimes j\lfloor\log_3m\rfloor})$.
Consequently, if $r_3(m)\ge m^{2+\epsilon}$ for all large $m$, then $\gamma(m,m^2)\ge m^{2+\epsilon}$ for all large $m$; and if $r_{j+1}(m)\ge(1+\delta)r_j(m)$ then $\chi(W_m^{\otimes(j-1)}\otimes W_{m^2})\ge(1+\delta)\chi(W_m^{\otimes(j-1)}\otimes W_m)$.

## Description

All items are [[S38290]](c) applied block by block, the other blocks forming the base. Direction: (i), (ii) and the second half of (iii) bound towers above by other unknowns; (iii) bounds a tower step below by a mixed tower that is itself unknown. None is a lower bound for a tower step in terms of known quantities, which is why cross-height propagation does not follow (see [[S38294]]).

Relation to [[S0350]]. The hypothesis $r_3(m)\ge m^{2+\epsilon}$ of the height-three route ([[S38192]], cited from the restatement check of [[S38190]]) forces $\gamma(a,b)\ge b^{1+\epsilon/2}$ at $b=a^2$, a superlinear unbalanced product (and, through $\gamma(a,b)\le\chi(D^{a+b}_2)$, $\chi(D^n_2)\ge n^{1+\epsilon/2-o(1)}$). The lower bounds known to line 02 for $\gamma(a,a^2)$ are $a^{2-o(1)}$ ($\lceil b/2\rceil$, and [[S37700]] with base $W_a$ and block $W_{a^2}$), so "early absorption" $\gamma(a,a^2)\le a^{2+o(1)}$ is consistent with them and would kill the height-three route (not TG$'$). [[S0350]] concerns $b\to\infty$ at fixed $a$; neither statement implies the other. The bound $r_J\le\gamma(m^i,m^{J-i})$ is vacuous against $m^{2+\epsilon}$ for $J\ge4$. Last clause: TG$'$ at a step below the cap forces block-size growth from $m$ to $m^2$; a proof that $M\mapsto\chi(W_m^{\otimes(j-1)}\otimes W_M)$ is nearly flat on $[m,m^2]$ would refute TG$'$ there. The map $M\mapsto\chi(\Psi\otimes W_M)$ is nondecreasing and subadditive for every $\Psi$, with slope in $[\frac12,\frac{\chi(\Psi)}2]$.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.2 and §1.3(a), (b).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
