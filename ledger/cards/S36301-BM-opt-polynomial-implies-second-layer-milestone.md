---
id: S36301
aliases: [S36301]
kind: theorem
title: reduction, BM for optimal decompositions with polynomial constants (S36300) implies the second-layer milestone chi(D^n_2) >= n^(1+eps)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S0318, S0320, S35821]
assumes: [S36300]
concludes: [S1125]
related: [S36094, S36095, S35825, S35823, S36092]
proofs: [attacks/round54-second-layer/16-referee-10.md, attacks/round54-second-layer/10-bounded-multiplicity.md, attacks/round54-second-layer/06-referee-02.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, reduction, W-state, product, optimal-decomposition]
lean:
statement_sha: fa956c2bbdfaee1c
---

## Statement

Assume [[S36300]] with constants $\delta,C,A$. Then for every $\epsilon<\delta/(A+3)$ there is $n_0$ with $\chi(D^n_2)\ge n^{1+\epsilon}$ for all $n\ge n_0$; that is, [[S1125]] holds.

## Description

The second part of [[S36095]], split off because S36095's hypothesis [[S36094]] fixes no growth of its constants and so does not imply S1125. Proof (written in full in referee file 16, Section 1.6): fix $r,m$, put $C'_r=(C(r+1)^A+1)(r+3)^2/2$, $E_r=C'_rm^{1-\delta}+2$ and $\Phi_r(a,b)=\frac12\max(a,b)+\frac{r+2}2(\min(a,b)-E_r)$, and show $\gamma(a,b)=\chi(W_a\otimes W_b)\ge\Phi_r(a,b)$ for $1\le a,b\le m$ by induction on $a+b$. Base $\min\le E_r$: $\Phi_r\le\frac12\max\le\gamma$ ([[S0318]]). Otherwise, in an optimal decomposition below $\Phi_r$, block reach ($\sum_t(d_t+1)\ge\max\cdot\lceil\min/2\rceil$, line 02 Lemma 5) forces a term of dimension $>C(r+1)^AK^{1-\delta}$; S36300 gives a Pauli of $X$-weight $\ge3$ fixing $r+2$ terms; its $X$-part has two ones in one block, and [[S35821]] gives $\gamma(a,b)\ge r+2+\gamma(a',b')$ with two coordinates of that block removed; the potential drops by at most $r+2$. So $\gamma(m,m)\ge\frac{r+3}2m-C''(r+3)^{A+3}m^{1-\delta}$; with $r=\lfloor m^{\delta/(A+3)}\rfloor$ this is $\ge\frac r4m$ for large $m$, and $\chi(D^n_2)\ge\gamma(\lfloor n/2\rfloor,\lfloor n/2\rfloor)$ ([[S0320]], monotonicity of $\gamma$) gives $\chi(D^n_2)\ge c\,n^{1+\delta/(A+3)}$. The potential with $(\min-E_r)$ is the correction F6 of referee 06 to the base case of [[S35825]].

## Evidence

`attacks/round54-second-layer/16-referee-10.md`, Section 1.6 (full induction, step check and constants); `attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.5(c); `attacks/round54-second-layer/06-referee-02.md`, Section 1.8 (fix F6).

## History

- 2026-11-22 proposed in round 54 by the referee of line 10 (file 16); not yet refereed by a third party.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
