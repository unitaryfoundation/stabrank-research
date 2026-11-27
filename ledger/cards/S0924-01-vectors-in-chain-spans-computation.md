---
id: S0924
aliases: [S0924]
kind: computation
title: all 0/1 vectors of two-strand, half-flip, fan and codimension-2 chain spans - deep ones exist, none attains rank where S0921 or S0922 applies
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0662, S0920, S0921, S0922]
related: [S0663, S0670, S0640]
proofs: [attacks/round29-depth/16-zero-one-chains.md, scripts/r29_16_zo.py, scripts/r29_16_fan.py]
referees: [attacks/round29-depth/20-referee-16.md]
superseded_by:
tags: [computation, chain, 0/1-target, exact, round29]
statement_sha: b6fda1c034b1ca1b
---

## Statement

For the chain spans listed below, the $0/1$ vectors $t\in V$ were enumerated (floating meet-in-the-middle search over $0/1$ atom vectors, every hit confirmed exactly; the counts agree with an independent exact enumeration on two-strand chains with $L\le3$), $e^{\min}(V,t)$ computed exactly, and an explicit decomposition of $t$ into $\mathrm{UB}(t)$ stabilizer states found (exact stabilizer tests; rank tests certified by a minor bound): two-strand chains $L=1,2,3,4$ ($M=6,10,14,18$): $\max\mathrm{UB}=2L+2$, and $0/1$ vectors of every depth $0,2,\dots,2L+2=a_{\max}$ occur; half-flip chains (four levels, $M=14$, $a_{\max}=6$, $8$ chains with (iii)): $\max\mathrm{UB}\le8$; fan chains ($M=14,22$ at $L=2$, $M=26$ at $L=3$, $a_{\max}=2(L+1)$): $\max\mathrm{UB}\le M-2$; codimension-$2$ chains (three levels, $M\le18$, $a_{\max}\le4$): $\max\mathrm{UB}\le M-1$ in $34$ of $35$ chains, and in one chain failing (iii) ($M=14$) two vectors of depth $4$ have $\mathrm{UB}=M$.

## Description

Exact finite check of [[S0921]] and [[S0922]] and of the claim that the deep $0/1$ vectors of linear-depth chain spans are plentiful but low-rank. $\mathrm{UB}$ is a sum of blockwise minima over all cell-constant $\mu_4$-valued stabilizer states, or the family decomposition of S0922's proof (span tests in floating point on at most $9$ cell coordinates with entries in $\{0,\pm1,\pm i\}$; these are exact decisions, since every nonzero minor is a nonzero Gaussian integer, so the smallest nonzero singular value exceeds $10^{-8}$, above the tolerance $10^{-9}$). The enumeration of the $0/1$ vectors uses a rounded hash and is complete only up to a rounding-boundary event of negligible but nonzero probability; this does not affect [[S0921]], [[S0922]], which cover every vector. The one non-excluded chain is outside the hypotheses of S0922 and has depth $4<2\log_2 14$; whether its two vectors have rank $14$ is open (route 16 Question 4.2).

## Evidence

- `attacks/round29-depth/16-zero-one-chains.md` Computations 2.4, 3.2, 3.4; scripts `scripts/r29_16_zo.py`, `scripts/r29_16_fan.py`; logs `attacks/round29-depth/logs/r29_16_fan_s4.log`, `r29_16_fan_s4_ub2.log`, `r29_16_fan_L3s4.log`, `r29_16_codim2_L2.log`.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed Correct after fixes by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 6): route 16's runs reproduced (`scripts/r29_20_rerun.py`: two-strand $L=2,4$, half-flip), logs read; independent exact code `scripts/r29_20_ref.py` on the explicit two-strand chains $L=1,2,3$ (own atoms, $\Sigma$ from S0663 cross-checked by `r29_02_rays`, exact $\mathbb Z_{(2)}$-lattice depths, exact blockwise ranks): counts $27,215,187,1495$, max UB $2L+2$, all depths $0..2L+2$; a depth-$6$ $0/1$ vector at $L=2$ written with $6<10$ terms, sum checked exactly. Fixes before first build: the Statement now says how the enumeration was done (old: "every $0/1$ vector $t\in V$ was enumerated, $e^{\min}(V,t)$ computed exactly, and an explicit decomposition of $t$ into $\mathrm{UB}(t)$ stabilizer states found:"), the rank-test argument and the enumeration caveat added to the Description, scripts and S0101 added. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
