---
id: S38298
aliases: [S38298]
kind: theorem
title: reduction - TG'' (S38297) implies the goal S0023 through the height lemma S38018; TG' (S38190) implies TG'' with theta = 0 (Description)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S38018]
assumes: [S38297]
concludes: [S0023]
related: [S38190, S38191, S38296, S38299, S38300]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, reduction, layer-induction, cross-height]
lean:
statement_sha: 5b2e3a7413a80839
---

## Statement

[[S38297]] implies [[S0023]].

## Description

Proof. Take $\delta,\epsilon,\theta,m_0$ from [[S38297]], $m\ge m_0$, $\ell=\lceil m^\theta\rceil$, $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$, and $j_i=1+i\ell$ for $0\le i\le s$; for $i<s$, $j_i\le\ell s$. By induction, $\chi(W_m^{\otimes j_i})\ge\min\{(1+\delta)^i\lceil m/2\rceil,m^{2+\epsilon}\}$: the base is [[S0030]], the step is [[S38297]] at $j_i$ with $\min\{(1+\delta)\min\{A,M\},M\}=\min\{(1+\delta)A,M\}$. Since $(1+\delta)^s\ge m^3$ and $\epsilon\le1$, $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ at $J(m)=1+s\ell$. Fix $\eta=\frac12(\theta+\frac\epsilon2)$, so $\theta<\eta<\frac\epsilon2$; then $J(m)\le1+(\frac{3\log_2m}{\log_2(1+\delta)}+1)(m^\theta+1)\le m^\eta$ for large $m$, and the height lemma [[S38018]] gives [[S0023]].

Remark (proved): [[S38190]] implies [[S38297]] with $\theta=0$ and the same $\delta,\epsilon,m_0$. With $\ell=1$, $s=\lceil x\rceil$, $x=\frac{3\log_2m}{\log_2(1+\delta)}$: for $j\le x$ this is TG$'$; the only other $j$ is $j=\lceil x\rceil=\lfloor x\rfloor+1$ when $x\notin\mathbb Z$, where the proof of [[S38191]] already gives $\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, and monotonicity gives the minimum. For $\theta>0$ TG$''$ is weaker still: TG$'$ gives $r_{j+1}\ge\min\{(1+\delta)r_j,M\}$ up to the height where the cap is reached, and monotonicity beyond.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.6 (Proposition 1.6b).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
