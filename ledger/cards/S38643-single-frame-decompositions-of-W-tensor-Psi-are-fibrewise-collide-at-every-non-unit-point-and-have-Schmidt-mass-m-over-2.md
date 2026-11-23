---
id: S38643
aliases: [S38643]
kind: proposition
title: Single-frame decompositions of W_m tensor Psi - the identities decouple into decompositions of W_m, every non-unit evaluation fibre has at least two terms, and sum_t 2^(r_t) >= ceil(m/2) chi(Psi); the S38253 barrier families violate the vanishing
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S38253, S38330, S38332, S38252]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: []
superseded_by: S38851
tags: [W-tower, single-frame, vanishing, collision, barrier]
lean:
statement_sha: d40756dbfc4bc8ab
---

## Statement

Let $W_m\otimes\Psi=\sum_{t\in T}c_tt$ with $T$ a finite set of stabilizer states on $C\cup R$, and suppose there is one Clifford $U$ on $R$ such that every nonzero slice $\langle x|_Ct$ is a multiple of some $U|\lambda\rangle$, $\lambda\in\mathbb F_2^R$; write $\langle x|_Ct=\kappa_ti^{a_t(x)}U|\tau_t(x)\rangle$ for $x\in P_t$ (the $C$-projection of the support of $t$), and $2^{r_t}=|\tau_t(P_t)|$. Let $\Psi=\sum_\lambda\psi_\lambda U|\lambda\rangle$. Then: (a) for every $\lambda$, $\sum_tc_t\kappa_ti^{a_t}\mathbf 1_{P_t\cap\tau_t^{-1}(\lambda)}=\psi_\lambda W_m$ as functions on $\mathbb F_2^C$; (b) for every $x$ with $|x|\ne1$ and every $\lambda$, the set $\{t:x\in P_t,\ \tau_t(x)=\lambda\}$ is empty or has at least two elements; (c) $\sum_{t\in T}2^{r_t}\ge\lceil m/2\rceil\,\chi(\Psi)$.

## Description

Expand the slice identities in the orthonormal basis $U|\lambda\rangle$. (b): a singleton fibre would be one nonzero value equal to $0$. (c): for $\lambda\in\mathrm{supp}\,\psi$ the nonzero pieces are stabilizer functions summing to $\psi_\lambda W_m$, so at least $\chi(W_m)=\lceil m/2\rceil$ (S0030); each term meets at most $2^{r_t}$ values $\lambda$; $\chi(\Psi)\le|\mathrm{supp}\,\psi|$. At a stall this forces mean Schmidt rank across $C|R$ above $\frac m{2(1+\delta)}$, far beyond RB's $\gtrsim1/\delta$. The kill-count barrier families of S38253 ($t_\pi$, random $\Pi$ at window sizes) are single-frame with singleton fibres, so they satisfy none of the vanishing identities: the barrier lives entirely in the junk relaxation. Not proved (route file §1.4, SKETCH): that the collisions force a kill or merge under a rank-preserving map; collision flats of codimension $2$ in the odd coset can avoid every unit. Multi-frame families need no collisions.

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.4 (Proposition 4).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S38851 (referee).
