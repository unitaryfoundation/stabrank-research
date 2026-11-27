---
id: S38471
aliases: [S38471]
kind: theorem
title: profile barrier at all heights (corrects S38294) - r*_1 = ceil(m/2), r*_j = A + jB, A = ceil(m^(4/3+kappa)), B = ceil(m^(4/3-kappa/2)) satisfies monotonicity, submultiplicativity, product, merging and the additive product descent at every height, stagnates from height 2 and stays below m^2 up to height sqrt(m)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S36660, S37385, S38290, S38470]
assumes: []
concludes: []
related: [S38294, S38190, S38296, S38297, S38299, S38018, S37700, S37701]
proofs: [attacks/round58-tower-growth/07-referee-02.md]
referees: []
superseded_by:
tags: [W-state, tower, barrier, cross-height, product-descent]
lean:
statement_sha: e3dadf70b70966ff
---

## Statement

Let $0<\kappa<\frac12$. There is $m_1(\kappa)$ such that, for $m\ge m_1(\kappa)$, with $A_m=\lceil m^{4/3+\kappa}\rceil$, $B_m=\lceil m^{4/3-\kappa/2}\rceil$, $r^*_0(m)=1$, $r^*_1(m)=\lceil m/2\rceil$ and $r^*_j(m)=A_m+jB_m$ for $j\ge2$, the following hold for all integers $i,j\ge0$, $k\ge1$ and $m'\ge m\ge m_1(\kappa)$ (write $r^*_j=r^*_j(m)$):
(P2) $r^*_{j+1}\ge r^*_j$ and $r^*_j(m)\le r^*_j(m')$; (P3) $r^*_{i+j}\le r^*_ir^*_j$; (P4) $r^*_j\le\lceil m/2\rceil^j$;
(P5) $r^*_{j+1}\ge r^*_j+\lfloor m/4\rfloor(k_j+1)$, where $k_j$ is the integer $k$ of [[S38470]] computed with $g=r^*_j$ and $K=r^*_{j+1}$, and $r^*_{j+1}\ge(m^2r^*_j)^{2/5}$;
(P6) $r^*_{j+1}-r^*_j\ge m^{4/3-\kappa/2}$ for $j\ge1$; (P7) $r^*_{kj}(m)\le r^*_j(m^k)$; (P8) $r^*_j\ge m^{4/3+\kappa}$ for $j\ge2$.
Moreover $r^*_{j+\ell}\le(1+2\ell m^{-3\kappa/2})\,r^*_j$ for all $j\ge2$, $\ell\ge0$; $r^*_j\le3m^{4/3+\kappa}$ for $j\le m^{3\kappa/2}$; and $r^*_j<m^2$ for $j\le\sqrt m$.

## Description

Corrects [[S38294]], whose Statement claims $r^*_j\le2m^{4/3+\kappa}$ for $j\le J_m=\lfloor m^{3\kappa/2}\rfloor$; that fails at $j=J_m$ by up to $m^{3\kappa/2}+1$ (e.g. $\kappa=\frac13$, $m=t^2$, $t$ not a cube). The profile is now defined at every height, so it models the relations on the whole tower, not only on $[0,J_m]$.

The true values $r_j(m)=\chi(W_m^{\otimes j})$ satisfy (P1) $r_0=1$, $r_1=\lceil m/2\rceil$ ([[S0030]]), (P2)-(P5) (contractions, tensor products, [[S38470]], [[S37700]]), (P7) (merging, [[S38290]](c)) and the fixed-layer lower bounds ($r_2\ge m^{6/5-o(1)}$ [[S37385]], $r_k\ge m^{e_k-o(1)}$, $e_k<\frac43$, S37701), which (P8) dominates; (P6) is a class of hypothetical additive laws. Every bound derived from per-step (P5) and (P2) across heights, in particular the summed descent [[S38296]] ($r_J\ge(Jm^2)^{2/3-o(1)}$), holds for $r^*$ automatically.

Consequences. For every $\delta>0$ and large $m$, $r^*$ violates TG$'$ ([[S38190]]) at every height $j\ge2$; it violates TG$''$ ([[S38297]]) and PG ([[S38299]]) whenever $\theta<\frac{3\kappa}2$; and $r^*_J<m^2$ for all $J\le\sqrt m$. Hence no argument combining these relations gives $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ at any height $J(m)\le\sqrt m$, i.e. the hypothesis of the height lemma [[S38018]] for any $\epsilon>0$, $\eta<\frac12$: a proof needs a new lower-bound inequality (coupling heights, or a better per-step law). Scope: values at $m\ge m_1$ only (relations importing small-block towers, such as $r_j(m)\ge\chi(W_3^{\otimes j\lfloor\log_3m\rfloor})$, involve unknown quantities); (P5) uses $\Lambda(K)\ge12\sqrt{2K}$ ([[S36660]]; the forms of S36750 and S36900 also satisfy it). Since the descent never adds more than $\frac{m^2}8$ per block for any threshold, a profile of the same kind at a level in $(m^2,m^{2+\epsilon})$ defeats every additive law (referee file §1.3(e)).

Proof: arithmetic for large $m$, written out line by line in the referee file §1.3(b),(d); (P5) via $k_j<\frac m{8\Lambda(K)}$ when $k_j\ge1$, so $\lfloor\frac m4\rfloor(k_j+1)<\frac m4+\frac{m^2}{543\sqrt K}\le B_m$ for $j\ge2$.

## Evidence

`attacks/round58-tower-growth/07-referee-02.md`, §1.3; original barrier `attacks/round58-tower-growth/02-tower-across-heights.md`, §1.4.

## History

- 2026-11-23 created in round 58 by the referee of line 02 (file 07), superseding [[S38294]] (false size clause; extension to all heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
