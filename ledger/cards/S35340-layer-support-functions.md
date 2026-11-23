---
id: S35340
aliases: [S35340]
kind: definition
title: layer support functions S_k(K), T_k(K), N_k(K), exponents beta_k and PG_k(beta)
status: stated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S34739, S35211, S34132]
proofs: []
referees: []
superseded_by:
tags: [Dicke, support-rank, definition, ladder]
lean:
statement_sha: a299c0d525fffa28
---

## Statement

For $k\ge0$ let $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$, $\Lambda_{\le k}=\Lambda_0\cup\dots\cup\Lambda_k$, $M^{(k)}=\{x:|x|\equiv k\ (4)\}$, $E^{(k)}=M^{(k)}\setminus\Lambda_k$ and $E^{(k)}_+=\{x:|x|\equiv k\ (4),\ |x|\ge k+4\}$. With suprema over all $n$:
- $S_k(K)$ is the largest $|\mathrm{supp}\,g|$ of a nonzero $g\in\mathbb C^{2^n}$ supported in $\Lambda_k$ with $\chi(g)\le K$;
- $T_k(K)$ is the largest $|\mathrm{supp}\,h\cap\Lambda_k|$ of an $h$ supported in $\Lambda_{\le k}$ with $\chi(h)\le K$;
- $N_k(K)$ (resp. $N^+_k(K)$) is the largest number of points of $\Lambda_k$ where a linear combination of at most $K$ stabilizer states vanishing on $E^{(k)}$ (resp. on $E^{(k)}_+$) is nonzero.

$\beta_k=\limsup_{K\to\infty}\log S_k(K)/\log K$, and PG$_k(\beta)$ is the statement that $S_k(K)\le CK^\beta$ for some $C$ and all $K\ge1$.

## Description

The support form of the polynomial group lemma at every layer. $N_3=N^+_3$ is the function $N$ of [[S34739]] and [[S35211]]; for $k\le3$, $E^{(k)}=E^{(k)}_+$. For $k\ge4$ the two-sided set $E^{(k)}$ also contains the weights $k-4,k-8,\dots$; it is the natural set for the Dicke problem (a decomposition of $\delta_{n,k}$ vanishes on it). PG$_k(\beta)$ says: every vector supported on the weight-$k$ layer, with arbitrary coefficients, has $\chi(g)\ge(|\mathrm{supp}\,g|/C)^{1/\beta}$. Known: $S_1(K)=2K$ ([[S35346]]), $S_k\le T_k\le(k+1)K(K+1)\cdots(K+k-1)$ ([[S35342]]), so $1=\beta_1\le\beta_2\le\dots$ and $\beta_k\le k$ ([[S35345]]); $S_k\le N_k\le S_k(2K)$ ([[S35341]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.1.

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
