---
id: S0660
aliases: [S0660]
kind: lemma
title: sign chain levels - target and complement have equal lattice depth, depth grows by at most 2 per level
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0562, S0101]
assumes: []
concludes: []
related: [S0387, S0560, S0561, S0388]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md, attacks/round36-referee/referee-N54.md]
superseded_by:
tags: [chain, lattice, a-max, 2-adic, round29]
statement_sha: 82bdb41f29b7d193
---

## Statement

In a sign chain ([[S0562]]) with span $V$ and basis $B$ of pieces, put $t_k=\epsilon_k\mathbf 1_{Z_k\times k}$, $N_k=G_k\setminus Z_k$, $n_k=\epsilon_k\mathbf 1_{N_k\times k}$, and $w_{-1}=\sum_au^0_a$. Then for $0\le k\le L$: $t_k-n_k=\sum_au'^k_a\in L_B$, $t_k+n_k=w_{k-1}$, and (for $k\ge1$) $t_{k-1}+w_{k-1}\in L_B$. Consequently $e^{\min}(V,t_k)=e^{\min}(V,n_k)$, $e^{\min}(V,w_{k-1})=e^{\min}(V,t_{k-1})$, $e^{\min}(V,t_k)\le e^{\min}(V,t_{k-1})+2$, and $e^{\min}(V,t_k)=0$ whenever $t_k$ or $n_k$ lies in $L_S(V)$.

## Description

The level law behind every sign chain: a level contributes its $2$ only if neither its target $t_k$ nor its signed complement $n_k$ is shallow. Resets observed in round 28: level $0$ with an $\epsilon$-matching $q_0$ ($N_0$ a flat, $n_0=\tfrac12(u^0-u'^0)$ a ray; route 02 Observation 3.1 of round 29 is the same fact), a level with $|Z_k|\le2$ ($Z_k$ a flat, collapse (C2)), $N_k=\emptyset$. Proof: pointwise on $T^k_a$, $\epsilon_k\pm(-1)^{q^k_a}$ is $2\epsilon_k$ or $0$ on $Z_k$ resp. $N_k$; then $2t_k\equiv w_{k-1}\equiv-t_{k-1}$ modulo $L_B$.

## Evidence

- `attacks/round29-depth/03-catch-up.md` Lemma 2.3 and Proposition 4.1; trial 117 of round 28 (Computation 2.2 there: $e^{\min}(t_k)=0,2,4,6$).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build)
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N54.md`): Minor. All identities check pointwise. The "Consequently" clauses need $e^{\min}$ invariant modulo $L_S(V)$, which is Nakayama S0101, not in `uses`; "basis $B$ of pieces" must mean the pieces themselves. |
- 2026-10-31 Per attacks/round36-referee/referee-N54.md, S0101 is invoked for $e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$ with $t\in L_V$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
