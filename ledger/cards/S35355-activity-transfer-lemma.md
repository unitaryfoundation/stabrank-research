---
id: S35355
aliases: [S35355]
kind: lemma
title: activity transfer - the weight-(k+1) support of g is at most the sum over a cover C of T_k(K_j), K_j the number of decomposition terms active at j
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S35342, S35354, S35357, S35358]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, support-rank, ladder, transfer]
lean:
statement_sha: ce06637c60cf59ea
---

## Statement

Let $k\ge0$, let $g$ be supported in $\{x:|x|\le k+1\}$, let $g=\sum_{s\in T}c_ss$ be any decomposition into $L=|T|$ stabilizer states, let $C$ be a set of coordinates meeting every weight-$(k+1)$ point of $\mathrm{supp}\,g$, and let $K_j=|\{s\in T:\langle1|_js\ne0\}|$. Then
$$|\mathrm{supp}\,g\cap\Lambda_{k+1}|\ \le\ \sum_{j\in C}T_k(K_j).$$
If moreover $T_k(K)\le c_kK^b$ for all $K$, with $b\ge1$, then $|\mathrm{supp}\,g\cap\Lambda_{k+1}|\le c_k\,L^{b-1}\sum_{j\in C}K_j=c_k\,L^{b-1}\sum_{s\in T}|\mathrm{act}(s)\cap C|$.

## Description

$\langle1|_jg=\sum_{s:\langle1|_js\ne0}c_s\langle1|_js$ is supported in weights $\le k$, has $\chi\le K_j$, and its weight-$k$ support is the set of top points of $g$ through $j$; every top point has a coordinate in $C$. Then $K_j^b\le L^{b-1}K_j$. So the exponent transfers from layer $k$ to layer $k+1$ with loss $\log_L$ of the average activity on the cover: no loss for local decompositions, one full power of $L$ in the worst case ($|C|\le(k+1)(k+2)\chi(g)$, [[S35357]]). With [[S35346]] ($T_1(K)=2K$) this is the reduction of [[S35354]] to PG$_2$ ([[S35356]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.6 (Proposition 1.11).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
