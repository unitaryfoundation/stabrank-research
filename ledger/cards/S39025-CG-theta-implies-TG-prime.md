---
id: S39025
aliases: [S39025]
kind: theorem
title: CG-theta implies TG-prime - the polynomial-cutoff relaxed growth S39024 implies capped W-tower growth S38190 with the same constants, hence S0023 by S38191
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S39024]
concludes: [S38190]
related: [S38646, S38647, S38191, S39026, S39023]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, reduction, relaxed-rank, weight]
lean:
statement_sha: af1b2c6c3d71e779
---

## Statement

If Conjecture S39024 holds with constants $(\theta,\delta,\epsilon,m_0)$, then for all $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$: $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$, i.e. TG$'$ (S38190) holds with $(\delta,\epsilon,m_0)$.

## Description

Proof: an optimal decomposition of $W_m\otimes W_m^{\otimes j}=W_m^{\otimes(j+1)}$ is admissible in the definition of $\rho_r(m;W_m^{\otimes j})$ for every $r$, so $\chi(W_m^{\otimes(j+1)})\ge\rho_{\lceil m^\theta\rceil}(m;W_m^{\otimes j})$. Same argument as S38647 (CG implies TG$'$). With S38191, S39024 implies the goal S0023.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §2 (Reduction, (ii)).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
