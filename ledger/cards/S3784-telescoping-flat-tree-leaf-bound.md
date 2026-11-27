---
id: S3784
aliases: [S3784]
kind: proposition
title: Leaf, piece and codimension bounds for a telescoping flat-complement tree
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2360]
assumes: []
concludes: []
related: [S2363, S2888, S0543]
proofs: [attacks/round35-repair/W2-A-note.md#sec-4]
referees: [attacks/round37-referee/referee-R05.md]
superseded_by:
tags: [round35, telescoping-tree, affine-flats, leaf-bound]
lean:
statement_sha: fff5a861370f41f9
---

## Statement

Let $\mathcal T$ be a finite rooted tree of affine flats with root $\mathbb F_2^n$, and let $M$ assign to each node a non-negative integer, with $M(\text{root})=M_0$. Let $I_*\ge0$, $m_*,r_{\min}\ge1$ be integers with $M_0>I_*$. Suppose each node $F$ with $M(F)>I_*$ is internal and is split as $F=A\sqcup F_1\sqcup\dots\sqcup F_m$ as in S2360(1), with $1\le m\le m_*$, $\mathrm{codim}_FA=m$, $\mathrm{codim}_FF_j=j$, $M(A)\le I_*$ and $M(F_j)\le M(F)-r_{\min}$, and each node with $M(F)\le I_*$ is a leaf. Put $e=\lceil(M_0-I_*)/r_{\min}\rceil$. Then
$$|\text{leaves}|\le(m_*+1)^e,\qquad\sum_{\text{leaves }L}M(L)\le I_*(m_*+1)^e,\qquad\max_{\text{nodes}}\mathrm{codim}\le m_*e.$$

## Description

Successor of S2363(2), which R01 found correct for $M_0>I_*$. What changed: the hypothesis $M_0>I_*$ is added, since for $M_0\le I_*-r_{\min}$ the sealed exponent is negative while one leaf exists; and the codimension count now includes the final code step. The statement is abstract: $M$ is any node weight with the two decrease properties, for instance the number of surviving pieces.

The route's Theorem 4.1(2) is a different count, kept in S2888(2). No listed dependent uses this form; it replaces the inline bound of the root.

Proof: every root-to-leaf path has at most $e$ edges; each adds at most $m_*$ to the codimension; a node of height $h$ has at most $1+m_*\ell(h-1)$ leaves below it.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 4.
- `attacks/round35-repair/referee-R01.md`, S2363.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2363(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R05.md`): Correct. Paths have at most $e$ edges, each adds at most $m_*$ to codimension, $\ell(h)\le1+m_*\ell(h-1)$ gives $(m_*+1)^e$; every leaf has $M\le I_*$. All three bounds check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
