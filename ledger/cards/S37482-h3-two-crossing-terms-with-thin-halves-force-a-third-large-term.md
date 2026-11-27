---
id: S37482
aliases: [S37482]
kind: proposition
title: petal vector h_3 - if exactly two terms of an optimal decomposition cross a half-split of the a-register and each of their halves holds at most one support point, another term has dimension at least three
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001, S37060]
assumes: []
concludes: []
related: [S37341, S37200, S37062, S37061]
proofs: [attacks/round56-milestone/07-referee-03.md]
referees: []
superseded_by:
tags: [padding, local, W-state, second-layer, structure]
lean:
statement_sha: ca7a5fd92f92a363
---

## Statement

Let $h_3$ be the vector of S37060 on qubits $(a,y)$, $a\in\mathbb F_2^3$, with support $\mathcal P$, and let $D$ be an optimal decomposition of $h_3$. Let $\ell\ne0$ be a linear functional on $\mathbb F_2^3$, $R_0=\ker\ell$, $R_1=\mathbb F_2^3\setminus R_0$, $H_c=\{(a,y):\ell(a)=c\}$ and $S_c=\mathrm{aff}(\mathcal P\cap H_c)$. Suppose exactly two terms $\Theta_1,\Theta_2\in D$ meet both $H_0$ and $H_1$, and each $A_{\Theta_i}\cap H_c$ ($i\in\{1,2\}$, $c\in\{0,1\}$) contains at most one point of $\mathcal P$. Then some term of $D\setminus\{\Theta_1,\Theta_2\}$ has support dimension at least $3$. The hypothesis on the halves holds whenever $A_{\Theta_i}\cap H_c\subseteq S_c$ for $c=0,1$.

## Description

Repairs item (E2) of line 03 of round 56 (`03-canonical-choice.md` §1.4), which treated the gluing of two half decompositions by two crossing 3-flats through an unverified classification of the 5-term decompositions of the 12-circuit halves. Proof: the other seven terms lie in one half each, so one half $H_c$ contains at most three of them; its 12 support points $\mathcal P\cap H_c=T_{R_c}$ must each be covered; the two crossing halves cover at most two, and a term of dimension $\le2$ covers at most three (four points of a 2-flat would be a 4-point affine relation, while relations of $\mathcal P$ have size $\ge12$), so $2+3\cdot3=11<12$ unless one of those terms has dimension $\ge3$. Hull case: $\vec S_0\cap\vec S_1=R_0\times0$ ($S_c=R_c\times\bigoplus_{j\in R_c}E_j$), the two halves of a crossing flat are parallel, so they have constant $y$, and a constant-$y$ flat holds at most one support point. Consequence: an optimal decomposition of $h_3$ with no 4-flat and exactly two 3-flats (the lexicographically lowest of the profiles an LE witness can have, S37200(d)) never has these two 3-flats as the only crossing terms of some $\ell$ with halves inside the hulls. LE at $h_3$ (S37062) stays open. Not norm-based.

## Evidence

`attacks/round56-milestone/07-referee-03.md` §1.4 (Proposition R and its proof).

## History

- 2026-11-23 created by referee 07 of round 56 (referee of line 03).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
