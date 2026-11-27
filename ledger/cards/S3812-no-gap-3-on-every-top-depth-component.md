---
id: S3812
aliases: [S3812]
kind: theorem
title: no-gap-3 theorem on every top-depth component of a linearly independent tuple
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2120, S2500, S3811]
assumes: []
concludes: []
related: [S2506, S2667, S3520]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round37-referee/referee-R19.md]
superseded_by:
tags: [hypergraph-depth, no-gap-theorem, top-slice, round35]
lean:
statement_sha: f3fa012b6e81d9eb
---

## Statement

In the setting of [[S3811]], suppose $E_{\max}\ge3$. Then for every connected component $C$ of $(W_{\max},\mathcal E(W_{\max}))$ there is a realised 3-cell $T=\{i,j,k\}\in\mathcal T$ with $i,j\in C$, $k\notin W_{\max}$ and $-v_\varpi(c_k)\in\{E_{\max}-2,E_{\max}-1\}$.

## Description

Clause 2 of [[S2506]], true as sealed; the size hypothesis is needed only on cells meeting $W_{\max}$. Clause 3 of the root (the chain bound $E_{\max}\le2\Delta+2$) has no successor: "sub-level top component" is defined nowhere, the route's existence of the next pair $P_2$ is assumed, not proved, and no card rests on the bound. Whether a no-gap law holds at sub-levels is open.

Proof. Suppose not. Then on every cell $T$ meeting $C$, with $T\cap C=\{i,j\}$, every other piece of $T$ has depth at most $E_{\max}-3$. Multiply the cell equation by $\varpi^{E_{\max}}$ and reduce mod $\varpi^3R$: $u_i\tau_i+u_j\tau_j\equiv0$ on $\Omega_T$ with $u_l:=\varpi^{E_{\max}}c_l$ units. Since $\mu_4$ injects into $R/\varpi^3R$, the ratio $\tau_i/\tau_j\equiv\zeta_{T,ij}$ is constant and $u_j\equiv-\zeta_{T,ij}u_i$. Walking along $C$ gives unique $\alpha_l\in\mu_4$ with $u_l\equiv\alpha_lu_{i_0}$ mod $\varpi^3R$, and $\alpha_i\zeta_{T,ij}+\alpha_j=0$ exactly. Hence $\sum_{l\in C}\alpha_ls_l$ vanishes on every cell, contradicting independence.

The proof is a direct reduction and does not use [[S2502]], which the root listed.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 3.2, Theorem 3.2(2) and proof.
- `attacks/round35-repair/referee-R04.md`, S2506: clause 2 rechecked step by step.

## History

- 2026-10-30 created in round 35 by agent W2-B as the primary successor of S2506.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R19.md`): Correct. Every cell meeting $C$ is a pair plus at most one piece of depth $\le E_{\max}-3$; $\alpha_l$ is read off $u_l$ mod $\varpi^3$, so no holonomy arises; $S_C=0$ contradicts independence. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
