---
id: S34220
aliases: [S34220]
kind: conjecture
title: W_eps window growth at the third layer - chi(D^n_3) - chi(D^(n-5)_3) >= eps (n-1) for all large n
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33281, S33292, S33803, S34101, S34102, S34104, S34105, S34221, S34222, S34223]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, open]
lean:
statement_sha: f3b794311b6535ea
---

## Statement

There are $\epsilon>0$ and $n_1$ such that $\chi(D^n_3)-\chi(D^{n-5}_3)\ge\epsilon(n-1)$ for every $n\ge n_1$, where $\chi(D^k_3)=0$ for $k<3$.

## Description

The window form of the route file of line 46 (Section 1.4, "W$_\epsilon$"), carded by referee line 51. It is the only consequence of TD$^\star$ ([[S34104]]) that the reduction [[S34102]] uses, and it is strictly weaker than TD$^\star$: by [[S34101]](a) every optimal decomposition of $D^{m+1}_3$ is strongly $\Delta_5(m+1)$-diverse, so TD$^\star$ at a step $m$ with $\Delta_5(m+1)<\epsilon m$ has its hypothesis satisfied and its conclusion impossible; TD$^\star$ at $m$ therefore asserts $\Delta_5(m+1)\ge\epsilon m$ plus a further clause, at steps where this already holds, that no reduction uses ([[S34222]]). The diversity hypothesis of TD$^\star$ gives no leverage beyond this card.

Relations. Implies the quadratic third layer $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$ ([[S34221]]); implied by [[S34104]] ([[S34222]]), hence by [[S33803]], and by IL3 ([[S33292]], which gives $\iota(m)\ge\epsilon_0\chi(D^m_2)\ge\epsilon_0\frac{m-1}2$, [[S0311]]). It is pointwise: it fails if $\chi(D^n_3)$ has arbitrarily late runs of five slow steps, even if the third layer is quadratic. The positive-density form ($\Delta_5(m+1)\ge\epsilon m$ for a set of $m$ of density $\ge\rho$ in every $[N/2,N]$) suffices for [[S34221]] with constant $\frac{\epsilon\rho}{20}$.

Free structure in a counterexample (route file of line 46, Proposition 5, referee 51 Section 1.3: Correct). If the statement fails at $n$, every decomposition of $D^n_3$ with $\chi(D^n_3)+e$ terms is strongly $(e+\epsilon n)$-diverse, has fewer than $e+\epsilon n$ terms supported on $\{\sum_{i\in S}x_i\equiv1\}$ for each $1\le|S|\le5$, and restricts under $\langle0_S|$, $|S|\le5$, to decompositions of excess $<e+\epsilon n$. Also, the statement at $n$ is automatic when $\chi(D^{n-1}_3)-\chi(D^{n-5}_3)\ge\epsilon(n-1)$ (restriction floor), so a counterexample at $n$ needs a slow four-step window ending at $n-1$ and a slow step at $n-1$.

Barrier: [[S34223]] (the scaled odd-Hamming system, in the smooth scenarios $\frac\epsilon{10}<c<\frac\epsilon8$).

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Sections 1.4 and 2; `attacks/round52-first-rungs/51-referee-46.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 by referee line 51 (carding the window form W$_\epsilon$ of line 46).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
