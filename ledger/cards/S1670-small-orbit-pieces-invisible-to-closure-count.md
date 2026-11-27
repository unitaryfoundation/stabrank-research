---
id: S1670
aliases: [S1670]
kind: proposition
title: obstruction - pieces of defect <= c contribute at most D_k(c+1) each (local) or nothing (global) to the 2-adic closure count, so a small-orbit piece in the top class carries no information
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S1120, S1663, S1664]
related: [S0620, S1665, S1668, S1662, S0310, S0312]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md]
superseded_by:
tags: [Dicke, symmetry, obstruction, closure, closed-route]
statement_sha: 641d7f351be83694
---

## Statement

Let $k\ge2$ and $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ be an exact decomposition of depth $e$, $d_l=\dim\mathrm{supp}\,s_l$, $X$ the exempt set of [[S1120]], and $c\ge0$ with $n-c>\max(k,2)$. If $e\le\frac2k(n-c-1-a_N)-3$, then
$$N-\#\{l:\delta(s_l)\le c\}\cdot D_k(c+1)\ \le\ \sum_{l\in X,\ \delta(s_l)>c}D_k(d_l).$$

## Description

[[S1120]] gives $N\le\sum_{l\in X}D_k(d_l)$. By [[S1664]](c) a piece of defect $\le c$ is local ($d_l\le c+1$) or global ($d_l\ge n-c-1$); a global one has $d_l+\frac k2v(b_l)\ge n-c-1-\frac k2e\ge a_N+\frac{3k}2$, so it is not exempt. Reading: for $k\ge3$, $M\le n^{2+\epsilon}$, $c=O(1)$ and depth below about $\frac2k(n-k\log_2n)$ (above that, global pieces may be exempt and [[S1120]] is weak anyway, since $D_k(d)\ge N$ for $d$ near $n$) the left side is $(1-o(1))N$, so the closure count that drives [[S0620]] is carried by exempt pieces of defect $>c$, which by [[S1665]] have orbits of at least $\binom n{c+1}$ rays. A lemma "the top class of a cheap rank-attaining decomposition contains a piece with polynomial $S_n$-orbit" (the target of round 30 route 03) therefore has no consequence through [[S0620]] or [[S1120]]: such a piece contributes $O_c(1)$ or $0$. It is also satisfied by every block construction ([[S0310]], [[S0312]]: local pieces on $O(1)$ blocks) and by the symmetric sieve pair. The form that does have a consequence is joint symmetry of the whole top span, [[S1668]]; its positive form [[S1662]] is as strong as the goal ([[S1671]]).

## Evidence

Route file Proposition 5.1 and Section 5 (obstruction items 1 to 4).

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 8): local/global dichotomy ([[S1664]](c), $m\ge n-c\ge3$), the exemption inequality against [[S1120]] and the depth threshold re-derived. Correct after a Statement fix made before the first build: old "Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ be an exact decomposition of depth $e$," new "Let $k\ge2$ and $\mathbf 1_{\Lambda_k}=\dots$" ([[S1120]] is for $k\ge2$). The Description's orbit reading uses the literature theorem of [[S1665]](b); the Statement does not. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
