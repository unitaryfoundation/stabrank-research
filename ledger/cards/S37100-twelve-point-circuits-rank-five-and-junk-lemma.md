---
id: S37100
aliases: [S37100]
kind: lemma
title: twelve-point affine circuits - a vector supported on a 12-point circuit with mu4 values has rank at least 5, and every 5-term decomposition of it into flats of dimension at most 2 uses only 2-flats
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0030]
assumes: []
concludes: []
related: [S37101, S36863, S36990, S36865]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [padding, local, exact-values, W-state, junk, second-layer]
lean:
statement_sha: 11a76ad03f368d8f
---

## Statement

Let $X\subseteq\mathbb F_2^n$ with $|X|=12$ be such that the only nonempty $E\subseteq X$ with $|E|$ even and $\sum_{x\in E}x=0$ is $E=X$. Let $g$ be a vector with $\mathrm{supp}\,g=X$ and $g(x)\in\kappa\mu_4$ for all $x\in X$, for one scalar $\kappa\ne0$. Then (a) $\chi(g)\ge5$; (b) if $g=\sum_{k=1}^5c_kw_k$ with stabilizer states $w_k$ whose supports have dimension $\le2$, then every $w_k$ has support dimension exactly $2$.

## Description

(a) For $a\ne b$ in $X$ there is an affine hyperplane $H$ with $H\cap X=X\setminus\{a,b\}$ (the remaining ten points are affinely independent and span a hyperplane of $\mathrm{aff}(X)$ missing $a$ and $b$); $g\mathbf 1_H$ is Clifford-equivalent to $W_{10}$, rank 5 by S0030, and multiplication by $\mathbf 1_H$ maps stabilizer states to stabilizer states or $0$. (b) Junk lemma, by counting: a 2-flat holds at most 3 points of $X$; a 3-rich 2-flat has an apex outside $X$, distinct 3-rich flats have distinct apexes, and every junk point must be covered twice. If some term has dimension $\le1$, there are $s\in\{2,3\}$ distinct 3-rich flats and the poor terms must cover their apexes; every way of doing so forces an affine relation among 8 or 10 points of $X$. The amplitude hypothesis is used only in (a). Used for the five-term local padding S37101: it gives optimality and profile-minimality there. The edge set of any 12-cycle in $K_{a,b}$, read as the points $e_i+e_j$, is such an $X$ (affine relations among grid points are exactly the even subgraphs).

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Section 1.1 (facts (i)-(iv), Lemma J, rank bound in the proof of Theorem 1).

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
