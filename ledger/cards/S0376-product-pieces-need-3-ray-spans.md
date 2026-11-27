---
id: S0376
aliases: [S0376]
kind: lemma
title: three product pieces for psi tensor psi' force both factors into 3-ray spans
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001]
related: [S0374, S0377, S0123, S0134]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: [attacks/round29-depth/25-referee-wave.md]
superseded_by:
tags: [exact, tensor, multiplicativity, rigid]
statement_sha: 6bb98dd651d647a3
---

## Statement

Let $\psi,\psi'$ be non-stabilizer vectors on disjoint registers. If $\psi\otimes\psi'=\sum_{l\le3}c_l\,\alpha_l\otimes\beta_l$ with all $\alpha_l,\beta_l$ stabilizer states, then there are exactly three terms, $\alpha_1,\alpha_2,\alpha_3$ are pairwise non-proportional and span a plane containing $\psi$, and likewise $\beta_1,\beta_2,\beta_3$ span a plane containing $\psi'$. In particular, if every $2$-dimensional stabilizer span containing $\psi$ (or $\psi'$) is rigid, every decomposition of $\psi\otimes\psi'$ into at most $3$ stabilizer states has a piece entangled across the cut.

## Description

The converse of the symmetric-square lemma [[S0374]] for product pieces. Proof (route file Prop 3.1): view $\psi\psi'^T=\sum c_l\alpha_l\beta_l^T$; independent $\beta$'s force $\psi$ stabilizer via dual functionals, collinear ones force $\psi'$ stabilizer, so three pairwise non-proportional $\beta$'s in a plane, and the two resulting multiples of $\psi$ put $\psi$ in $\mathrm{span}(\alpha_1,\alpha_3)=\mathrm{span}(\alpha_2,\alpha_3)$. Used to reduce the sieve-tower question [[S0134]] at $m=2$ to decompositions with an entangled piece.

## Evidence

`attacks/round26-towers/01-tower-rank.md` Proposition 3.1.

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0362 to S0376 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 2): proof re-derived; one compressed step made explicit there: $\alpha_1\propto\alpha_2$ is excluded by the first part of the argument with the two registers exchanged (two terms with independent $\alpha$'s force $\psi'\propto\beta_3$ or $c_3=0$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
