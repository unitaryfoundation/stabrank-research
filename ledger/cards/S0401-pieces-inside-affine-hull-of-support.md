---
id: S0401
aliases: [S0401]
kind: proposition
title: pieces of rank-attaining decompositions lie in the affine hull of the support (answers S0149 no)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S4223]
related: [S0149, S0204, S0316]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round36-referee/referee-N90.md]
superseded_by:
tags: [exact, exchange, support, symmetry]
statement_sha: 59a9ed7d480d9c44
---

## Statement

Let $f\ne0$ be supported in an affine flat $F\subseteq\mathbb F_2^n$. Then every piece $\tau_l\mathbf 1_{A_l}$ of every rank-attaining decomposition of $f$ has $A_l\subseteq F$. In particular $A_l\subseteq\mathrm{aff}(\mathrm{supp}\,f)$ for every piece.

## Description

Route 03 of round 26, Cor 1.3. For every affine hyperplane $\{b\cdot x=c\}\supseteq F$, $Z^bf=(-1)^cf$, so by [[S0400]] every piece satisfies $Z^bs_l=(-1)^cs_l$, i.e. $A_l\subseteq\{b\cdot x=c\}$; intersect over all such hyperplanes. Answers [[S0149]] in the negative: no rank-attaining decomposition of a vector supported on a flat uses a piece sticking out of the flat (integrality is not needed). Strengthens [[S0204]](2) (pieces meet $F$ with independent restrictions) to containment; for $\mathbf 1_{\Lambda_5}$ every piece lies in the odd-weight coset (the Dicke clause of [[S0316]]). Consequence noted in S0149: a sub-web whose sum lives on a $T$-flat has all its pieces inside that flat, so any local exchange lemma for a single flat is vacuous.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §1, Cor 1.3.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N90.md`): Correct. Prop 1.1 applied to $Z^b$ for each hyperplane containing $F$, with $b\ne0$; a flat is the intersection of those hyperplanes. Uses only the clause of S0400 that stands. |
- 2026-10-31 Edge S0400 re-pointed to S4223: only the eigenvector clause is used; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
