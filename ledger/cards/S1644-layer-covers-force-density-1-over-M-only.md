---
id: S1644
aliases: [S1644]
kind: proposition
title: density gap - covers of the layer by M flats force relative density about 1/M only; a doubled Hamming 2-cover has no swap pair
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S1640, S1641, S4250]
related: [S0054, S0621, S0144, S0764, S1643]
proofs: [attacks/round30-structure/02-flat-layer-stability.md, attacks/round30-structure/09-referee-02.md]
referees: [attacks/round30-structure/09-referee-02.md]
superseded_by:
tags: [Dicke, geometry, obstruction, stability]
statement_sha: 5c1e6a7d97e98bc4
---

## Statement

(i) If flats $A_1,\dots,A_M$ cover each point of $Y\subseteq\Lambda_k$ at least $\mu$ times, the pieces with $|A_l\cap\Lambda_k|<\epsilon\binom{d_l}k$ account for fewer than $\epsilon M\binom nk$ incidences, so the pieces of relative density $\ge\epsilon$ carry more than $\mu|Y|-\epsilon M\binom nk$ incidences; for $Y=\Lambda_k$ and $\mu=1$ this count yields a piece of relative density $\ge\epsilon$ only when $\epsilon<1/M$, against the threshold $\epsilon\ge\frac{2k}{d-2k+1}$ of [[S1641]]. (ii) For $n=2^c-1$ with $c\ge3$, the $n+1$ cosets of the Hamming code, each taken twice, are $M=2(n+1)$ flats of dimension $n-c$ covering every point of $\mathbb F_2^n$, hence of $\Lambda_k$, exactly twice, with $\sigma(A_l)=1$ and no coordinate transposition fixing any $A_l$ (so no nontrivial Young symmetry), and relative densities averaging $\binom nk/((n+1)\binom{n-c}k)=(1+o(1))/(n+1)$ as $c\to\infty$ with $k$ fixed.

## Description

The obstruction to the brief's plan "the top class of a cheap decomposition is an even cover of almost all of $\Lambda_k$ by few flats with many layer points each, hence by near-subcubes". Many layer points in absolute terms ($\approx N/M\approx n^{k-2-\epsilon}$) is only relative density $\approx1/M=n^{-2-\epsilon}$, a factor $n^{1+\epsilon}$ below where [[S1641]] says anything, and (ii) shows that even exact even covers carry no Young structure at density $\approx1/n$ ([[S1642]](1)). What survives is the weighted inequality of [[S1643]], which in (ii) is carried by the dimension term. Any route to "deep layer webs live on near-subcubes" must use linear independence, rank attainment or the phases (exact 2-covers of real pieces, [[S0764]]), not the cover. The known witnesses are the opposite extreme (pieces carrying layer points have $\sigma\ge d-1$, S1646).

## Evidence

Route file Obstruction 3.3 and Section 6.

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct after fixes by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`; exact checks `uv run --with numpy python scripts/r30_09_ham.py` at $n=3,7,15$ and shortened codes $n=5,6$). Statement fixed before the first build. Old (i) tail: "so a cover forces relative density $\gtrsim\mu|Y|/(M\binom nk)$ on average and nothing more, against ..."; new: "so the pieces of relative density $\ge\epsilon$ carry more than $\mu|Y|-\epsilon M\binom nk$ incidences; for $Y=\Lambda_k$ and $\mu=1$ this count yields a piece of relative density $\ge\epsilon$ only when $\epsilon<1/M$, against ..." ("nothing more" was unproved). Old (ii): "For $n=2^c-1$, ... dimension $n-\log_2(n+1)$ ... with $\sigma(A_l)=1$ for every $l$ (no swap pair, so no nontrivial Young symmetry) and relative densities averaging $\binom nk/((n+1)\binom{n-c}k)\to\frac1{n+1}$"; new: "For $n=2^c-1$ with $c\ge3$, ... dimension $n-c$ ... with $\sigma(A_l)=1$ and no coordinate transposition fixing any $A_l$ (so no nontrivial Young symmetry), and relative densities averaging $\dots=(1+o(1))/(n+1)$ as $c\to\infty$ with $k$ fixed". Reason: $\sigma=1$ does not exclude transpositions that fix $A$ pointwise ($x_a=x_b$ on $A$); at $c=2$ the coset $\{000,111\}$ is $S_3$-invariant. For $c\ge3$ the dual (simplex) code has all weights $2^{c-1}\ge4$, so no $x_a+x_b$ is constant on a coset. Gap about [[S0621]] confirmed. Status set to refereed.
- 2026-10-31 Needs only the Hamming cosets of clause (1), kept in S4250. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
