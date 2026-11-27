---
id: S34731
aliases: [S34731]
kind: theorem
title: bounded relation size is cubic - if a decomposition of D^n_3 splits into groups each vanishing on the weights 7, 11, ... with at most K large terms, it has at least binom(n,3)/C(K, D_1) terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34730]
assumes: []
concludes: []
related: [S34672, S34732, S34557, S0351, S0312, S34554]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, cubic]
lean:
statement_sha: 75b0046f18ddb1fd
---

## Statement

Let $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$ and $\delta_{n,3}=\sum_{|x|=3}|x\rangle$. Let $T$ be a finite set of stabilizer states with nonzero coefficients such that $\sum_{s\in T}c_ss$ agrees with $\delta_{n,3}$ on $\{x:|x|\equiv3\ (4)\}$. Suppose $T=G_1\sqcup\dots\sqcup G_m$ with $\sum_{s\in G_i}c_ss=0$ on $E_n$ for every $i$. Suppose further that each $G_i$ contains at most $K$ states whose support has odd part of dimension $\ge D_1$. Then $|T|\ge\binom n3/C(K,D_1)$ for a finite constant $C(K,D_1)$ depending only on $K$ and $D_1$. If every $|G_i|\le K$, then $m\ge\binom n3/((2^K-1)\beta(R_K+3))$, with $\beta,R_K$ as in [[S34730]]; this is $\binom n3/26$ for $K=1$ and $\binom n3/2502$ for $K=2$.

## Description

Class (c) of line 68: the essential-junk equations hold through cancelling groups of bounded relation size. Every triple receives value $1$, so some group is nonzero there, and by [[S34730]] a group is nonzero on at most $C(K,D_1)\max(1,m'_i)\le C(K,D_1)|G_i|$ triples. One can take
$$C(K,D_1)=\beta(D_1-1)+(2^K-1)\sup_{m'\ge0}\frac{\beta(R_K+3+\lceil\log_2(1+m'2^{D_1-1})\rceil)}{\max(1,m')}.$$

The theorem covers every decomposition of $D^n_3$, since these agree with $\delta_{n,3}$ everywhere. Variants with the same proof:
- $\sum_iN(|G_i|)\ge\binom n3$ for groups of varying size.
- Overlapping groups, each term used at most $R$ times, give $|T|\ge\binom n3/(RN(K))$.
- Groups of size $K(n)$ with $K\log_2K\le(\frac13-\epsilon)\log_2n$ give $|T|\ge n^{2+3\epsilon-o(1)}$.

Interpolation: $K=1$ is the E-free class [[S34672]], and the general problem is one group with $K=|T|$. The known cubic constructions lie in the class: the [[S0312]] tile is a 3-term cancelling group, and the 6-set sieve blocks are 2-term groups. Any statement that every optimal decomposition is, after adding $R$ terms, in this class would imply the cubic conjecture [[S0351]] (see [[S34732]]).

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
