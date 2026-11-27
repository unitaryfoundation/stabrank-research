---
id: S34580
aliases: [S34580]
kind: lemma
title: the single-hull cleaning number does not depend on the phase graph, rho(mu, G) = rho(mu, empty graph)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34342]
assumes: []
concludes: []
related: [S34343, S34345]
proofs: [attacks/round52-first-rungs/63-window-charge-rho.md]
referees: [attacks/round52-first-rungs/70-referee-63.md]
superseded_by:
tags: [restricted-class, junk, cleaning, Clifford]
lean:
statement_sha: e2d4177f39ffa71f
---

## Statement

With $\rho(\mu,G)$ as in [[S34342]]: $\rho(\mu,G)=\rho(\mu,\emptyset)$ for every graph $G$ on $[\mu]$. Hence $\min_G\rho(\mu,G)=\max_G\rho(\mu,G)$, and $\rho(\mu)$ is the least number of stabilizer states with supports avoiding the $\mu$ unit vectors whose span contains the indicator of the odd vectors of weight $\ge3$ in $\mathbb F_2^\mu$.

## Description

The diagonal Clifford $CZ_G=\prod_{jk\in G}CZ_{jk}$ maps stabilizer states to stabilizer states with the same support and maps $\mathbf 1_{J_\mu}$ to $\phi_G\mathbf 1_{J_\mu}$. So the phase graph is no lever for [[S34345]], the "for every $G$" clauses of [[S34343]] are automatic, and the doubling bound of [[S34343]](d) holds for $\rho$ itself.

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Section 1.1.

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/70-referee-63.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
