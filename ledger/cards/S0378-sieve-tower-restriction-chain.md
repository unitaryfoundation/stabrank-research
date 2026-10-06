---
id: S0378
aliases: [S0378]
kind: lemma
title: restriction chain for the sieve tower - chi(t_2^(n0) tensor m) >= chi(u tensor m) >= chi(u' tensor m)
status: proved
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0125]
related: [S0134, S0170, S0182, S0376, S0377]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: []
superseded_by:
tags: [exact, tensor, restriction, sieve]
statement_sha: bd22e57b408b1d38
---

## Statement

Let $t_2^{(n_0)}=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ on $n_0$ qubits, $u=\mathbf 1_{\{|y|\le1\}}$ on $3$ qubits and $u'=\mathbf 1_{\{x_1x_2=0\}}$ on $2$ qubits. For all $m\ge1$ and $n_0\ge4$:
$$2^m\ \ge\ \chi\big((t_2^{(n_0)})^{\otimes m}\big)\ \ge\ \chi\big((t_2^{(4)})^{\otimes m}\big)\ =\ \chi(u^{\otimes m})\ \ge\ \chi(u'^{\otimes m}),$$
and more generally $\chi(\bigotimes_j\phi_j)\ge\chi(\bigotimes_j\phi_j|_{F_j})$ for flats $F_j$, the right side computed on $\sum_j\dim F_j$ qubits.

## Description

Restriction to a flat never increases stabilizer rank (each piece restricts to a stabilizer state or $0$ on the flat, identified with $\mathbb F_2^{\dim F}$ by an affine bijection). $t_2^{(n_0)}$ restricted to $\{x_5=\dots=x_{n_0}=0\}$ is $t_2^{(4)}$; $t_2^{(4)}$ lives on the odd hyperplane, where it is $u$ (equality, by extension by zero); $u$ restricted to $\{y_1=0\}$ is $u'$. So multiplicativity of $\chi$ on powers of $t_2^{(4)}$ gives it for every $n_0\ge4$ ([[S0134]]). The last inequality is useless at $m=2$: $\chi(u'^{\otimes2})=3$ ([[S0374]], since $u'$ lies in the $3$-ray span $\mathrm{span}(\mathbf 1,\delta_{11})$), whereas every optimal span of $u$ is rigid. Used with mixed restrictions ($u'\otimes u$) in the route file.

## Evidence

`attacks/round26-towers/01-tower-rank.md` Lemma 1.1, Corollary 2.3.

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0364 to S0378 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
