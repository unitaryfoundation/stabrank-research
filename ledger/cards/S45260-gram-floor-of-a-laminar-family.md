---
id: S45260
aliases: [S45260]
kind: lemma
title: Gram floor of a laminar family - if every member keeps a fraction theta of its measure outside its children, the normalised indicators have Gram least eigenvalue at least theta/(4 - 2 theta)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: []
assumes: []
concludes: []
related: [S4543, S45261, S45262, S44580]
proofs: [attacks/auto-S43742-tree-lists/README.md#01-laminar-floor]
referees: [attacks/auto-S43742-tree-lists/referees.md#08-referee-s45260]
superseded_by:
tags: [gram, conditioning, laminar, product-list, NORM-BASED]
lean:
statement_sha: 11ff5aeb84796a51
---

## Statement

Let $X$ be a finite set with positive weights, $\mu$ the resulting measure, and $\mathcal F$ a finite family of distinct subsets of $X$ of positive measure that is laminar: any two members are disjoint or nested. For $D\in\mathcal F$ the children of $D$ are the maximal members of $\mathcal F$ properly contained in $D$, and $\mathrm{reg}(D)$ is $D$ minus the union of its children. Let $0<\theta\le1$ and suppose $\mu(\mathrm{reg}(D))\ge\theta\,\mu(D)$ for every $D\in\mathcal F$. Then the Gram matrix of the unit vectors $\mu(D)^{-1/2}1_D\in L^2(\mu)$, $D\in\mathcal F$, has least eigenvalue at least $\theta/(4-2\theta)$.

## Description

A laminar list is well conditioned unless some member is almost tiled by its children, and that is the only obstruction. Proof: a combination $g=\sum a_D\mu(D)^{-1/2}1_D$ is constant on each region, equal to $b_D=\sum_{C\supseteq D}a_C\mu(C)^{-1/2}$, so $\|g\|^2\ge\theta\sum\mu(D)|b_D|^2$; and $a_D=\mu(D)^{1/2}(b_D-b_{p(D)})$ with the children of a parent covering at most $(1-\theta)$ of it.

Use: product stabilizer lists over an alphabet $|0\rangle,|1\rangle,a_j$ are families of subcubes of $\mathbb F_2^n$ with the counting measure (dictionary in `attacks/auto-S43742-tree-lists/README.md`). In the ill-conditioned lists of [[S44580]] one member is tiled by the others up to a fraction $2^{1-N}$ of its points; [[S45261]] chooses a laminar frame with $\theta=\frac12$ instead. Compare [[S4543]] (3), a floor for trees of phases on independent blocks.

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#01-laminar-floor`. Numerical check: `attacks/auto-S43742-tree-lists/check_tree_frame.py` (400 random weighted laminar families, least ratio to the bound $1.36$).

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`08-referee-S45260`): Correct, no required fixes, checked by hand; it notes that a long chain gives $\lambda_{\min}\to0.1716$ at $\theta=\frac12$ against the bound $\frac16$. The optional remark (why a member has only one parent) was added to the proof. Status refereed.
