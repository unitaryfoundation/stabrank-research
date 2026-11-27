---
id: S39023
aliases: [S39023]
kind: theorem
title: Weight-local growth from the product descent - the relaxed rank rho_r(m;Psi) is at least twice chi(Psi) whenever chi(Psi) is at most r^(4/3-eta) and r is large, so at j=1 the relaxed W-tower step grows already with identities kept up to weight m^(3/4+eta)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37700, S38646, S38647, S38850, S39024, S39025]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, relaxed-rank, weight, NORM-BASED, calibration]
lean:
statement_sha: acd443c0e3596073
---

## Statement

Let $\rho_r(m;\Psi)$ be as in S38646. For every $\eta>0$ there is $r_\eta$ such that for all integers $r\ge r_\eta$ and $m\ge r$ and every vector $\Psi\ne0$ with $\chi(\Psi)\le r^{4/3-\eta}$:
$$\rho_r(m;\Psi)\ \ge\ \chi(W_r\otimes\Psi)\ \ge\ 2\chi(\Psi).$$

## Description

NORM-BASED (through S37700). First inequality: referee 08 of round 59 (`08-referee-02.md` §1.7, R1): restrict a minimizing family to $r$ units with $\langle0|$ on the others; every string in the sub-block has weight $\le r$, so the image is an exact spanning set for $W_r\otimes\Psi$. Second: S37700 as recorded in the round 57 README, $\chi(\Psi\otimes W_r)\ge(r^2\chi(\Psi))^{2/5-o(1)}$ for every $\Psi$ with $o(1)\to0$ as $r\to\infty$; then $(r^2g)^{2/5-o(1)}/g\ge r^{\frac35\eta-o(1)}\ge2$ for $g\le r^{4/3-\eta}$ and $r$ large. The uniformity of the $o(1)$ in $\Psi$ is taken from S37700's Statement ("for every $\Psi$"), not re-checked here.

Meaning. At $j=1$ ($\Psi=W_m$, $\chi=\lceil m/2\rceil$) the relaxed step grows when the identities are kept up to weight $m^{3/4+\eta}$; this is the only form of S38646's calibration check (8) now available (fixed $r_0$ at $j=1$ is $\lambda(r_0)>\frac12$, open). In the window ($\chi\ge m^{4/3}$) it needs $r\ge m$ and gives nothing beyond S37700. With present tools a cutoff $r=m^\theta$ lowers the reachable rank from $m^{4/3}$ to $m^{4\theta/3}$.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §1.4 (Corollary 8).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
