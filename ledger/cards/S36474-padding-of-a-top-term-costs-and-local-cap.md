---
id: S36474
aliases: [S36474]
kind: proposition
title: padding of a top term - in an optimal decomposition a top term cancelled on its support by r other terms needs r >= 3 and overhang sum of e >= r+1 (r+2 if profile-minimal); paddings exist locally and cap every single-term argument at rate (r+1)/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36091, S36371]
assumes: []
concludes: []
related: [S36473, S36476, S36331, S36330, S33801, S35970]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, padding, re-basing, barrier, second-layer]
lean:
statement_sha: 98c18937828c8e45
---

## Statement

Let $T$ be a set of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_Tc_uu=\phi$, minimal in size among all such sets with sum $\phi$. Let $t\in T$ with $d=\dim A_t\ge\dim A_u$ for all $u\in T$, and $P=\{u_1,\dots,u_r\}\subseteq T\setminus\{t\}$ with $A_t\cap A_{u_j}\ne\emptyset$ and $c_tt+\sum_jc_{u_j}u_j\equiv0$ on $A_t$. Put $e_j=\dim(V_t+V_{u_j})-d$. Then $r\ge3$ and $\sum_je_j\ge r+1$; if in addition $T$ minimizes the vector $(n_D)_{D\ \rm decreasing}$, $n_D=\#\{u\in T:\dim A_u=D\}$, lexicographically among such minimal sets, then $\sum_je_j\ge r+2$. Conversely, for every $d\ge2$ there are four stabilizer states $t,u_1,u_2,u_3$ of dimension $d$ on $d+2$ qubits, pairwise non-proportional, with $t+u_1+u_2+u_3\equiv0$ on $A_t$.

## Description

Case (B) of S36473. The overhang $c_tt+\sum c_ju_j=\sum_jc_ju_j\mathbf 1_{A_{u_j}\setminus F_j}$ is a combination of $\le\sum e_j$ stabilizer states of dimension $<d$ (a flat minus a subflat of codimension $e$ is $e$ disjoint flats), so optimality and profile-minimality give the bounds; $r=2$ fails by a covering argument and the level-set bound of S36371(ii). Example: $t=\mathbf 1_{y=0}$, $u_1=-\mathbf 1_{\{y_2=0,y_1=z_1\}}$, $u_2=-\mathbf 1_{\{y_1=z_1+1,y_2=z_2\}}$, $u_3=-\mathbf 1_{\{y_1=z_1+1,y_2=z_2+1\}}$ (phases off $A_t$ free). A padding is a near cluster sharing one block-directed Pauli (rate exactly $\frac{r+1}2$, as in S36331(i)), and every face of $t$ is cleaned inside it: so no argument that reads only a top term, its cleaners and the face identity certifies more than rate $\frac{r+1}2$. Padding is a re-basing: $t$ is traded for $\ge r+2$ smaller overhang pieces off $A_t$. At layer 1 it cannot occur in optimal decompositions of $W_m$ (S33801). Whether it occurs in optimal decompositions of $W_a\otimes W_b$ with large top terms is S36476.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 1.6 (Proposition 6).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
