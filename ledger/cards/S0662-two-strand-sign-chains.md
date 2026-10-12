---
id: S0662
aliases: [S0662]
kind: definition
title: two-strand sign chains - level 0 quadric x0x1+x2, then two parallel strands of affine halvings
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562]
related: [S0663, S0055, S0561]
proofs: []
referees: [attacks/round29-depth/12-referee-03.md]
superseded_by:
tags: [definition, chain, round29]
statement_sha: 1f48226be64b16a9
---

## Statement

For $L\ge1$, a *two-strand chain* with levels $0,\dots,L$ on $\mathbb F_2^m$ is a sign chain ([[S0562]]) with: $T^0=\{G_0\}$ and $q_0=\ell_0\ell_1+\ell_2$ for independent affine forms $\ell_i$, so that $Z_0=F^0_1\sqcup F^0_2$ is two $(m-2)$-flats and $N_0=\{q_0=1\}$ is not a flat; for $1\le k\le L$, $G_k=T^k_1\sqcup T^k_2$ with $T^k_a=F^{k-1}_a+c^{k-1}_a$ and sign $e^k_a$ on $T^k_a$, and $q^k_a$ affine on $T^k_a$ with $(-1)^{q^k_a}=e^k_a$ exactly on a hyperplane $H^k_a$ of $T^k_a$; $Z_k=H^k_1\sqcup H^k_2$, $F^k_a=H^k_a$. It is *non-degenerate* if $Z_k$ is not a flat for $0\le k\le L$ and $G_k$ is not a flat for $1\le k\le L$. It has $M=4L+2$ pieces and needs $m\ge L+3$. Example: $m=L+3$, $q_0=x_0x_1+x_2$, $F^0_1=\{x_0=x_2=0\}$, $F^0_2=\{x_0=1,x_2=x_1\}$, all $c=0$, $H^k_a=T^k_a\cap\{x_{k+2}=0\}$, arbitrary signs; it is non-degenerate because $e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$.

## Description

Not the halving chain [[S0055]] (a different, coherent mechanism). The two strands $a=1,2$ evolve independently and meet only at level $0$, where the single relation of $V$ lives. Level $0$ avoids the matching reset of [[S0660]] because $q_0$ is not $\epsilon$-matching; later levels halve each strand. Builder: `scripts/r29_03_halving.py m L trials seed rand|zero depths`; independent builder `scripts/r29_12_verify.py L explicit|rand seed trials`. The case $L=0$ is excluded: there are no pieces $B^0_a$, so $F^0_1,F^0_2$ are not separated into atoms and the structure of [[S0663]] does not apply; the span $\mathrm{span}(u^0,u'^0)$ then has exactly $2$ rays and $a_{\max}=2$ (round 29 route 12, `attacks/round29-depth/12-referee-03.md` Section 2.6).

## Evidence

- `attacks/round29-depth/03-catch-up.md` Definition 3.1.

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): Statement restricted to $L\ge1$.
