---
id: S39408
aliases: [S39408]
kind: theorem
title: reduction - QUP_gamma (S39404) and CMP_stall (S39407) imply TG-prime (S38190), hence the goal S0023 through S38191
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39400, S39401]
assumes: [S39404, S39407]
concludes: [S38190]
related: [S38191, S38721, S39406, S38253, S38299, S39260]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [reduction, W-tower, stall, uncertainty-principle, round60]
lean:
statement_sha: 4441a2a58aae1e59
---

## Statement

If [[S39404]] holds with some $\gamma<\frac12$, $C$, and [[S39407]] holds with constants $\delta,\epsilon_1$, then for every $\epsilon\in(0,\epsilon_1]$ with $(2+\epsilon)\gamma<1$ there is $m_0'$ such that the inequality of [[S38190]] holds with constants $(\delta,\epsilon,m_0')$. In particular S38190 holds, and with it [[S0023]] (through [[S38191]]).

## Description

Proof. Fix such $\epsilon$ and take $\zeta,m_0$ from S39407. Choose $m_0'\ge m_0$ such that $C\,m^{(2+\epsilon+\zeta(m))\gamma}+1<m$ for all $m\ge m_0'$. Suppose $(m,j)$ with $m\ge m_0'$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ violated the inequality of S38190. Then it is a stall step, and S39407 gives an optimal $T$, $|T|=\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, and a domain $D$. By [[S39401]], $\mathrm{ph}_D\le K^D_{\rm eff}$ and $\mathrm{def}_D<A(\mathrm{ph}_D)+1$, and by S39404, $A(s)\le Cs^\gamma$. So
$$m\le\mathrm{def}_D<C\,(m^{\zeta(m)}|T|)^\gamma+1<C\,m^{(2+\epsilon+\zeta(m))\gamma}+1<m,$$
a contradiction. Hence no stall steps exist for $m\ge m_0'$, which is S38190 with $(\delta,\epsilon,m_0')$.

Remarks. This is the relative form; it is global (deficit read over all $j+1$ blocks), because per-block forms stop below $m^2$ (the per-block cap; with QUP alone the bottom of the window moves only to $m^{2/(1+\gamma)}$, `01-formulation.md` §1.5, SKETCH). The same chain at stalls of factor $1+cm^{-\theta}$ gives PG$_\theta$ ([[S38299]]) from the corresponding compression (SKETCH, not carded). At $\gamma=\frac12$ the chain fails: the cap [[S38253]](ii).

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.7.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).
