---
id: S0923
aliases: [S0923]
kind: lemma
title: block coordinates of same-mode chain spans - leaf coefficient (z+nu)/2, siblings congruent mod R, each level halves
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0562, S0920]
related: [S0663, S0921, S0922, S0660]
proofs: [attacks/round29-depth/16-zero-one-chains.md]
referees: [attacks/round29-depth/20-referee-16.md, attacks/round36-referee/referee-N60.md]
superseded_by:
tags: [chain, 2-adic, depth, coordinates, round29]
statement_sha: 0952728e735c655f
---

## Statement

Let $V$ be the span of a same-mode sign chain ([[S0920]]) and $v=\sum_Fx_FB_F+\sum_by_bu'_b\ (+\,x_uu^0)\in V$. For a block $b$ at level $\ge1$ with parent flat $F_b$, child cells $F'_j$ (values $g_j$) and $N$-cell (value $\nu$), resp. for a final block with $Z$-cell value $z$:
$$g_j=\epsilon_b(x_{F_b}+y_b+x_{F'_j}),\qquad z=\epsilon_b(x_{F_b}+y_b),\qquad\nu=\epsilon_b(x_{F_b}-y_b),$$
where $\epsilon_b$ is the constant value of $\epsilon_k$ on $b$. Consequently $x_{F_b}=\epsilon_b(z+\nu)/2$ on final blocks, $x_{F'_j}-x_{F'_1}=\epsilon_b(g_j-g_1)$ and $x_{F_b}=\frac12(\epsilon_b(g_1+\nu)-x_{F'_1})$ on internal blocks; for $v\in L_V$ all children of a block have coefficients congruent modulo $R$, and $v(x_{F'_1})=-e<0$ implies $v(x_{F_b})=-e-2$.

## Description

The coordinate form behind Step 2 of [[S0663]] for every same-mode chain: depth enters as a denominator $2$ at some block and doubles once per level towards the root. For a $0/1$ vector the full depth needs the *half-block pattern* (exactly one of the two cells) on a final block. Used in route 16 to explain why the leaf deficit of codimension-$2$ chains is returned by the parent ([[S0922]]).

## Evidence

- `attacks/round29-depth/16-zero-one-chains.md` Lemma 3.1 and the Reading after it.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed Correct by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 4). Notes: the formulas hold for any representation of $v$ in the pieces; with the analogous recursion for $y_b$ and for $x_u$ at level $0$ they give $L_V\subseteq\varpi^{-2(L+1)}L_B$, so $a_{\max}\le2(L+1)$ for every same-mode chain; the half-block pattern is a necessary (not sufficient) condition for depth $2(L+1)$. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N60.md`): Minor. Formulas hold. The $\nu$-dependent consequences need $N_b\ne\emptyset$, which the sealed phrase "N-cell (value $\nu$)" supplies only implicitly; without it the valuation clause fails (example in the notes). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
