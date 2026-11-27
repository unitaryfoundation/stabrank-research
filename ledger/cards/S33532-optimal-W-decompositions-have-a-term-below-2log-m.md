---
id: S33532
aliases: [S33532]
kind: theorem
title: every optimal decomposition of W_m has a term of support dimension below max(7, 2 log2(m-1)); a term below 7 if every term has at most 2^(D/2-1) non-orthogonal partners
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33060, S33530, S33531]
assumes: []
concludes: []
related: [S33230, S33063, S33064, S32865, S33536, S33535, S4522, S33534]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, stability, NORM-BASED, lower-bound]
lean:
statement_sha: fa2df0fe8bc9d9ea
---

## Statement

Let $m\ge2$, $D\ge7$, and $S$ a set of $\lceil m/2\rceil$ stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$; call $t\in S$ high if its support $A_t$ has dimension $d_t\ge D$. If distinct non-high terms are orthogonal and every term is non-orthogonal to at most $2^{D/2-1}$ other terms of $S$, then $\sum_{t\text{ not high}}|A_t\cap E_m|^22^{-d_t}\ge\frac{m-1}4$; in particular some term has $d_t<D$. Consequently every such $S$ has a term with $d_t<\max(7,\lceil2\log_2(m-1)\rceil)$, i.e. $\mathrm{ex}_w(m)\ge1$ (notation of [[S33060]]) whenever $w+1\ge\max(7,\lceil2\log_2(m-1)\rceil)$.

## Description

Theorem 3 and Corollary 4 of the route file. NORM-BASED. By [[S33530]], non-orthogonal pairs with a high member overlap by at most $2^{-D/2}$ after normalization, so the Gram row sums are at most $\frac12$, and [[S33531]](ii) gives the mass inequality; high terms contribute at most $(D+1)^22^{-D}\le\frac12$ each. The second sentence takes $2^{D/2-1}\ge\frac{m-1}2$. Before this, $\mathrm{ex}_w(m)\ge1$ was known only at $m=6$ (line 09, from [[S4522]]) and for $w\ge m-2$ (terms supported on $O_m$, Sinha–Lovitz, [[S33535]]); [[S33064]] has only upper bounds. The threshold $2\log_2m$ comes from a union bound over partners; with boundedly many non-orthogonal partners it is the constant $7$. So an optimal all-high-dimensional decomposition needs hubs: terms non-orthogonal to more than $2^{D/2-1}$ others. The excess-$0$ hypothesis is essential (S33534).

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
