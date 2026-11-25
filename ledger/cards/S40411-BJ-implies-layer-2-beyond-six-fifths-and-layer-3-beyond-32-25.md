---
id: S40411
aliases: [S40411]
kind: theorem
title: BJ(delta) implies chi(D^n_2) >= n^(min(16/13, 6/(5 - delta)) - o(1)) and chi(D^n_3) >= n^(2/5 (2 + min(16/13, 6/(5 - delta))) - o(1)), strictly beating 6/5 and 32/25 (NORM-BASED)
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S37700, S3796, S40408]
assumes: []
concludes: []
related: [S37385, S37820, S40410]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: []
superseded_by: S40601
tags: [W-state, Dicke, second-layer, third-layer, reduction, junk-excess, NORM-BASED]
lean:
statement_sha: d83e1611eb452e55
---

## Statement

If $\mathrm{BJ}(\delta)$ of [[S40410]] holds for some $\delta\in(0,1]$, then with $\alpha=\min\big(\frac{16}{13},\,\frac{6}{5-\delta}\big)>\frac65$ and $\beta=\frac25(2+\alpha)>\frac{32}{25}$,
$$\chi(W_m\otimes W_m)\ge m^\alpha\,2^{-O(\sqrt{\log m})},\qquad \chi(D^n_2)\ge n^\alpha\,2^{-O(\sqrt{\log n})},$$
$$\chi(W_m^{\otimes3})\ge m^\beta\,2^{-O(\sqrt{\log m})},\qquad \chi(D^n_3)\ge n^\beta\,2^{-O(\sqrt{\log n})}.$$
In particular, for $\delta\ge\frac18$ this gives $\chi(D^n_2)\ge n^{16/13-o(1)}$ and $\chi(D^n_3)\ge n^{84/65-o(1)}$ (and if layer 3 also obeys $\mathrm{BJ}(\delta)$ with $\delta\ge\frac18$, $\chi(D^n_3)\ge n^{220/169-o(1)}$).

## Description

Immediate combination of [[S40408]](c.1) with product descent [[S37700]] and the Dicke transfers [[S0314]], [[S3796]]: [[S40408]](c.1) gives $\gamma(m,m)\ge m^\alpha 2^{-O(\sqrt{\log m})}$, which transfers to $D^n_2$ via $\chi(D^{2m}_2)\ge\gamma(m,m)$ and [[S0314]], and feeds into [[S37700]] with $\Psi=W_m\otimes W_m$ to give $\chi(W_m^{\otimes3})\ge(m^2 m^\alpha)^{2/5-o(1)}=m^\beta 2^{-O(\sqrt{\log m})}$ (at $\alpha=16/13$, $\beta=\frac25\cdot\frac{42}{13}=\frac{84}{65}\approx1.2923>\frac{32}{25}=1.28$), transferring to $D^n_3$ via [[S3796]] and [[S0314]]. No open card states the conclusions, so `assumes`/`concludes` are empty and [[S40410]] is listed in `related`. NORM-BASED via [[S40408]] and [[S37700]].

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.6 (Theorem 1.9(c)) and Section 2.1.

## History

- 2026-11-25 created in round 62 by line 01.
