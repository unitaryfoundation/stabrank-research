---
id: S38014
aliases: [S38014]
kind: theorem
title: LS implies ESM-infinity - a layered relative sharing law with alpha > 1/2 yields an absolute move-drop law m^(1+eps) at the least layer k with alpha beta_(k-1) > 1
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S37941, S38010]
assumes: [S38011]
concludes: [S38012]
related: [S38013, S0622]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, sharing, reduction, layer-induction]
lean:
statement_sha: e36b9488c224466b
---

## Statement

[[S38011]] implies [[S38012]]. Precisely, if [[S38011]] holds with $\alpha\in(\frac12,1]$, let $\beta_2=1$, $\beta_j=1+\alpha\beta_{j-1}$, and let $k\ge3$ be the least integer with $\alpha\beta_{k-1}>1$; then [[S38012]] holds at this $k$ with $\epsilon=\alpha\beta_{k-1}-1$.

## Description

Proof. $\beta_j\to L=\frac1{1-\alpha}$ increasingly from $\beta_2=1<L$, and $\alpha L>1$ iff $\alpha>\frac12$; so $k$ exists. Start: $\chi(W_m^{\otimes2})\ge\chi(W_m)=\lceil m/2\rceil\ge\frac m2$ (contract one block with $\langle e_1|$; [[S0030]]). [[S38010]](a) with $k_1=2$, $B=\frac12$, $\beta=1$ and S38011 at layers $3,\dots,k-1$ gives $\chi(W_m^{\otimes(k-1)})\ge B_{k-1}m^{\beta_{k-1}}$ for large $m$ (empty range if $k=3$, impossible anyway since $\alpha\beta_2=\alpha\le1$). S38011 at layer $k$ supplies, at every stage $c$, an optimal $T$ and a move with drop $\ge c_0r\chi(W_m^{\otimes(k-1)})^\alpha\ge c_0B_{k-1}^\alpha\,r\,m^{\alpha\beta_{k-1}}$, which is S38012 with constant $c_0B_{k-1}^\alpha$ and $\epsilon=\alpha\beta_{k-1}-1>0$.

Using the refereed second layer ([[S37385]], $\beta_2=\frac65-\delta$) lowers the decisive layer; e.g. $\alpha=0.6$: $k=5$ from $\beta_2=1$, $k=4$ from $\beta_2=\frac65-\delta$, small $\delta$.

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.2.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
