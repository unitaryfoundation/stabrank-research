---
id: S39265
aliases: [S39265]
kind: theorem
title: re-rooted descent - gamma(m,M) >= (1+delta) ceil(M/2) for all M <= m^2 2^(-C0 sqrt(log m)) (1+delta)^(-5); UTG holds at single-block bases up to rank m^(2-o(1))
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030, S0301, S38760, S39260]
assumes: []
concludes: []
related: [S39261, S39266, S0338, S0350, S37385]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-product, gamma, descent, uniformity, NORM-BASED]
lean:
statement_sha: 7dd599dbf34af377
---

## Statement

There is an absolute constant $C_0$, and for every $\delta>0$ an $m_1(\delta)$, such that for all integers $m\ge m_1$ and $M\ge1$ with $M\le m^2\,2^{-C_0\sqrt{\log m}}(1+\delta)^{-5}$,
$$\gamma(m,M)=\chi(W_m\otimes W_M)\ \ge\ (1+\delta)\lceil M/2\rceil .$$
Moreover $\gamma(m,M)\ge\min\{\frac{Mm}8,\ (M^2m)^{2/5}2^{-C_0\sqrt{\log(mM)}}\}$ for all $M\ge m\ge8$.

## Description

Run the composite descent along the *larger* block.
- For $M<m$ the claim is [[S39260]] with $\Psi=W_M$, since $\lceil M/2\rceil\le\frac m2$.
- For $M\ge m$, let $T$ be optimal, $K=|T|$, and $g'=\lceil m/2\rceil$ ([[S0030]]).
  - If $K>\frac{Mg'}4$, then $K\ge(1+\delta)M$ for $m\ge8(1+\delta)$.
  - Otherwise [[S38760]], with new block $W_M$ and base $W_m$, kills at least $\frac{M^2g'}{32KD'_K}\le K$ terms. Here $D'_K=K^{1/2}2^{O(\sqrt{\log(KM)})}$. So $K^2D'_K\ge\frac{M^2m}{64}$.
  - If $K<(1+\delta)\lceil M/2\rceil$, this gives $M>m^22^{-2C_1\sqrt{\log M}-12}(1+\delta)^{-5}$, which contradicts the hypothesis once $C_0\ge3C_1+1$ and $m\ge m_1$.

Consequences.
- UTG ([[S39261]]) at the base $\Psi=W_M$ ($\chi=\lceil M/2\rceil$, [[S0030]]) is proved except in the sliver $\lceil M/2\rceil\in[m^22^{-C_0'\sqrt{\log m}},m^{2+\epsilon})$.
- At $M=m^2$ the bound is $M^{1-o(1)}$, short of $\frac{1+\delta}2M$ only by a subpolynomial factor.
- The general bound improves the standard descent $(m^2M)^{2/5}$ whenever $M>m$.
- In a tower all blocks have the same size, so re-rooting gives nothing new there.

NORM-BASED, through S38760 (Theorem CC, [[S36820]], [[S2303]](2)).

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.5 (Theorem 4).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
