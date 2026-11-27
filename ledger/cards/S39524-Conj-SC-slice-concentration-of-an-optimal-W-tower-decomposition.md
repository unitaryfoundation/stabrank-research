---
id: S39524
aliases: [S39524]
kind: conjecture
title: Conj SC_J(eps) - slice concentration - at a fixed height J, for every large m some optimal parity-projected decomposition of W_m^(x)J and one qubit per block have every nonzero slice term costing at most m^-(2+eps) fs(|0^(J(m-2))>); the exact form of the absolute SUP route through the AND slice
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2303, S39520]
assumes: []
concludes: []
related: [S39522, S39525, S38018, S38251, S38253, S39220]
proofs: []
referees: []
superseded_by:
tags: [W-tower, uncertainty, AND, slice, skeleton, conjecture]
lean:
statement_sha: 4209136fc908e77d
---

## Statement

There are an integer $J\ge2$, $\epsilon>0$ and $m_0$ such that for every $m\ge m_0$ there are a decomposition $T$ of $W_m^{\otimes J}$ into $|T|=\chi(W_m^{\otimes J})$ stabilizer states with odd support on every block and qubits $q_b\in C_b$ such that, with $\Sigma$ and $c'_t$ as in S39520 ($R=\emptyset$),
$$\mathrm{fs}(|0^{J(m-2)}\rangle)\ \ge\ m^{2+\epsilon}\max_{t:\ \Sigma t\ne0}\mathrm{fs}(|0^{c'_t}\rangle).$$

## Description

What the absolute skeleton-uncertainty route must supply when it goes through the AND slice of S39520: a lower bound on the AND full-support rank, and slice terms that are cheap relative to it. It implies S0023 (S39525). Parity projection of an optimal decomposition keeps $\chi$ terms, so the hypothesis on supports is free.

Restatement check (each item PROVED unless marked).
1. **SC contains AND beyond quadratic.** The slices sum to $\delta_0\ne0$, so some $\Sigma t\ne0$ and its cost is $\ge1$. So SC gives $\mathrm{fs}(|0^{J(m-2)}\rangle)\ge m^{2+\epsilon}$, i.e. $\mathrm{fs}(|0^N\rangle)\ge(N/J)^{2+\epsilon}$ for large $N$, which is line 05's target. SC is never easier than it.
2. **Not implied by the goal.** If $\mathrm{fs}(|0^N\rangle)\le N^{2+o(1)}$, SC fails whatever $\chi$ is. So SC overshoots S0023 in that world. It is a conjunction (AND beyond quadratic) ∧ (concentration), not a restatement of the goal.
3. **False at $J=1$** ($\chi(W_m)=\lceil m/2\rceil<m^{2+\epsilon}$), hence $J\ge2$ in the Statement. Product decompositions violate it maximally: the term through $(e_{q_b})_b$ slices to a point.
4. **Concentration is two-sided.** Slice codimensions bounded by $c_0$ force $\mathrm{fs}(|0^{J(m-2)}\rangle)\le\mathrm{fs}(|0^{c_0}\rangle)\lceil m/2\rceil^J$ (S39520), i.e. AND polynomial of degree $\le J$. (SKETCH) If AND grows exponentially, SC asks for slice supports of polynomial size: neither points (products) nor near-full.
5. **Not a restatement of** TG$'$ (S38190), PBIL$_\eta$ (S38980), CG$_\theta$ (S39024), SG$_5$ (S39223), UTG (S39261) or IR$'_m$ (S38411). Those are rank laws for the tower or for relaxed ranks. SC is a structural property of one optimal decomposition plus an AND bound. It does not mention stalls or growth.
6. **Relation to S38253(ii).** The cap concerns global-count uncertainty with count $K$. SC replaces $K$ by $K\cdot\max_ta(c'_t)$ and the Sinha–Lovitz bound by the true AND rank. So it is not capped at $(m\log m)^2$ but needs AND beyond quadratic.
7. **Relation to line 02 (SKETCH).** $c'_t$ is the slice form of the cross-block codimension. Stalls make terms near-full per block (S38251, S39220), but twists across cuts, as in $t_\pi$ of S38253(i), cost codimension about $m$ per cut.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.8 and §2.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
