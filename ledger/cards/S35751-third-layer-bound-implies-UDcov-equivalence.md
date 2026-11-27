---
id: S35751
aliases: [S35751]
kind: theorem
title: reduction - chi(D^n_3) >= c n^(3/(1+3 gamma)) implies UDcov (S35657) with exponent gamma, so S35657 is equivalent to the bound it implies and S33281 is equivalent to S35657 for some gamma < 2/3
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S33281]
concludes: [S35750]
related: [S35658, S35750, S35650, S35614, S35615]
proofs: [attacks/round53-pg/16-referee-13.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, padding, covering, reduction]
lean:
statement_sha: 6afffa008a22ee0d
---

## Statement

(a) Let $\gamma\in(0,1]$ and $c_0>0$. If $\chi(D^n_3)\ge c_0n^{3/(1+3\gamma)}$ for all large $n$, then [[S35657]] holds with exponent $\gamma$ and $C=\max\big(2,(2048/c_0^{1+3\gamma})^{1/3}\big)$, and the witness $T$ can be taken to be a set of pairwise non-proportional odd stabilizer states with $\delta_{n,3}=\sum_{t\in T}c_tt$, all $c_t\ne0$.
(b) Hence S35657 with exponent $\gamma$ holds for some $C$ if and only if $\chi(D^n_3)\ge cn^{3/(1+3\gamma)}$ for some $c>0$ and all large $n$; and [[S33281]] holds if and only if S35657 holds for some $\gamma<\frac23$ and some $C$.

## Description

Low-dimensional padding. Let $\chi=\chi(D^n_3)$, $D=\lfloor C\chi^\gamma\rfloor$. If $D\ge n-1$ any optimal odd decomposition is a witness. Otherwise cut $[n]$ into $b\ge4$ blocks of size $\le\lfloor(D+1)/3\rfloor$; for each union $S$ of three blocks the odd flat $F_S=\{x\in\mathrm{Odd}:\mathrm{supp}\,x\subseteq S\}$ has dimension $|S|-1\le D$ and contains every triple inside $S$, and every triple lies in some $S$. Add $\lambda_S(\mathbf 1_{F_S}-\mathbf 1_{F_S\cap\{x_i=0\}}-\mathbf 1_{F_S\cap\{x_i=1\}})$ ($i\in S$) to an optimal odd decomposition with generic $\lambda_S$ (the merged coefficient of $\mathbf 1_{F_S}$ is an affine function with coefficient $1$ on $\lambda_S$). The new decomposition has at most $\chi+3\binom b3\le\chi+2048n^3/(C^3\chi^{3\gamma})\le\chi(1+2048/(C^3c_0^{1+3\gamma}))\le C\chi$ terms. (b): (a) with [[S35658]]; for $\epsilon\in(0,2)$ take $\gamma=\frac{2-\epsilon}{3(1+\epsilon)}$.

Meaning: S35657 is not a structural hypothesis but the third-layer bound restated, exactly as [[S35650]] makes the face-dimension target UD equivalent to the near-quadratic bound. The non-degenerate existential form is [[S35750]] (optimal decompositions). Line 12's [[S35614]] (all covering terms low) is not trivialised this way.

## Evidence

`attacks/round53-pg/16-referee-13.md`, Section 1, verdict on S35657 (full proof with the arithmetic).

## History

- 2026-11-22 created in round 53 by referee line 16 (review of line 13).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
