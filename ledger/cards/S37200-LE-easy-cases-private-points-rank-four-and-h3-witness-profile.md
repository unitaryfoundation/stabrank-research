---
id: S37200
aliases: [S37200]
kind: proposition
title: LE easy cases - a top term with a private support point is never padded, LE holds for vectors of rank at most 4 and for the five-term circuit vector h_2, and an LE witness for h_3 is never profile-minimal
status: proved
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S36990, S36991, S37060, S37061]
assumes: []
concludes: []
related: [S37062, S37063, S37104, S37101, S37105, S36863, S36862]
proofs: [attacks/round55-beyond-linear/22-referee-18.md]
referees: []
superseded_by:
tags: [padding, local, switching, W-state, second-layer]
lean:
statement_sha: 8d24c65d4732a9f1
---

## Statement

Say that a sub-sum pads $t\in T$ if some $P\subseteq T\setminus\{t\}$ has $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$, where $T$ is an optimal decomposition $\sum_{u\in T}c_uu$ of a nonzero vector $h$. (a) If some $x\in A_t$ lies in no $A_u$, $u\in T\setminus\{t\}$, no sub-sum pads $t$. (b) If $T$ is profile-minimal (dimension profile lexicographically minimal among optimal decompositions of $h$), no top term of $T$ is padded by a sub-sum with $|P|\le3$; hence if $\chi(h)\le4$, every top term of every profile-minimal optimal decomposition of $h$ is padded by no sub-sum. (c) For $h_2$ of S37060 ($f=2$) there is an optimal decomposition in which no term is padded by any sub-sum. (d) For $h_3$ of S37060, every optimal decomposition having a top term padded by no sub-sum has a term of dimension at least $4$ or at least two terms of dimension $3$.

## Description

Partial answers to question LE (S37062). (a) is immediate: the padding sum equals $c_tt(x)\ne0$ at $x$. (b): a padding sub-sum $S=\{t\}\cup P$ of a top term is, by inheritance (S36991(b), the corrected S36860(b)), a profile-minimal optimal decomposition of $h_S\ne0$ with $t$ top and $h_S|_{A_t}=0$, i.e. a local padding with $|S|\le4$, which S36990 excludes. (c): partition the twelve support points into triples $T_1,T_2,T_3$ and $\{p,q,r\}$, put $s_i=\sum T_i$, $x=p+q+s_3$, and take the 2-flats $T_i\cup\{s_i\}$, $\{p,q,s_3,x\}$, $\{r,s_1,s_2,x\}$ with real $\pm1$ values (1.3(b) of `18-LNP0.md`, the switched type of S37104); coverage of the support is exact and each term contains support points, so each term has a private point and (a) applies. (d) restates S37060(b) and S37061: optimal decompositions of $h_3$ with all dimensions at most $3$ and at most one 3-dimensional term have profile $(n_3,n_2)=(1,8)$ and pad their unique top term. So the first test of LE at $h_3$ is a decomposition of strictly higher profile; natural candidates (gluing decompositions of two halves, replacing the top term and a petal, a 4-flat with four support points) fail, see the Evidence. Not norm-based.

## Evidence

`attacks/round55-beyond-linear/22-referee-18.md`, Section 1.4, items (O1)-(O3). Part (c) also follows from S37104 together with (a).

## History

- 2026-11-23 created in round 55 by referee 22 (of line 18).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
