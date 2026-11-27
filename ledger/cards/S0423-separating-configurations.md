---
id: S0423
aliases: [S0423]
kind: lemma
title: separating configurations - a 2^k-point configuration on which all phase ratios to tau_l are characters bounds the depth of tau_l by 2k
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101, S0120]
related: [S0126, S0127, S0240, S0424, S0131]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, 2-adic, single-flat, certificate]
statement_sha: 1e3f2d75b6e245c1
---

## Statement

Let $B=\{\tau_{l'}\mathbf 1_A\}_{l'\le M}$ be independent Clifford phases on one flat $A$, $V=\mathrm{span}B$, and fix $l$. Suppose there are points $x_y\in A$ ($y\in\mathbb F_2^k$, repetitions allowed), $\gamma_{l'}\in\mu_4$ and $\alpha_{l'}\in\mathbb F_2^k$ with $\alpha_{l'}\ne0$ for $l'\ne l$, such that $\tau_{l'}(x_y)/\tau_l(x_y)=\gamma_{l'}(-1)^{\alpha_{l'}\cdot y}$ for all $y,l'$. Then every $t=\sum_{l'}c_{l'}\tau_{l'}\mathbf 1_A\in L_V$ has $v(c_l)\ge-2k$. If every $l$ has such a configuration of dimension $\le k$, then the exponent of $L_V/L_B$ is $\le2k$, hence $a_{\max}(V)\le2k$.

## Description

The functional $\psi(f)=\sum_y\overline{\tau_l(x_y)}f(x_y)$ kills every $\tau_{l'}$, $l'\ne l$, and sends $\tau_l$ to $2^k$, so $2^kc_l=\psi(t)\in R$. For $k=1$ this is the separation lemma [[S0126]] / [[S0127]] (two points exclusively separated by $\tau_l$ with ratio $-1$); in general it is a shallowness certificate dual to the depth certificates of [[S0240]]. It is the engine of the log bound [[S0424]] and shows where depth must come from: a deep piece has no low-dimensional separating configuration.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Lemma 2.1.

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 3): $\psi(\tau_{l'})=2^k\delta_{ll'}$ (for $l'=l$ the hypothesis holds with $\gamma_l=1$, $\alpha_l=0$), integrality of $\psi(t)$, and the step to $\varpi^{2k}L_V\subseteq L_B$ re-derived. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Correct. $\psi(\tau_{l'})=2^k\delta_{ll'}$ and $\psi(t)\in R$; the second clause is $\varpi^{2k}L_V\subseteq L_B$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
