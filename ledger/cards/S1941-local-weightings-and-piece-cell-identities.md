---
id: S1941
aliases: [S1941]
kind: proposition
title: exact 2-covers - local weightings give 1_U, identities in pieces and cells alone need at least beta(G) cell terms, and K(1 + Delta/4) bounds chi_R
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S1721, S1940]
related: [S1725, S0988, S0989, S0987]
proofs: [attacks/round30-structure/17-exact-2-covers.md]
referees: [attacks/round36-referee/referee-N101.md]
superseded_by:
tags: [2-cover, integral-rank, shadow, division, round30]
statement_sha: ad5f65aee87219a1
---

## Statement

In the setting of [[S1940]] let $\beta(G)$ be the least number of edges whose removal leaves $G$ bipartite and $\Delta$ the maximum degree of $G$. (i) If $w_l:\mathbb F_2^n\to\mathbb Z$ is supported on $A_l$ and $w_l(x)+w_{l'}(x)=1$ for every edge $ll'$ and $x\in C_{ll'}$, then $\mathbf 1_U=\sum_lw_l$; so $\chi_R(\mathbf 1_U)\le\sum_l\chi_R(w_l)$ and $\rho_2(\mathbf 1_U)\le\sum_l\rho_2(w_l\bmod2)$. (ii) If $\mathbf 1_U=\sum_la_l\mathbf 1_{A_l}+\sum_{e\in E(G)}b_e\mathbf 1_{C_e}$ with $a_l,b_e\in\mathbb Z$, then $\#\{e:b_e\ne0\}\ge\beta(G)$; for $G=K_m$, $\beta(G)=\binom m2-\lfloor m^2/4\rfloor$. (iii) $\chi_R(\mathbf 1_U)\le K+\beta(G)\le K(1+\Delta/4)$.

## Description

(i) is pointwise (only two pieces meet a cell); orientations of $G$ ($w_l$ the indicator of the out-cells) are the special case that writes $U$ as a disjoint union of the out-sets. (ii) On $C_e$ the identity reads $a_l+a_{l'}+b_e=1$, so on the edges with $b_e=0$ the parity of $a$ is a proper 2-colouring. Hence [[S1721]]'s bound $K+\beta(G)$ is the best possible with pieces and cells as the only flats: for the dense dual-hyperoval cover ($G=K_{q+1}$) such identities cost $\ge q^2/4$, while its columns give $q$. A linear bound for [[S1725]] therefore needs other flats: unions of cells inside a piece (see [[S1942]]) or flats crossing several pieces. (iii) is [[S1721]] with $\beta\le|E|/2\le K\Delta/4$; so [[S1725]] holds with $P(n)=1+\Delta/4$, and a counterexample needs $\Delta=n^{\omega(1)}$.

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` Lemma B1, Proposition B2, Corollary B3.

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N101.md`): Minor. B1, B2, B3 prove (i), (ii), (iii); the route gives only $\beta(K_m)\ge$; equality needs the balanced bipartition, one line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
