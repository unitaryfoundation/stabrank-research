---
id: S33254
aliases: [S33254]
kind: proposition
title: decompositions of psi_{3,b} by permutation terms (Schmidt rank 4, L-classical, R-support of dimension 2) need at least 16b/15 terms
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0326, S32801]
related: [S33252, S32802, S32940]
proofs: [attacks/round52-first-rungs/14-pure-case-adversary.md]
referees: [attacks/round52-first-rungs/28-referee-14.md]
superseded_by:
tags: [W-state, lower-bound, entangled-terms]
lean:
statement_sha: 84aaaa30dfffa600
---

## Statement

Call $t\in\mathcal D(3,b)$ a permutation term if $t=\sum_{x\in P}\mu(x)|x\rangle|\varpi(x)\rangle$ with $P=\{e_1,e_2,e_3,111\}$, $\mu(x)\ne0$ and $\varpi$ an injective affine map from $P$ into $\mathbb F_2^b$. If $\psi_{3,b}$ lies in the span of $N$ permutation terms, then $N\ge\frac{16}{15}b$.

## Description

Route file Section 2.6, Proposition 6. Permutation terms are the class-(X) terms of [[S32801]] with $R$-dimension $2$; the four terms of [[S33252]] are of this kind, so in this class the slope lies in $[\frac{16}{15},\frac43]$. Proof by coverage: each term meets each row $e_k$ in one string; a *full* term meets three unit strings $f_{j_1},f_{j_2},f_{j_3}$ and puts junk at $f_{j_1}+f_{j_2}+f_{j_3}$ in the row $111$. A column met exactly once in each row by full terms forces unit-modulus coefficients there, and then some triple carries an odd number of full terms, whose junk (an odd sum of fourth roots of unity) needs a non-full witness. Optimising over the numbers of tight columns and of columns met by non-full terms gives $\frac{16}{15}$. The bound is far above $\frac12$, so this class is not where a counterexample to R1 can live; it is the class of the best pure construction.

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Proposition 6.

## History

- 2026-11-21 created in round 52 by line 14.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/28-referee-14.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
