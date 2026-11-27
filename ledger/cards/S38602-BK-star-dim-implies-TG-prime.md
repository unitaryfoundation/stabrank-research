---
id: S38602
aliases: [S38602]
kind: theorem
title: Conj BK*_dim (dimension loss of an optimal span under an admissible map) implies TG-prime with 1 + delta = 1/(1 - delta'), hence the goal S0023 through S38191
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600]
assumes: [S38601]
concludes: [S38190]
related: [S38502, S38603, S38191, S0023]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [reduction, W-tower, kernel]
lean:
statement_sha: 8db18ea96175eff8
---

## Statement

If Conjecture S38601 holds with constants $\delta',\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\frac{\delta'}{1-\delta'}$ and the same $\epsilon,m_0$: for all $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. If $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$ the minimum is at most the left side. Otherwise take $V$, $F$ from S38601. By S38600 (linear contraction count), $\chi(W_m^{\otimes j})\le\chi(F W_m^{\otimes(j+1)})\le\dim F(V)\le(1-\delta')\dim V=(1-\delta')\chi(W_m^{\otimes(j+1)})$, so $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$. The ranges are those of S38190 verbatim, and S38191 (refereed in round 57) gives S0023.

Same proof as S38502, with "distinct rays" replaced by "dimension of the image span"; the basis of $F(V)$ is chosen among the stabilizer states $Ft$. Near-optimal spans also work: if $\dim V\le(1+\eta)\chi(W_m^{\otimes(j+1)})$ the conclusion holds with factor $\frac1{(1-\delta')(1+\eta)}$, a gain whenever $\eta<\delta$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.1(a),(d).

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
