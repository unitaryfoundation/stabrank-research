---
id: S37170
aliases: [S37170]
kind: proposition
title: S0339 at even shapes implies NP, NP-B-poly and its existence form at every even shape - profile-minimal optimal decompositions of W_a x W_b are then exact grid partitions
status: proved
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S37103]
assumes: []
concludes: []
related: [S36476, S36822, S37105, S36823, S37106, S1125, S0356, S36863, S0339]
proofs: [attacks/round55-beyond-linear/21-referee-19.md]
referees: []
superseded_by:
tags: [W-state, product, padding, reduction, restatement-check, second-layer]
lean:
statement_sha: 854c158794c18d74
---

## Statement

Suppose $\gamma(a,b)=\chi(W_a\otimes W_b)\ge ab/4$ for all even $a,b\ge2$. Then for all even $a,b\ge2$, every set $T$ of $\gamma(a,b)$ pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_{u\in T}c_uu=W_a\otimes W_b$, whose vector $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets, consists of states of support dimension at most $2$ whose supports are pairwise disjoint with union $\{e_i+e_j:i\in B_1,\ j\in B_2\}$. In particular no $t\in T$ and no $P\subseteq T\setminus\{t\}$ satisfy $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$, so the conclusions of S36476 (with $p_0\equiv0$), of S36822 (any $A$, $p_*$) and of S37105 hold at every even shape $(a,b)$.

## Description

Proof: at even shapes the product decomposition (terms $\omega_I\otimes\omega_J$ over pairs $I\subseteq B_1$, $J\subseteq B_2$) has $ab/4$ terms, so the hypothesis makes it optimal and S37103 applies verbatim. Why it is recorded: it is the restatement check for the padding hypotheses. The descents of S36823 and S37106 start at $(m,m)$ and remove two coordinates of one block per stage, so from even $m$ they visit only even shapes; hence S36822 or S37105 restricted to even shapes already gives S1125 (for odd $m$ use $\gamma(m,m)\ge\gamma(m-1,m-1)$), and the even part of S0339, a lower bound on $\gamma$, implies that restriction. So the sentence "no lower bound on $\gamma$ implies it" in the Descriptions of S36476, S36822 and S37105 is false for the part the descents use; the correct form is "no lower bound short of the exact even-shape values of S0339 is known to imply it". This does not make these hypotheses restatements of S1125: S0339 is quadratic (via S0356 it gives $c^*_2\ge\frac18$ directly), far stronger than S1125, and neither S1125 nor S0338 is known to imply them. Not a route. The hypothesis is the even part of S0339, which S0339 implies; `concludes` is empty because the conclusions are even-shape restrictions of S36476, S36822, S37105, which have no cards of their own.

## Evidence

`attacks/round55-beyond-linear/21-referee-19.md`, Sections 1.4 and 1.6 (restatement check of S37105); proof of S37103 in `attacks/round55-beyond-linear/19-LNP0-adversary.md`, Section 1.4 (Proposition 4).

## History

- 2026-11-23 created in round 55 by referee 21 (referee of line 19).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); one-sided assumes/concludes moved to related: S0339; proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
