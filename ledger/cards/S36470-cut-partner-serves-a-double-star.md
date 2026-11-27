---
id: S36470
aliases: [S36470]
kind: lemma
title: double stars - the pair-faces of a maximal term served by one cut partner all meet a fixed 2-set; a star in the cut case, 2-element vertex covers of a quadratic monomial graph in the phase case
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36092]
assumes: []
concludes: []
related: [S36091, S36471, S36472, S36331, S36371]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, alignment, multi-face, cut-partner, second-layer]
lean:
statement_sha: 1db35103033148be
---

## Statement

Let $T$ be a finite set of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$, $t\in T$ with $\dim A_u\le\dim A_t$ for all $u\in T$, $B$ a set of coordinates, $p=\dim\pi_B(A_t)\ge2$, and $I_B\subseteq B$ a set of $p$ coordinates whose restrictions to $A_t$ are affinely independent. For $k\ne l\in I_B$ put $W_{kl}=A_t\cap\{x_k=x_l=1\}$, and for $u\in T\setminus\{t\}$ let $E_u$ be the set of pairs $\{k,l\}$ with $W_{kl}\subseteq A_u$ and $c_tt+c_uu\equiv0$ on $W_{kl}$. If $E_u\ne\emptyset$, there are $a\ne b\in I_B$ such that every pair in $E_u$ meets $\{a,b\}$. Moreover, if $A_u\not\supseteq A_t$ then all pairs in $E_u$ share one index.

## Description

Checks the coordinator's sketch of round 55 (true). Cut case: a flat containing two disjoint faces, or the three faces of a triangle, contains all directions of $A_t$; so $E_u$ is a star. Phase case ($A_u=A_t$ by maximality): $\theta=-(c_u/c_t)u/t=\kappa i^{\ell}(-1)^q$ equals $1$ on the served faces; on a slice of the coordinates outside $I_B$, squaring makes the linear part supported on the common vertex of $E_u$ (so $E_u$ is a star, or the linear part vanishes), then $\theta=(-1)^{q'}$ with $q'$ of degree $\le2$; substituting $y=y'+\mathbf 1$, a multilinear polynomial vanishing on $\{y'_k=y'_l=0\}$ has every monomial divisible by $y'_k$ or $y'_l$, so each served pair is a vertex cover of the monomial graph (loops for linear monomials) of a nonzero polynomial: inside a double star $D(a,b)$ ($2p-3$ pairs). Sharp: $(-1)^{(1+y_a)(1+y_b)}$ serves all of $D(a,b)$; 4-cycles and triangles also occur. Consequence: if every pair has a cut partner there are at least $\lceil(p-1)/2\rceil$ distinct ones (the 2-sets cover all edges of $K_p$), replacing the Ramsey count of the round-54 referee; see S36471.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 1.1 (Lemma 1, proof and sharpness).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
