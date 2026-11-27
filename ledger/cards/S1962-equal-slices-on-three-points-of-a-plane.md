---
id: S1962
aliases: [S1962]
kind: lemma
title: equal slices on three points of a plane - the terms of an optimal decomposition repeat there and carry a sign at the fourth point
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S0316, S4223]
related: [S1961, S1963, S0401]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round36-referee/referee-N109.md]
superseded_by:
tags: [slice-and-lift, structure, symmetry, round30]
statement_sha: 9b766586dd43707c
---

## Statement

Let $t=\sum_{y\in\mathbb F_2^{n_2}}|y\rangle\otimes t_y$ with $\chi(t)=r$, let $a,b,c\in\mathbb F_2^{n_2}$ be distinct and $d=a+b+c$, and suppose $t_a=t_b=t_c=p$ with $\chi(p)=r$. Then for every optimal decomposition $t=\sum_{j\le r}c_js_j$ the slices $\sigma_j:=(s_j)_a$ satisfy $(s_j)_b=(s_j)_c=\sigma_j$ and $(s_j)_d=\epsilon_j\sigma_j$ with $\epsilon_j\in\{1,-1\}$, $p=\sum_jc_j\sigma_j$ is an optimal decomposition, and $t_d=\sum_j\epsilon_jc_j\sigma_j$.

## Description

Proof (route 18, Lemma 4.5). Restrict to the plane $\{a,b,c,d\}$ (affine coordinates $z\in\mathbb F_2^2$, $a=00$, $b=10$, $c=01$). The slices at $a,b,c$ have rank $r$, so no restricted term vanishes there ([[S0373]](1)). On the line $\{a,b\}$ the target is $(|0\rangle+|1\rangle)\otimes p$, of rank $r$, fixed by $X_{z_1}$; the $r$ restricted terms are an optimal decomposition, so each is a $+1$ eigenvector of $X_{z_1}$ ([[S0316]], [[S0400]]): $(s_j)_b=(s_j)_a$; likewise $(s_j)_c=(s_j)_a$. The support of $s_j$ projects onto the whole plane, so its stabilizer group has an element $\epsilon X_{z_1}Z_{z_1}^\alpha Z_{z_2}^\beta\otimes P$, which gives $(s_j)_{(1,z_2)}=\lambda_{z_2}P(s_j)_{(0,z_2)}$ with $\lambda_1/\lambda_0=\pm1$; at $z_2=0$ this says $P\sigma_j=\lambda_0^{-1}\sigma_j$, at $z_2=1$ it gives $(s_j)_d=\pm\sigma_j$. The two-sign identity $t_a=\sum c_j\sigma_j$, $t_d=\sum\epsilon_jc_j\sigma_j$ splits $p$ and $t_d$ into the sums $A=\sum_{\epsilon_j=1}$ and $B=\sum_{\epsilon_j=-1}$ with $p=A+B$, $t_d=A-B$; this is how [[S1963]] bounds the NAND- and XOR-type compositions.

## Evidence

`attacks/round30-structure/18-block-composition.md` Lemma 4.5.

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N109.md`): Correct. Eigenvector steps via S0400, sign at $d$ re-derived two ways, including a four-case check from S0373(2). |
- 2026-10-31 Edge S0400 re-pointed to S4223: only the eigenvector clause is used, at $P=X_{z_1}$; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
