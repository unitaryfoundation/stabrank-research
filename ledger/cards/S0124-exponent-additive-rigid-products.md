---
id: S0124
aliases: [S0124]
kind: theorem
title: a_max and the stabilizer lattice are additive/multiplicative on products with a Pauli-pair-free factor
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0101, S0120, S0123]
related: [S0104, S0105, S0106]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, 2-adic, exchange, tensor]
statement_sha: 071d775b21f74e25
---

## Statement

If one of the stabilizer-spanned $V,V'$ contains no Pauli pair of stabilizer rays (in particular if it is rigid, [[S0120]]), then every stabilizer state of $V\otimes V'$ is a product state, $L_S(V\otimes V')=L_S(V)\otimes_RL_S(V')$, the tensor product of lattice-rigid bases is lattice-rigid, $L_{V\otimes V'}/L_S(V\otimes V')\cong\bigoplus_{i,j}R/\varpi^{a_i(V)+a_j(V')}$, and $a_{\max}(V\otimes V')=a_{\max}(V)+a_{\max}(V')$. For rigid $V,V'$ with unique bases and $t\in L_V$, $t'\in L_{V'}$ with coefficient vectors $c,c'$: $e^{\min}(V\otimes V',t\otimes t')=\max(0,-\min_sv(c_s)-\min_{s'}v(c'_{s'}))$.

## Description

Makes the sub-additivity of round 25 route 01 (Prop 2.2, [[S0104]]) an equality whenever one factor has no Pauli pair; the proof is the Schmidt argument of [[S0123]] applied to the Pauli-pair-free factor, plus $L_{V\otimes V'}=L_V\otimes L_{V'}$ and Smith bases. Consequence: towers of rigid spans have $a_{\max}/\log\dim$ exactly equal to the base ratio, so tensoring can neither beat nor lose the logarithmic law ([[S0106]]).

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 3.2, Prop 3.4.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`: re-derived product property, $L_{V\otimes V'}=L_V\otimes L_{V'}$ via saturation, Smith bases, depth formula; `scripts/r28_04_product_rays.py` confirms additivity on $V_1\otimes V_1$, $V_1\otimes W$, $W\otimes W$ and the failure mode $P\otimes P$ with 24 entangled rays).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Minor. Schmidt argument, saturation and Smith bases all check. Route states the $\bigoplus_{i,j}$ isomorphism only for rigid factors; it extends to the Pauli-pair-free case by the same two lines. |
