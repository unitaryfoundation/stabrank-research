---
id: S38502
aliases: [S38502]
kind: theorem
title: Conj BK* (kill or merge under an admissible map) implies TG-prime with 1 + delta = 1/(1 - delta'), hence the goal S0023 through S38191
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: [S38501]
concludes: [S38190]
related: [S38336, S38503, S38191, S0023]
proofs: [attacks/round58-tower-growth/08-referee-03.md]
referees: []
superseded_by:
tags: [reduction, W-tower, kill, merge]
lean:
statement_sha: e53109521cecd6e1
---

## Statement

If Conjecture S38501 holds with constants $\delta',\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\frac{\delta'}{1-\delta'}$ and the same $\epsilon,m_0$: for all $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. If $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$ the minimum is at most the left side. Otherwise take $T$, $F$ from S38501 and write $W_m^{\otimes(j+1)}=\sum_{t\in T}c_tt$. Then $F(W_m^{\otimes(j+1)})=\sum_tc_tFt$; grouping the nonzero $Ft$ by the ray they lie on, this is a combination of at most $(1-\delta')|T|$ stabilizer states (one representative per ray). Hence $\chi(W_m^{\otimes j})\le\chi(F(W_m^{\otimes(j+1)}))\le(1-\delta')|T|=(1-\delta')\chi(W_m^{\otimes(j+1)})$, i.e. $\chi(W_m^{\otimes(j+1)})\ge\frac1{1-\delta'}\chi(W_m^{\otimes j})=(1+\delta)\chi(W_m^{\otimes j})$. The ranges of $j$, $\epsilon$ and $m$ are those of S38190 verbatim, so TG$'$ holds, and [[S38191]] (refereed in round 57, `attacks/round57-layer-three/16-referee-11.md`) gives [[S0023]]. Same proof as S38336, with kills replaced by kills or merges and $\langle\sigma|_C$ by any stabilizer-preserving map.

## Evidence

`attacks/round58-tower-growth/08-referee-03.md` §1.6 item (3) and §3.

## History

- 2026-11-23 created in round 58 by the referee of line 03 (file 08).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
