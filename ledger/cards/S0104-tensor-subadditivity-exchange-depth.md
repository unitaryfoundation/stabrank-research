---
id: S0104
aliases: [S0104]
kind: proposition
title: tensor sub-additivity: e_min(V1 x V2, t1 x t2) <= e_min(V1,t1) + e_min(V2,t2), same for a_max
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101]
related: [S0105]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N85.md]
superseded_by:
tags: [exact, 2-adic, exchange, tower]
statement_sha: 22edd68762f57722
---

## Statement

For stabilizer-spanned $V_1,V_2$ on disjoint registers and $t_j\in L_{V_j}$: $e^{\min}(V_1\otimes V_2,t_1\otimes t_2)\le e^{\min}(V_1,t_1)+e^{\min}(V_2,t_2)$ and $a_{\max}(V_1\otimes V_2)\le a_{\max}(V_1)+a_{\max}(V_2)$. If $\chi(t_1\otimes t_2)=\chi(t_1)\chi(t_2)$ then $e^{\min}(t_1\otimes t_2)\le e^{\min}(t_1)+e^{\min}(t_2)$.

## Description

$L_S(V_1)\otimes L_S(V_2)\subseteq L_S(V_1\otimes V_2)$ and $L_{V_1\otimes V_2}=L_{V_1}\otimes L_{V_2}$ (saturated lattices over a DVR are direct summands). Consequence: tensor towers preserve the ratio depth/log(dimension), so a counterexample to a logarithmic exchange law cannot be built by tensoring from logarithmic bases.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 2.2.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §4): Correct ($L_{V_1\otimes V_2}=L_{V_1}\otimes L_{V_2}$ via direct summands over the DVR; $L_S\otimes L_S\subseteq L_S$ of the product; Smith bases). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N85.md`): Correct. Prop 2.2 checks clause by clause: $L_{V_1}\otimes L_{V_2}$ is a direct summand spanning $V_1\otimes V_2$, Smith bases multiply, Thm 1.2 gives $e^{\min}$; the $\chi$ clause tensors optimal spans. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
