---
id: S38410
aliases: [S38410]
kind: theorem
title: IR_m (S38256) with constants delta, eps, m0 implies TG (S38019) and TG' (S38190) with delta, eps and max(m0, 3); corrects S38257
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38255]
assumes: [S38256]
concludes: [S38019, S38190]
related: [S38257, S38191, S38020, S0023, S38411, S38412]
proofs: [attacks/round58-tower-growth/05-referee-01.md]
referees: []
superseded_by:
tags: [W-state, tower, reduction, re-signing, incoherence]
lean:
statement_sha: 770683e5e697cf48
---

## Statement

If Conjecture S38256 holds with constants $\delta>0$, $\epsilon\in(0,1]$, $m_0$, then for every integer $m\ge\max(m_0,3)$ and every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$: (a) if $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ then $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$; (b) $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$. In particular S38256 implies S38019 and S38190.

## Description

Corrects S38257, whose Statement keeps "the same $m_0$": that is false when $m_0\le2$, since at $m=2$ the state $W_2$ is a stabilizer state (TG$'$ fails there) while S38256 holds at $m=2$ for $\delta<\frac15$. Proof: (a) if it fails, put $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)<m^{2+\epsilon}$, $K=\chi(W_m\otimes\Psi)<(1+\delta)g$; S38255 ($m\ge3$) gives a $\mathcal G$-reduced re-signing family of width $m$ with $K$ members on which every Pauli is coherent at every pair on at most $5(K-g)<5\delta g$ members, contradicting S38256 at $(m,j)$. (b) If (b) fails then $g\le K<m^{2+\epsilon}$ (contract the new block with $\langle e_1|$) and $K<(1+\delta)g$, so (a) fails.

Remark: (a) is TG itself, so S38256 inherits TG's crossing-step artifact (referee of round 57, file 16, §1.3); the weaker S38411 suffices for TG$'$ (S38412).

## Evidence

`attacks/round58-tower-growth/05-referee-01.md`, §1.5 and §1.6; original reduction in `01-near-full-rigidity.md`, §2.1 (Corollary).

## History

- 2026-11-23 created in round 58 by the referee of line 01 (file 05), superseding S38257.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
