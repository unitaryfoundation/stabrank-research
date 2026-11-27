---
id: S4529
aliases: [S4529]
kind: proposition
title: Q(bp) <= 2^p times the full-support rank of the p-th tensor power of the multi-controlled-Z phase on b bits
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4528, S4522]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T16.md]
superseded_by:
tags: [reduction, CCZ, full-support, round39]
lean:
statement_sha: 98eaf2a43b7c0870
---

## Statement

Let $g_b(x)=(-1)^{x_1\cdots x_b}$ on $\mathbb F_2^b$ let $\mathrm{fs}$ be full-support rank, and let $Q(n)=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases. For all $b,p\ge1$, $Q(bp)\le2^p\,\mathrm{fs}(g_b^{\otimes p})$.

## Description

Expand $\delta_{1\cdots1}=\prod_B\frac12(1-g_b(x_B))$ into $2^p$ tensor products, each a pinning of $g_b^{\otimes p}$. Beating the tower at block size $b$ needs $\mathrm{fs}(g_b^{\otimes p})<2^{(b/2-1)p}$: rate below $1/2$ per $CCZ$ copy, or below $1$ per $CCCZ$ copy. Conversely, any lower bound on $Q$ transfers to these tensor powers.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Proposition 4.3.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T16.md`): Minor. Expansion into $2^p$ pinned tensor powers checks, including $b=1,2$ and $S=\emptyset$. Same defect: $Q$ undefined in sealed text; proved for $Q=\mathrm{fs}(\lvert0^n\rangle)$, not for a mixed reading with S2303's real $Q
- 2026-10-31 The Description's reading that beating the tower needs a new idea is overtaken by S4532, which beats it at $n=6$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
