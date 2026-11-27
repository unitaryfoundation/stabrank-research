---
id: S38612
aliases: [S38612]
kind: theorem
title: Conj BK*_dim implies Conj BK*_theta for every theta in [0, epsilon/2) with c = delta' and m_0 enlarged in terms of delta'; so BK*_theta is the weaker target
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38602]
assumes: [S38601]
concludes: [S38610]
related: [S38190, S38603, S38611]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [reduction, W-tower, kernel]
lean:
statement_sha: 123ddbe1df38af31
---

## Statement

If Conjecture S38601 holds with constants $\delta',\epsilon,m_0$, then for every $\theta\in[0,\frac\epsilon2)$ Conjecture S38610 holds with constants $\epsilon,\theta$, $c=\delta'$ and $m_0'=\max\{m_0,\lceil2(1+\delta)\rceil,\lceil(1+\delta)^{1/3}\rceil\}$, where $\delta=\frac{\delta'}{1-\delta'}$.

## Description

Proof. Write $r_i=\chi(W_m^{\otimes i})$, $J_0=\frac{3\log_2m}{\log_2(1+\delta)}$, and let $m\ge m_0'$, $1\le j\le\lceil m^\theta\rceil\log_2^2m$, $r_{j+1}<m^{2+\epsilon}$. If $j\le J_0$, the $V,F$ of S38601 work, since $\dim F(V)\le(1-\delta')\dim V\le(1-\delta'm^{-\theta})\dim V$. If $j>J_0$ the case cannot occur: by S38602, TG$'$ holds, so by induction $r_{i+1}\ge\min\{(1+\delta)^ir_1,m^{2+\epsilon}\}$ for $1\le i\le\lfloor J_0\rfloor$ ($\lfloor J_0\rfloor\ge1$ as $m^3\ge1+\delta$). At $i=\lfloor J_0\rfloor$, $(1+\delta)^i\ge m^3/(1+\delta)$ and $r_1=\lceil m/2\rceil$, so $r_{\lfloor J_0\rfloor+1}\ge\min\{\frac{m^4}{2(1+\delta)},m^{2+\epsilon}\}=m^{2+\epsilon}$ because $m^{2-\epsilon}\ge m\ge2(1+\delta)$. Since $r_{i+1}\ge r_i$ for all $i$ (contract one block with $\langle e_1|$), $j\ge\lfloor J_0\rfloor+1$ gives $r_{j+1}\ge m^{2+\epsilon}$, a contradiction.

So the chain BK $\Rightarrow$ BK$^*$ $\Rightarrow$ BK$^*_{\dim}$ $\Rightarrow$ BK$^*_\theta$ $\Rightarrow$ PG$_\theta$ $\Rightarrow$ TG$''$ $\Rightarrow$ S0023 holds (S38503, S38603, this card, S38611, S38300, S38298).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.6.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
