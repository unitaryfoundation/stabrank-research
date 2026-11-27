---
id: S0391
aliases: [S0391]
kind: theorem
title: single-class unit lifts - minimality-free reformulation, parity, 2-point graph and component bounds
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round26-towers
uses: [S0100, S0144, S0164, S0380]
related: [S0389, S0390, S0170, S0148, S0110, S0171]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: [attacks/round36-referee/referee-N67.md]
superseded_by:
tags: [exact, 2-adic, exchange, single-class]
statement_sha: 63cef5319eccb14a
---

## Statement

For an independent family $J$ of pieces and a unit lift $g\in(R^\times)^J$ let $h(J,g)=v(\sum_{l\in J}g_ls_l)$, let $\mu^*$ be the maximal multiplicity of a point in $J$, and let $\Gamma_J$ be the graph on $J$ with an edge $\{l,l'\}$ whenever some point is covered by exactly the two pieces $l,l'$. Then:
1. (Minimality-free.) The single-class law (SC) "every single-class rank-attaining decomposition of an integral vector has depth $e\le2\log_2|J_0|$" is equivalent to (SC') "$h(J,g)\le2\log_2|J|$ for every independent $J$ and every unit lift $g$". ((SC') itself is the open conjecture [[S0390]].)
2. (Parity.) If $h(J,g)\ge1$, every point is covered by an even number of pieces of $J$, and along each edge $\{l,l'\}$ of $\Gamma_J$ the ratio $g_{l'}/g_l$ is congruent modulo $\varpi^{h}$ to an element of $\mu_4$ (unique if $h\ge3$).
3. (Connected case.) If $\Gamma_J$ is connected then $h(J,g)\le2\log_2\mu^*\le2\log_2|J|$. Exact 2-covers and families with $|J|\le3$ have $h(J,g)\le2$.
4. (Components.) If $\Gamma_J$ has $c$ components then $h(J,g)\le c\log_2c+2c\log_2\mu^*$.

## Description

Props 3.2, 3.4, 3.7 and Cor 3.5 of `attacks/round26-towers/02-tall-towers.md`; restatement of the deprecated [[S0389]] with each clause separated. Item 1 uses the genericity theorem [[S0380]]; items 2 to 4 are elementary (units are $\equiv1\pmod\varpi$, [[S0144]]; a spanning tree of each component; Hadamard's inequality for the component matrix). Consequence (Cor 3.5(4)): a counterexample to (SC') needs $h\ge3$, a point of multiplicity $\ge4$, a disconnected $\Gamma_J$ and unit ratios outside $\mu_4$ between components. The quadric Hadamard towers ([[S0170]], $c=1$, $\mu^*=2^d$, $h=2d$) are tight for items 3 and 4.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §3 (Prop 3.2, Lemma 3.3, Prop 3.4, Cor 3.5, Prop 3.7); Computation 3.6 (`scripts/r26_02_single_class_search.py`, logs `attacks/round26-towers/data/r26_02_sc_*.log`) for small cases.

## History

- 2026-10-06 created by the coordinator at review as the unambiguous restatement of S0389 (round 26 route 02, agent 02's results).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N67.md`): Minor. All four items re-derived. Route Prop 3.4's equality $h=v(\sum\gamma_i\sigma_i)$ fails for the proof's $\zeta$; only $h\le v(\cdot)$ holds, and items 3 and 4 need only that. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
