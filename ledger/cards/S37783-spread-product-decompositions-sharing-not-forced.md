---
id: S37783
aliases: [S37783]
kind: proposition
title: spread product decompositions - W_m (x) W_m and W_m^(x)3 (m = 2^r, r >= 3) have product-size decompositions with pairwise distinct block pairs, every block Pauli projector dropping at most 1, resp. m/2, terms
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337]
assumes: []
concludes: []
related: [S0336, S0339, S37103, S37782, S37784, S37785, S35821]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: []
superseded_by: S37940
tags: [W-state, product, construction, adversary, sharing, barrier]
lean:
statement_sha: 6947da04c3b1ae16
---

## Statement

Let $r\ge3$, $m=2^r$, $G=\mathbb F_2^r$ indexing each block, $\pi_{\{i,i'\}}=|e_i\rangle+|e_{i'}\rangle$. Fix $\omega\in\mathbb F_{2^{r-1}}\setminus\{0,1\}$; the pairs $\{(u,0),(\omega u,1)\}$ partition $G=\mathbb F_{2^{r-1}}\times\mathbb F_2$ into $m/2$ pairs $\{s_l,s_l+d_l\}$ with distinct $d_l$.
(a) $W_m\otimes W_m=\sum_{l,x}\pi_{\{x,x+d_l\}}\otimes\pi_{\{s_l+x,\,s_l+x+d_l\}}$ ($x\in G/\langle d_l\rangle$) is a decomposition into $m^2/4$ product states with disjoint supports and pairwise distinct first-block pairs and second-block pairs.
(b) $W_m^{\otimes3}=\sum_{l,x,y}\pi_{\{x,x+d_l\}}\otimes\pi_{\{y,y+d_l\}}\otimes\pi_{\{s_l+x+y,\,s_l+x+y+d_l\}}$ ($(x,y)\in(G/\langle d_l\rangle)^2$) is a decomposition into $m^3/8$ product states with disjoint supports in which every pair of every block occurs in $0$ or $m/2$ terms.
(c) For every Hermitian Pauli $Q$ whose $X$-part has at least two ones in one block and $\epsilon=\pm1$, the drop $|T|-\dim\operatorname{span}\{\frac12(I+\epsilon Q)t:t\in T\}$ ([[S0337]]) is at most $1$ in (a) and at most $m/2$ in (b); in particular $Q$ fixes at most $1$, resp. $m/2$, terms.
(d) In every decomposition of $W_m^{\otimes3}$ ($m$ arbitrary) into $K$ states $\alpha\otimes\beta\otimes(|e_z\rangle+\omega'|e_{z'}\rangle)$, some Pauli with two $X$-ones in the third block fixes at least $K/(2m^2)$ terms ($\ge m/16$ if all factors are phased pairs or basis states).

## Description

Spread versions of the product decomposition, built from a rainbow perfect matching of $\mathbb F_2^r$: squares and boxes sit on pairs of "anti-diagonals" $\{x+y(+z)\in\{s_l,s_l+d_l\}\}$, and distinct differences make the block pairs distinct. (c): restrict two $X$-ones $i,j$ of $Q$ to $0$; $Qt$ vanishes there, so the span of the projected terms contains the restricted terms, which have disjoint supports and vanish only for terms with pair $\{i,j\}$ in that block. The aligned product has $X_1X_2$ fixing $m/2$ (layer 2) and $m^2/4$ (layer 3) terms.

Meaning: sharing of block factors, the source of the product decompositions' large moves, is not forced. Universal laws "some block projector drops $\ge f$" fail on all zero-sum free decompositions for $f>1$ (layer 2), $f>m/2$ (layer 3); restricted to optimal decompositions they contradict the exact product laws ([[S0339]] at shape $(2^r,2^r)$; $\Gamma(2^r)=8^{r-1}$ at layer 3), see [[S37784]]. Existence forms survive ([[S37785]]). (d) shows $\Theta(m)$ is the forced sharing among products of pairs at layer 3; summed over $m/2$ stages this is the $m^2$ of [[S37782]](b). Duplicate check advised against round-55/56 padding cards ([[S37102]], [[S37103]]).

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.4 (Lemma D0, Proposition D (a)-(d)).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37940 (referee).
