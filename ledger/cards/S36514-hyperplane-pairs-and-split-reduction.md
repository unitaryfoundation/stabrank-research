---
id: S36514
aliases: [S36514]
kind: proposition
title: hyperplane pairs and split reduction - same-support two-term paddings are hyperplane pairs, restriction keeps or collapses them, and every decomposition rewrites without growing into one whose only hyperplane pairs are disjoint halves
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S34250, S35821]
assumes: []
concludes: []
related: [S36090, S36512, S36513, S36515, S36331]
proofs: [attacks/round55-beyond-linear/02-random-restrictions.md]
referees: [attacks/round55-beyond-linear/08-referee-02.md]
superseded_by:
tags: [restriction, padding, normal-form, cancellation, second-layer]
lean:
statement_sha: cc39c8c6d0063000
---

## Statement

Call non-proportional stabilizer states $u_0,u_1$ a hyperplane pair if for some stabilizer state $s$ with support a flat $A$ and some affine functional $h$ non-constant on $A$, $\mathrm{span}\{u_0,u_1\}=\mathrm{span}\{s\mathbf 1_{A\cap\{h=0\}},s\mathbf 1_{A\cap\{h=1\}}\}$ (the two states on the right are its halves). (a) If $t=\alpha u_0+\beta u_1$ for stabilizer states $t,u_0,u_1$ with $\alpha\beta\ne0$, $u_0\not\propto u_1$ and $A_{u_0}=A_{u_1}=A_t$, then $u_1/u_0$ equals $\kappa(-1)^h$ or $\kappa i^h$ on $A_t$ for an affine $0/1$-valued $h$, so $\{u_0,u_1\}$ is a hyperplane pair with halves proportional to $t\mathbf 1_{h=0},t\mathbf 1_{h=1}$. (b) For a hyperplane pair and any restriction $\langle\beta_R|$, the restricted states span the restricted halves; the pair stays a hyperplane pair unless $h$ is constant on the restricted support (or it is empty). (c) Every decomposition $T$ of a vector $\phi$ can be rewritten into a decomposition $T'$ of $\phi$ with $|T'|\le|T|$ in which every hyperplane pair of terms is a pair of halves; if $T$ is optimal so is $T'$.

## Description

Normal form against cheap paddings. Cut pairs by a hyperplane, carving pairs ([[S36090]]), linear twins $(t,Z^at)$ and the twins of [[S36512]] are hyperplane pairs; cut pairs of codimension $\ge2$ are not, and neither is the two-term pad $|00\rangle=\frac12(\mathbf 1-(-1)^{(1+x_1)(1+x_2)})$, whose supports are larger than the padded state. Proofs: (a) the ratio takes two values (two circles meet in at most two points), and a squaring argument ($i^f$ a stabilizer phase forces $f$ affine) makes the level sets affine; (b) linearity; (c) replace a non-half hyperplane pair by its halves and use the potential $\sum_u2^{\dim A_u}$, which drops by at least $2^{\dim A-1}$. Consequences: after a restriction, split reduction undoes the twin padding (the halves have disjoint supports and are not partners on each other's faces), so "restrict, split-reduce, find a lonely term" escapes [[S36513]]; for a term whose support is a coordinate flat, every two-term pad by supports containing it collapses (to a same-support pad, hence to halves after reduction) unless a new direction survives, which under the restriction keeping each coordinate with probability $q$ happens with probability $\le(2^j-1)q$ for $j$ new directions. Cost of a hyperplane pair: one R5 move (rate 1) via $\mathrm{Stab}(s)\cap C(Z^h)$, and cut-family rates never grow under restriction.

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 1.5 (Proposition E, Lemma F, Consequences).

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
