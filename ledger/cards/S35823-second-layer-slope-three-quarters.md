---
id: S35823
aliases: [S35823]
kind: theorem
title: the second layer is above slope one half (NORM-BASED) - gamma(a,b) >= max/2 + min - O(sqrt(m log m)), so chi(W_m (x) W_m) >= (3/2) m - o(m) and chi(D^n_2) >= (3/4) n - O(sqrt(n log n))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S2303, S33801, S35821, S35822]
assumes: []
concludes: []
related: [S1125, S0338, S35500, S35502, S32865, S32868, S35824, S35825]
proofs: [attacks/round54-second-layer/02-exact-cancellation.md]
referees: [attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md]
superseded_by:
tags: [Dicke, second-layer, W-state, product, lower-bound, NORM-BASED]
lean:
statement_sha: 7ca39adfd922eddf
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $E(m)=9+36\sqrt{48\,m\log_2(96m)}$. For all integers $1\le a,b\le m$,
$$\gamma(a,b)\ \ge\ \tfrac12\max(a,b)+\min(a,b)-E(m).$$
Hence $\chi(W_m\otimes W_m)\ge\frac32m-E(m)$ and $\chi(D^n_2)\ge\gamma(\lfloor n/2\rfloor,\lceil n/2\rceil)\ge\frac34n-E(n)-1$, so $\liminf_{n}\chi(D^n_2)/n\ge\frac34$. Moreover every finite set of stabilizer states spanning $\delta_{n,2}$ has at least $\frac23n-C_0$ elements for an absolute constant $C_0$.

## Description

NORM-BASED (through [[S35822]], i.e. [[S2303]]). Induction on $a+b$ with an optimal decomposition. If the smaller block is $\le E$, the W law ([[S0030]]: restrict it to $e_1$) gives $\frac12\max$. Otherwise a decomposition with fewer than $\frac12\max+\min-E$ terms has, by block reach ($\sum_t(d_t+1)\ge\max\lceil\min/2\rceil$, the $k=2$ case of S35500, reproved in the route file), a term of dimension above the bound of [[S35822]], hence an R5 pair, and the move [[S35821]] gives $2+\gamma(a,b-2)$ or $2+\gamma(a-2,b)$; the potential $\frac12\max+\min$ drops by at most $2$ per move. For $D^n_2$ use $\frac12(I-Z_{B_1})\delta_{n,2}=W\otimes W$. The last sentence iterates [[S33801]] (three coordinates per pair) with the $\delta_{n,2}$ case of [[S35822]] on arbitrary spanning sets.

First bound beyond slope $\frac12$ at the second layer (previously $\lfloor n/2\rfloor+1$, S32860): R2 of round 54 with $\epsilon=\frac14$. Asymptotic only: $E(m)<m$ needs $m\gtrsim2\cdot10^6$. Not a step toward [[S1125]] by itself; the mechanism caps at $\frac34$ (one guaranteed pair per move); [[S35825]] reduces superlinearity to the multiplicity statement [[S35824]].

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Sections 1.5-1.6 (Lemma 5, Theorem 6, Corollary 6.1).

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
