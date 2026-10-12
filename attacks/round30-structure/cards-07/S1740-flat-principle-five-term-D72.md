---
id: S1740
aliases: [S1740]
kind: lemma
title: flat principle at (7,2) - a flat F missed by k terms of a five-term decomposition has chi(t restricted to F) <= 5 - k, at equality the visible terms are an optimal decomposition of the restriction, and if those are shallow the top class is a same-flat pair missing F
status: proved
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0316, S0328, S0346, S0373, S0767, S1180]
assumes: []
concludes: []
related: [S0185, S0371, S0722, S1181, S1624, S0372, S0325]
proofs: [attacks/round30-structure/07-chi-D72-finish.md]
referees: []
superseded_by:
tags: [Dicke, 2-adic, slice-and-lift, structure]
---

## Statement

Let $t=\mathbf 1_{\Lambda_2}$ on $\mathbb F_2^7$ and $t=\sum_{j\le5}c_js_j$ a decomposition into primitive stabilizer states with supports $A_j$ (all inside $E=\{|x|\text{ even}\}$), depth $D$ and top class $I_0$. For a flat $F\subseteq E$ put $r_F=\chi(t|_F)$ and $\mathrm{Inv}(F)=\{j:A_j\cap F=\emptyset\}$. Then (a) $|\mathrm{Inv}(F)|\le5-r_F$; (b) if $|\mathrm{Inv}(F)|=5-r_F$, the restrictions $s_j|_F$ ($j\notin\mathrm{Inv}(F)$) are pairwise non-proportional and $t|_F=\sum_{j\notin\mathrm{Inv}(F)}c_j\,s_j|_F$ is an optimal decomposition; (c) if moreover every optimal decomposition of $t|_F$ has depth $\le2$, then $I_0\subseteq\mathrm{Inv}(F)$, so $r_F\le3$, and if $r_F=3$ then $I_0=\mathrm{Inv}(F)=\{j,k\}$ with $A_j=A_k$ and $A_j\cap F=\emptyset$. In particular, if two terms lie inside $\{x_i=1\}$ (resp. $\{x_i=0\}$) for some $i$, they form the whole top class, lie on one flat, and the other three restrict to the unique optimal decomposition of $D^6_2$ (resp. to an optimal decomposition of $W_6$).

## Description

The slice lemma ([[S0373]]) at a general flat, combined with the depth bound $D\ge3$ ([[S1180]] and [[S0767]]) and relation (0) of [[S0346]]. Proof: restriction to a flat (an intersection of hyperplanes, each a coordinate after a CNOT chart change) maps primitive stabilizer states to primitive stabilizer states or $0$, so the visible restrictions decompose $t|_F$; at equality, merging two proportional restrictions would decompose $t|_F$ with fewer than $r_F$ terms, and all $c_j\neq0$ because $\chi(t)\ge5$ ([[S0328]]); in (c) the visible coefficients have valuation $\ge-2>-D$, so the top class (valuation $-D$, at least two members by relation (0)) is invisible. The coordinate case uses $D^6_2$ (unique, depth $2$, [[S0371]], [[S0722]]) and $W_6$ (every optimal decomposition of depth $\le2$, [[S0185]](v)); it is route 29's profile lemma and Remark 2.6 with the top class located. For the type-3 sides $\{x_a+x_b+x_c=1\}$ ($W_3\otimes W_4$, rank $4$, [[S0372]]) part (c) does NOT apply: 144 of its 11,208 optimal decompositions ([[S0325]]) have depth $4$. What (a), (b) and the valuations still give there: if exactly one term misses $\{x_a+x_b+x_c=1\}$, the other four restrict to one of those 144 and $D=4$.

## Evidence

`attacks/round30-structure/07-chi-D72-finish.md` Lemma 4.1, Corollary 4.2; depths of the $W_3\otimes W_4$ list: `scripts/r30_07_psi34depth.py` (reads the private analysis file of [[S0325]] locally; output 325 orbits of depth 2, 130 of depth 0, 28 of depth 4).

## History

- 2026-10-10 created in round 30 by route 07.
