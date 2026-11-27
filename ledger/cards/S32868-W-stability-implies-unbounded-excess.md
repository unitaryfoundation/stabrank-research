---
id: S32868
aliases: [S32868]
kind: theorem
title: W-stability (S32865) implies chi(D^n_2) - n/2 tends to infinity (S32866)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32863]
assumes: [S32865]
concludes: [S32866]
related: [S32870, S0030]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, W-state, reduction]
lean:
statement_sha: 30c83b7dcbc1df01
---

## Statement

If [[S32865]] holds, then $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]). Quantitatively: if for $m=n-1$, $n\ge8$, every set of stabilizer states spanning $W_m$ with at most $\frac m2+\kappa$ elements contains at least $\beta m$ states of support dimension $\le w$, then $\chi(D^n_2)\ge\min\{\frac{n-1}2+\kappa,\ \frac n2-2+\beta\,2^{-w-2}(n-1)\}$.

## Description

Reduction card. Let $T$ be optimal for $\delta_{n,2}$ with $r=|T|\le\frac{n-1}2+\kappa$ and $r\le n$. The nonzero restrictions $s|_{x_1=1}$ span $W_{n-1}$ and number at most $r$, so at least $\beta(n-1)$ of them have dimension $\le w$; their preimages $s$ have support dimension $\le w+1$, hence span dimension $\le w+2$. By [[S32863]] at most $2^{w+2}(r-\lceil\frac n2\rceil+2)$ terms have span dimension $\le w+2$. Rearranging gives the bound; for fixed $K=\kappa$ and $n\to\infty$ the second term exceeds $\frac n2+K$. One slice of the layer and its cut family are all that is used: the slice demands low-dimensional terms, the cuts (each costing at most one term) forbid them.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.5 (Theorem H, part 1).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
