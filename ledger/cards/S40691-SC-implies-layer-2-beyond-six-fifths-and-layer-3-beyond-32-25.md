---
id: S40691
aliases: [S40691]
kind: theorem
title: SC(eta) implies chi(D^n_2) >= n^((6+eta)/5 - o(1)) and chi(D^n_3) >= n^((32+2eta)/25 - o(1)), strictly beating 6/5 and 32/25 with no 16/13 cap (NORM-BASED)
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0301, S0314, S0320, S37700, S3796, S40685]
assumes: []
concludes: []
related: [S37385, S37820, S40411, S40690]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: []
superseded_by: S40804
tags: [W-state, Dicke, second-layer, third-layer, reduction, coordinate-support, NORM-BASED, round62]
lean:
statement_sha: 5ab03b69c649cb44
---

## Statement

If $\mathrm{SC}(\eta)$ of [[S40690]] holds for some $\eta\in(0,1]$, then with $\alpha=\frac{6+\eta}{5}>\frac65$ and $\beta=\frac25(2+\alpha)=\frac{32+2\eta}{25}>\frac{32}{25}$,
$$\gamma(m,m)\ \ge\ m^\alpha\,2^{-O(\sqrt{\log m})},\qquad \chi(D^n_2)\ \ge\ n^\alpha\,2^{-O(\sqrt{\log n})},$$
$$\chi(W_m^{\otimes 3})\ \ge\ m^\beta\,2^{-O(\sqrt{\log m})},\qquad \chi(D^n_3)\ \ge\ n^\beta\,2^{-O(\sqrt{\log n})}.$$
Moreover, if optimal decompositions of $W_a\otimes W_m\otimes W_m$ ($a\in[\lceil m/2\rceil,m]$) also satisfy average block-$A$ coordinate support $\le a^{1-\eta}$, then $\chi(W_m^{\otimes 3})\ge m^{\frac{32+7\eta}{25}}2^{-O(\sqrt{\log m})}$ and $\chi(D^n_3)\ge n^{\frac{32+7\eta}{25}}2^{-O(\sqrt{\log n})}$.

## Description

Immediate combination of Coordinate-Support Local Closure ([[S40685]](b)) with product descent ([[S37700]]) and the Dicke transfers ([[S0314]], [[S3796]]). Since $a\le m$, $\bar c_i\le a_i^{1-\eta}\le m^{1-\eta}$ gives $\rho\le m^{-\eta}$, so [[S40685]](b) yields $\gamma(m,m)\ge m^{(6+\eta)/5}2^{-C\sqrt{\log_2(2m)}}$ (with no $16/13$ cap, reaching $m^{7/5-o(1)}$ as $\eta\to 1$), transferring to $D^n_2$ via [[S0320]]/[[S0314]] and feeding into [[S37700]] with $\Psi=W_m\otimes W_m$ to give $\chi(W_m^{\otimes 3})\ge(m^2 m^\alpha)^{2/5-o(1)}=m^{(32+2\eta)/25-o(1)}$ (and [[S40685]](b) with $g=m^{\alpha-o(1)}$, $\rho\le m^{-\eta}$ gives $m^{(32+7\eta)/25-o(1)}$ if layer 3 also obeys $\mathrm{SC}(\eta)$). No open card states the conclusions, so `assumes`/`concludes` are empty and [[S40690]] is listed in `related`. NORM-BASED via [[S40685]] and [[S37700]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Sections 1.3 and 2.1.

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
