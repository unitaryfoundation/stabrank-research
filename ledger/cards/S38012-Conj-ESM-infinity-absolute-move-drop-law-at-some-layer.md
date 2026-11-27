---
id: S38012
aliases: [S38012]
kind: conjecture
title: Conj ESM-infinity - at some fixed layer k >= 3 some optimal decomposition of W_m^(x)(k-1) (x) W_c has a move of length r with drop at least c_0 r m^(1+eps); ESM is the case k = 3
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941]
assumes: []
concludes: []
related: [S37942, S37943, S38010, S38011, S38013, S38014, S38015, S37946, S37664, S0622]
proofs: []
referees: []
superseded_by:
tags: [W-state, sharing, move, existence-form, layer-induction, open]
lean:
statement_sha: 3768d0ad60aaf6f0
---

## Statement

There are an integer $k\ge3$, $\epsilon>0$, $c_0>0$ and $m_0$ such that for all $m\ge m_0$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ there are a decomposition $T$ of $W_m^{\otimes(k-1)}\otimes W_c$ into $\chi(W_m^{\otimes(k-1)}\otimes W_c)$ stabilizer states, an integer $r$ with $1\le r\le c-\lceil m/2\rceil$ and an admissible move $M$ of length $r$ at $c$ in the sense of [[S37941]] (with $\Phi=W_m^{\otimes(k-1)}$) such that $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge c_0\,r\,m^{1+\epsilon}$.

## Description

ESM ([[S37942]]) with the layer left free. The absolute target $m^{1+\epsilon}$ does not grow with $k$, while the rank available to be shared, $\chi(W_m^{\otimes(k-1)})$, does (product-like in the believed world: $(m/2)^{k-1}$); so in relative terms the higher layers ask less. It gives [[S0622]] at the same $k$ ([[S38013]]) and is implied by ESM (instance $k=3$) and by the layered relative law [[S38011]] ([[S38014]]). Every layer ladder of [[S38010]] that passes exponent 2 passes through an instance of it.

Restatement check. (1) Without optimality of $T$: the increment law at layer $k$ (split decompositions). (2) Drop $\le\lceil r/2\rceil\chi(W_m^{\otimes(k-1)})$, so it forces $\chi(W_m^{\otimes(k-1)})\ge c_0m^{1+\epsilon}$; consistent with [[S37385]]. (3) False with $k=2$ in place of $k\ge3$ (drops $\le\lceil m/2\rceil$), so no proof uniform in the second factor exists and [[S37664]](b) does not apply. (4) Holds at every layer where products are optimal. (5) The universal form (every optimal $T$) is blocked at $k=3$ by the spread decompositions if products are optimal ([[S37946]]); at $k\ge4$ the spread decompositions of [[S38015]] satisfy the universal form with every $\epsilon<1$, and so do all decompositions into products of phased pairs and basis states near the product count; no known construction blocks universal ESM at $k\ge4$. (6) Sufficient for S0622, not known necessary; whether it is strictly weaker than ESM is open. Novelty against the full INDEX not checked (no Grep).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.2 and §1.4.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
